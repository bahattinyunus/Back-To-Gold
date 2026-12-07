"""
Değer Saklama (Altın) vs. Sermaye Büyümesi (Üretken Varlıklar) Portföy Simülasyonu.

Tez: Altın mükemmel bir değer saklama aracıdır (sigorta), ancak nakit akışı
üretmediği için tek başına servet büyütme aracı değildir. Uzun vadede altın ile
üretken varlıkların dengelenmesi hem erimeyi durdurur hem reel büyüme sağlar.
"""

from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


@dataclass(frozen=True)
class PortfoySonucu:
    ad: str
    baslangic_reel: float
    bitis_reel: float
    reel_cagr_yuzde: float
    maks_dusus_yuzde: float


def _varlik_reel_getirileri(yillar: int) -> list[dict[str, float]]:
    """
    Deterministik, tarihsel döngülere dayalı yıllık reel getiri serisi üretir.
    Her 10 yılda bir kriz/enflasyon şoku (yıl 8, 18, 28) içerir:
    - Kriz yıllarında üretken varlıklar sert düşerken altın sigorta görevi görür.
    - Normal yıllarda üretken varlıklar nakit akışı/temettü ile bileşik büyür.
    - İtibari nakit her yıl enflasyon kadar reel değer kaybeder.
    """
    seriler: list[dict[str, float]] = []
    for yil in range(1, yillar + 1):
        if yil % 10 == 8:
            # Enflasyon / finansal kriz şoku yılı
            seriler.append(
                {
                    "nakit": -0.075,
                    "altin": 0.140,
                    "uretken": -0.220,
                    "dijital": -0.350,
                }
            )
        elif yil % 10 == 9:
            # Kriz sonrası toparlanma ve likidite genişlemesi
            seriler.append(
                {
                    "nakit": -0.055,
                    "altin": 0.080,
                    "uretken": 0.180,
                    "dijital": 0.450,
                }
            )
        else:
            # Normal büyüme yılı
            seriler.append(
                {
                    "nakit": -0.035,
                    "altin": 0.005,
                    "uretken": 0.075,
                    "dijital": 0.120,
                }
            )
    return seriler


def portfoyleri_simule_et(
    baslangic_sermaye: float = 100.0,
    yillar: int = 30,
    yillik_dengeleme: bool = True,
    yazdir: bool = True,
) -> list[PortfoySonucu]:
    """Dört farklı portföy stratejisini enflasyondan arındırılmış reel bazda karşılaştırır."""
    if baslangic_sermaye <= 0 or yillar <= 0:
        raise ValueError("baslangic_sermaye ve yillar pozitif olmalıdır.")

    stratejiler: dict[str, dict[str, float]] = {
        "1) %100 İtibari Nakit (Fiat)": {"nakit": 1.0, "altin": 0.0, "uretken": 0.0, "dijital": 0.0},
        "2) %100 Fiziksel Altın (Sigorta)": {"nakit": 0.0, "altin": 1.0, "uretken": 0.0, "dijital": 0.0},
        "3) %60 Üretken + %40 Altın (Dengeli)": {"nakit": 0.0, "altin": 0.40, "uretken": 0.60, "dijital": 0.0},
        "4) %55 Üretken + %30 Altın + %15 Dijital": {
            "nakit": 0.0,
            "altin": 0.30,
            "uretken": 0.55,
            "dijital": 0.15,
        },
    }

    getiriler = _varlik_reel_getirileri(yillar)
    sonuclar: list[PortfoySonucu] = []

    for ad, agirliklar in stratejiler.items():
        if yillik_dengeleme:
            deger = baslangic_sermaye
            zirve = deger
            maks_dusus = 0.0
            for yil_getiri in getiriler:
                portfoy_getirisi = sum(agirliklar[k] * yil_getiri[k] for k in agirliklar)
                deger *= 1.0 + portfoy_getirisi
                if deger > zirve:
                    zirve = deger
                dusus = (zirve - deger) / zirve * 100.0
                if dusus > maks_dusus:
                    maks_dusus = dusus
        else:
            dilimler = {k: baslangic_sermaye * w for k, w in agirliklar.items()}
            zirve = baslangic_sermaye
            maks_dusus = 0.0
            for yil_getiri in getiriler:
                for k in dilimler:
                    dilimler[k] *= 1.0 + yil_getiri[k]
                deger = sum(dilimler.values())
                if deger > zirve:
                    zirve = deger
                dusus = (zirve - deger) / zirve * 100.0
                if dusus > maks_dusus:
                    maks_dusus = dusus

        cagr = ((deger / baslangic_sermaye) ** (1.0 / yillar) - 1.0) * 100.0
        sonuclar.append(
            PortfoySonucu(
                ad=ad,
                baslangic_reel=baslangic_sermaye,
                bitis_reel=deger,
                reel_cagr_yuzde=cagr,
                maks_dusus_yuzde=maks_dusus,
            )
        )

    if yazdir:
        denge_not = "Yıllık Yeniden Dengeleme Açık" if yillik_dengeleme else "Al-Tut (Dengeleme Yok)"
        print(f"\n=== UZUN VADELİ REEL SERVET KARŞILAŞTIRMASI ({yillar} Yıl | {denge_not}) ===")
        print(
            f"{'Strateji':<42} | {'Başlangıç':>10} | {'Bitiş (Reel)':>12} | "
            f"{'Reel CAGR':>10} | {'Maks Düşüş':>11}"
        )
        print("-" * 98)
        for s in sonuclar:
            print(
                f"{s.ad:<42} | {s.baslangic_reel:>10.2f} | {s.bitis_reel:>12.2f} | "
                f"{s.reel_cagr_yuzde:>+9.2f}% | -%{s.maks_dusus_yuzde:>8.2f}"
            )
        print(
            "\nYorum: İtibari nakit reel olarak erirken, %100 altın alım gücünü korur (sigorta).\n"
            "Üretken varlık + altın dengesi ise kriz düşüşlerini yumuşatarak reel bileşik büyüme üretir."
        )

    return sonuclar


def _arguman_ayristir(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="İtibari nakit, fiziksel altın ve dengeli üretken portföylerin reel karşılaştırması."
    )
    parser.add_argument("--sermaye", type=float, default=100.0, help="Başlangıç reel sermayesi")
    parser.add_argument("--yil", type=int, default=30, help="Simülasyon süresi (yıl)")
    parser.add_argument(
        "--dengeleme-yok",
        action="store_true",
        help="Yıllık yeniden dengelemeyi kapat (Al-Tut modu)",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    args = _arguman_ayristir(argv)
    portfoyleri_simule_et(
        baslangic_sermaye=args.sermaye,
        yillar=args.yil,
        yillik_dengeleme=not args.dengeleme_yok,
        yazdir=True,
    )


if __name__ == "__main__":
    main()
