"""İtibari para vs. Tam Altın Standardı (Ata Lira) satın alma gücü simülasyonu."""

from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from sim.veri import (
    ATA_LIRA_ONS,
    ATA_LIRA_SAF_GRAM,
    TARIHSEL_USD_ALTIN,
    YILLIK_ALTIN_ARZ_ARTISI,
)


@dataclass(frozen=True)
class TarihselKarsilastirmaSatiri:
    yil: int
    nakit_reel_guc_1913_usd: float
    altin_nominal_usd: float
    altin_reel_guc_1913_usd: float
    sepet_maliyeti_usd: float
    not_bilgisi: str


@dataclass(frozen=True)
class AtaLiraProjeksiyonSatiri:
    yil: int
    itibari_sepet_fiyati: float
    altin_sepet_fiyati_ata: float
    itibari_kalan_guc_endeks: float
    altin_guc_endeks: float


def tarihsel_backtest_1913_2025(
    baslangic_usd: float = 100.0,
    yazdir: bool = True,
) -> list[TarihselKarsilastirmaSatiri]:
    """
    1913 yılında 100 USD nakit tutmak ile aynı 100 USD ile fiziksel altın almak
    arasındaki 112 yıllık reel satın alma gücü farkını hesaplar.
    """
    if baslangic_usd <= 0:
        raise ValueError("baslangic_usd pozitif olmalıdır.")

    baz = TARIHSEL_USD_ALTIN[0]
    alinan_ons = baslangic_usd / baz.altin_usd_ons
    alinan_ata_lira = alinan_ons / ATA_LIRA_ONS

    satirlar: list[TarihselKarsilastirmaSatiri] = []
    for nokta in TARIHSEL_USD_ALTIN:
        enflasyon_carpani = nokta.cpi_endeksi / baz.cpi_endeksi
        nakit_reel = baslangic_usd / enflasyon_carpani
        altin_nominal = alinan_ons * nokta.altin_usd_ons
        altin_reel = altin_nominal / enflasyon_carpani
        sepet_maliyeti = baslangic_usd * enflasyon_carpani
        satirlar.append(
            TarihselKarsilastirmaSatiri(
                yil=nokta.yil,
                nakit_reel_guc_1913_usd=nakit_reel,
                altin_nominal_usd=altin_nominal,
                altin_reel_guc_1913_usd=altin_reel,
                sepet_maliyeti_usd=sepet_maliyeti,
                not_bilgisi=nokta.not_bilgisi,
            )
        )

    if yazdir:
        print(
            f"\n=== TARİHSEL BACKTEST (1913–2025): {baslangic_usd:.0f} $ NAKİT vs. "
            f"{alinan_ons:.2f} ONS ALTIN (~{alinan_ata_lira:.1f} Ata Lira) ==="
        )
        print(
            f"{'Yıl':<5} | {'1913 Sepeti ($)':>15} | {'Nakit Reel ($)':>14} | "
            f"{'Altın Nominal ($)':>17} | {'Altın Reel ($)':>14} | {'Dönem Notu'}"
        )
        print("-" * 112)
        for s in satirlar:
            print(
                f"{s.yil:<5} | {s.sepet_maliyeti_usd:>15.2f} | {s.nakit_reel_guc_1913_usd:>14.2f} | "
                f"{s.altin_nominal_usd:>17.2f} | {s.altin_reel_guc_1913_usd:>14.2f} | {s.not_bilgisi}"
            )
        son = satirlar[-1]
        nakit_kayip = (1.0 - son.nakit_reel_guc_1913_usd / baslangic_usd) * 100.0
        altin_degisim = ((son.altin_reel_guc_1913_usd / baslangic_usd) - 1.0) * 100.0
        print(
            f"\nÖzet (1913 -> {son.yil}): Nakit reel alım gücü kaybı: -%{nakit_kayip:.2f} | "
            f"Fiziksel altın reel alım gücü değişimi: {altin_degisim:+.2f}%"
        )

    return satirlar


def ata_lira_projeksiyonu(
    yillar: int = 30,
    fiat_enflasyon: float = 0.08,
    altin_arz_artisi: float = YILLIK_ALTIN_ARZ_ARTISI,
    verimlilik_artisi: float = 0.03,
    adim: int = 5,
    yazdir: bool = True,
) -> list[AtaLiraProjeksiyonSatiri]:
    """
    1 Ata Lira (6,6147 g saf altın) = 1 Birim varsayımıyla:
    - İtibari düzende yıllık enflasyonla artan sepet fiyatını,
    - Tam Altın Standardı'nda teknolojik verimlilik artışının yarattığı
      sağlıklı deflasyonu (M*V = P*Y üzerinden) karşılaştırır.
    """
    if yillar < 0 or adim <= 0:
        raise ValueError("yillar >= 0 ve adim > 0 olmalıdır.")

    # Fisher denkleminde V sabitken: P_t / P_0 = ((1 + g_M) / (1 + g_Y))^t
    altin_fiyat_carpani_yillik = (1.0 + altin_arz_artisi) / (1.0 + verimlilik_artisi)

    yil_listesi = list(range(0, yillar + 1, adim))
    if yil_listesi[-1] != yillar:
        yil_listesi.append(yillar)

    satirlar: list[AtaLiraProjeksiyonSatiri] = []
    for yil in yil_listesi:
        itibari_sepet = (1.0 + fiat_enflasyon) ** yil
        altin_sepet = altin_fiyat_carpani_yillik ** yil
        itibari_guc = 100.0 / itibari_sepet
        altin_guc = 100.0 / altin_sepet
        satirlar.append(
            AtaLiraProjeksiyonSatiri(
                yil=yil,
                itibari_sepet_fiyati=itibari_sepet,
                altin_sepet_fiyati_ata=altin_sepet,
                itibari_kalan_guc_endeks=itibari_guc,
                altin_guc_endeks=altin_guc,
            )
        )

    if yazdir:
        net_deflasyon = (altin_fiyat_carpani_yillik - 1.0) * 100.0
        print(
            f"\n=== ATA LİRA ({ATA_LIRA_SAF_GRAM:.4f} g 24K) vs. İTİBARİ PARA PROJEKSİYONU ==="
        )
        print(
            f"Parametreler -> İtibari Enflasyon: %{fiat_enflasyon * 100:.1f} | "
            f"Altın Arz Artışı: %{altin_arz_artisi * 100:.2f} | "
            f"Verimlilik Artışı: %{verimlilik_artisi * 100:.1f} | "
            f"Altın Rejimi Fiyat Eğilimi: {net_deflasyon:+.2f}%/yıl"
        )
        print(
            f"{'Yıl':<5} | {'İtibari Sepet':>14} | {'Altın Sepet (Ata)':>17} | "
            f"{'İtibari Güç':>12} | {'Ata Lira Güç':>13}"
        )
        print("-" * 74)
        for s in satirlar:
            print(
                f"{s.yil:<5} | {s.itibari_sepet_fiyati:>14.2f} | {s.altin_sepet_fiyati_ata:>17.3f} | "
                f"{s.itibari_kalan_guc_endeks:>12.2f} | {s.altin_guc_endeks:>13.2f}"
            )

    return satirlar


def _arguman_ayristir(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Tarihsel USD-Altın backtest ve Ata Lira satın alma gücü projeksiyonu."
    )
    parser.add_argument("--baslangic-usd", type=float, default=100.0, help="1913 başlangıç USD tutarı")
    parser.add_argument("--yil", type=int, default=30, help="Ata Lira projeksiyon süresi (yıl)")
    parser.add_argument("--enflasyon", type=float, default=0.08, help="İtibari para yıllık enflasyon oranı")
    parser.add_argument("--verimlilik", type=float, default=0.03, help="Yıllık reel verimlilik artışı")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    args = _arguman_ayristir(argv)
    tarihsel_backtest_1913_2025(baslangic_usd=args.baslangic_usd, yazdir=True)
    ata_lira_projeksiyonu(
        yillar=args.yil,
        fiat_enflasyon=args.enflasyon,
        verimlilik_artisi=args.verimlilik,
        yazdir=True,
    )


if __name__ == "__main__":
    main()
