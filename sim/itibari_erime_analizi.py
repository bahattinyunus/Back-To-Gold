"""İtibari (fiat) paranın enflasyon altında reel alım gücü erimesi analizi."""

from __future__ import annotations

import argparse
import csv
import math
import sys
from dataclasses import dataclass
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from sim.veri import ENFLASYON_SENARYOLARI


@dataclass(frozen=True)
class ErimeSatiri:
    """Belirli bir yıldaki kalan alım gücü ve kümülatif kayıp verisi."""

    yil: int
    kalan_alim_gucu: float
    kumulatif_kayip_yuzde: float
    esdeger_nominal_tutar: float


def yarilanma_omru(yillik_enflasyon: float) -> float:
    """Paranın alım gücünün %50'ye düşmesi için gereken tam yıl sayısı."""
    if yillik_enflasyon <= 0:
        return math.inf
    return math.log(2.0) / math.log(1.0 + yillik_enflasyon)


def itibari_erime_serisi(
    baslangic_gucu: float = 100.0,
    yillar: int = 50,
    yillik_ortalama_enflasyon: float = 0.04,
    adim: int = 5,
) -> list[ErimeSatiri]:
    """Verilen enflasyon oranında yıllık adım adım alım gücü erimesini üretir."""
    if baslangic_gucu <= 0:
        raise ValueError("baslangic_gucu pozitif olmalıdır.")
    if yillar < 0:
        raise ValueError("yillar negatif olamaz.")
    if adim <= 0:
        raise ValueError("adim pozitif bir tam sayı olmalıdır.")
    if yillik_ortalama_enflasyon <= -1.0:
        raise ValueError("yillik_ortalama_enflasyon -1'den büyük olmalıdır.")

    satirlar: list[ErimeSatiri] = []
    yil_listesi = list(range(0, yillar + 1, adim))
    if yil_listesi[-1] != yillar:
        yil_listesi.append(yillar)

    for yil in yil_listesi:
        carpan = (1.0 + yillik_ortalama_enflasyon) ** yil
        kalan_guc = baslangic_gucu / carpan
        kayip_yuzde = (1.0 - (kalan_guc / baslangic_gucu)) * 100.0
        esdeger_nominal = baslangic_gucu * carpan
        satirlar.append(
            ErimeSatiri(
                yil=yil,
                kalan_alim_gucu=kalan_guc,
                kumulatif_kayip_yuzde=kayip_yuzde,
                esdeger_nominal_tutar=esdeger_nominal,
            )
        )
    return satirlar


def _ascii_cubuk(oran: float, genislik: int = 24) -> str:
    dolu = max(0, min(genislik, round(oran * genislik)))
    return "[" + ("#" * dolu) + ("." * (genislik - dolu)) + "]"


def itibari_erime_hesapla(
    baslangic_gucu: float = 100.0,
    yillar: int = 50,
    yillik_ortalama_enflasyon: float = 0.04,
    adim: int = 5,
    yazdir: bool = True,
) -> list[ErimeSatiri]:
    """
    Yıllık ortalama enflasyon altında itibari paranın reel alım gücünün
    zaman içindeki erimesini hesaplar ve isteğe bağlı olarak tablo halinde yazdırır.
    """
    satirlar = itibari_erime_serisi(
        baslangic_gucu=baslangic_gucu,
        yillar=yillar,
        yillik_ortalama_enflasyon=yillik_ortalama_enflasyon,
        adim=adim,
    )

    if yazdir:
        yari_omur = yarilanma_omru(yillik_ortalama_enflasyon)
        yari_omur_str = f"{yari_omur:.1f} yıl" if math.isfinite(yari_omur) else "Sonsuz"
        print(
            f"\n=== İTİBARİ PARA ERİME ANALİZİ (Yıllık Enflasyon: %{yillik_ortalama_enflasyon * 100:.2f} | "
            f"Yarılanma Ömrü: {yari_omur_str}) ==="
        )
        print(
            f"{'Yıl':<5} | {'Kalan Alım Gücü':>16} | {'Değer Kaybı':>12} | "
            f"{'Aynı Sepet İçin':>16} | {'Görsel Alım Gücü'}"
        )
        print("-" * 86)
        for s in satirlar:
            oran = s.kalan_alim_gucu / baslangic_gucu
            print(
                f"{s.yil:<5} | {s.kalan_alim_gucu:>16.2f} | %{s.kumulatif_kayip_yuzde:>10.2f} | "
                f"{s.esdeger_nominal_tutar:>16.2f} | {_ascii_cubuk(oran)}"
            )
    return satirlar


def coklu_senaryo_karsilastir(yillar: int = 30, yazdir: bool = True) -> dict[str, dict[str, float]]:
    """Farklı enflasyon rejimlerinde 100 birimlik itibari paranın son durumunu karşılaştırır."""
    sonuclar: dict[str, dict[str, float]] = {}
    for ad, oran in ENFLASYON_SENARYOLARI.items():
        kalan = 100.0 / ((1.0 + oran) ** yillar)
        kayip = 100.0 - kalan
        sonuclar[ad] = {
            "enflasyon": oran,
            "yari_omur_yil": yarilanma_omru(oran),
            "kalan_alim_gucu": kalan,
            "kayip_yuzde": kayip,
        }

    if yazdir:
        print(f"\n=== ÇOKLU ENFLASYON REJİMİ KARŞILAŞTIRMASI ({yillar} YIL SONUNDA 100 BİRİM) ===")
        print(f"{'Senaryo':<26} | {'Yarılanma':>10} | {'Kalan Güç':>10} | {'Kayıp':>9} | {'Kalan Güç Grafiği'}")
        print("-" * 88)
        for ad, v in sonuclar.items():
            cubuk = _ascii_cubuk(v["kalan_alim_gucu"] / 100.0, genislik=20)
            print(
                f"{ad:<26} | {v['yari_omur_yil']:>7.1f} y | {v['kalan_alim_gucu']:>10.2f} | "
                f"%{v['kayip_yuzde']:>7.2f} | {cubuk}"
            )
    return sonuclar


def csv_disa_aktar(satirlar: list[ErimeSatiri], hedef_yol: Path) -> None:
    """Erime serisini CSV dosyasına yazar."""
    hedef_yol.parent.mkdir(parents=True, exist_ok=True)
    with hedef_yol.open("w", newline="", encoding="utf-8") as f:
        yazici = csv.writer(f)
        yazici.writerow(["yil", "kalan_alim_gucu", "kumulatif_kayip_yuzde", "esdeger_nominal_tutar"])
        for s in satirlar:
            yazici.writerow(
                [
                    s.yil,
                    f"{s.kalan_alim_gucu:.4f}",
                    f"{s.kumulatif_kayip_yuzde:.4f}",
                    f"{s.esdeger_nominal_tutar:.4f}",
                ]
            )


def _arguman_ayristir(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="İtibari paranın enflasyon altında reel alım gücü erimesini hesaplar."
    )
    parser.add_argument("--baslangic", type=float, default=100.0, help="Başlangıç alım gücü (varsayılan: 100)")
    parser.add_argument("--yil", type=int, default=50, help="Simülasyon süresi - yıl (varsayılan: 50)")
    parser.add_argument(
        "--enflasyon",
        type=float,
        default=0.04,
        help="Yıllık ortalama enflasyon oranı, örn. 0.04 = %%4 (varsayılan: 0.04)",
    )
    parser.add_argument("--adim", type=int, default=5, help="Tablo yıl adımı (varsayılan: 5)")
    parser.add_argument("--senaryolar", action="store_true", help="Çoklu enflasyon senaryolarını da karşılaştır")
    parser.add_argument("--csv", type=Path, default=None, help="Sonuçları CSV dosyasına aktar")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    args = _arguman_ayristir(argv)
    satirlar = itibari_erime_hesapla(
        baslangic_gucu=args.baslangic,
        yillar=args.yil,
        yillik_ortalama_enflasyon=args.enflasyon,
        adim=args.adim,
        yazdir=True,
    )
    if args.senaryolar:
        coklu_senaryo_karsilastir(yillar=min(args.yil, 30), yazdir=True)
    if args.csv is not None:
        csv_disa_aktar(satirlar, args.csv)
        print(f"\nCSV dosyası kaydedildi: {args.csv}")


if __name__ == "__main__":
    main()
