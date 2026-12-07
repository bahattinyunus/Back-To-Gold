"""
Altın Standardı vs. İtibari Para Makroekonomik Dinamik Simülatörü (M * V = P * Y).

Bu modül sistemin iki yüzünü birlikte modeller:
1. Normal büyüme yıllarında altın standardının enflasyonu nasıl tasfiye ettiğini.
2. Bankacılık paniği / likidite şoku yılında (dolaşım hızı V çöktüğünde)
   son kredi merci eksikliğinin nasıl borç-deflasyon baskısı yarattığını.
"""

from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from sim.veri import YILLIK_ALTIN_ARZ_ARTISI


@dataclass(frozen=True)
class MakroDurum:
    yil: int
    altin_fiyat_endeksi: float
    altin_reel_borc_yuku: float
    fiat_fiyat_endeksi: float
    fiat_reel_borc_yuku: float
    olay: str


def makro_rejim_simulasyonu(
    yillar: int = 20,
    kriz_yili: int = 10,
    verimlilik_buyumesi: float = 0.03,
    fiat_para_arz_buyumesi: float = 0.08,
    altin_arz_buyumesi: float = YILLIK_ALTIN_ARZ_ARTISI,
    kriz_v_dususu: float = 0.22,
    kriz_qe_genislemesi: float = 0.25,
    yazdir: bool = True,
) -> list[MakroDurum]:
    """
    Fisher denklemi (P = M * V / Y) üzerinden 20 yıllık makro senaryoyu simüle eder.
    kriz_yili geldiğinde bankacılık paniği yaşanır ve dolaşım hızı V sert düşer:
    - Altın Standardı'nda M artırılamaz -> P sert düşer, reel borç yükü (100/P) sıçrar.
    - İtibari Rejim'de merkez bankası QE ile M'yi şişirir -> ani deflasyon önlenir,
      ancak kriz sonrası kalıcı enflasyon ve alım gücü kaybı birikir.
    """
    m_altin = 100.0
    m_fiat = 100.0
    y_reel = 100.0
    v_altin = 1.0
    v_fiat = 1.0

    sonuclar: list[MakroDurum] = []

    for yil in range(0, yillar + 1):
        olay = "Normal büyüme"
        if yil > 0:
            if yil == kriz_yili:
                # Likidite paniği yılı: dolaşım hızı V ve reel üretim Y daralır
                m_altin *= 1.0 + altin_arz_buyumesi
                m_fiat *= 1.0 + kriz_qe_genislemesi
                v_altin *= 1.0 - kriz_v_dususu
                v_fiat *= 1.0 - (kriz_v_dususu * 0.75)
                y_reel *= 0.96
                olay = "LİKİDİTE PANİĞİ (QE vs. Katı Arz)"
            elif yil == kriz_yili + 1:
                # Toparlanma yılı
                m_altin *= 1.0 + altin_arz_buyumesi
                m_fiat *= 1.0 + fiat_para_arz_buyumesi * 1.4
                v_altin = min(1.0, v_altin * 1.12)
                v_fiat = min(1.0, v_fiat * 1.15)
                y_reel *= 1.03
                olay = "Kriz sonrası toparlanma"
            else:
                m_altin *= 1.0 + altin_arz_buyumesi
                m_fiat *= 1.0 + fiat_para_arz_buyumesi
                v_altin = min(1.0, v_altin * 1.05)
                v_fiat = min(1.0, v_fiat * 1.05)
                y_reel *= 1.0 + verimlilik_buyumesi

        p_altin = (m_altin * v_altin) / y_reel * 100.0
        p_fiat = (m_fiat * v_fiat) / y_reel * 100.0

        # 100 birimlik sabit nominal borcun reel yükü (100 / P * 100)
        reel_borc_altin = (100.0 / p_altin) * 100.0
        reel_borc_fiat = (100.0 / p_fiat) * 100.0

        sonuclar.append(
            MakroDurum(
                yil=yil,
                altin_fiyat_endeksi=p_altin,
                altin_reel_borc_yuku=reel_borc_altin,
                fiat_fiyat_endeksi=p_fiat,
                fiat_reel_borc_yuku=reel_borc_fiat,
                olay=olay,
            )
        )

    if yazdir:
        print(
            f"\n=== MAKROEKONOMİK STRES TESTİ: ALTIN STANDARDI vs. İTİBARİ REJİM (Kriz Yılı: {kriz_yili}) ==="
        )
        print(
            f"{'Yıl':<4} | {'Altın Fiyat (P)':>15} | {'Altın Reel Borç':>15} | "
            f"{'İtibari Fiyat (P)':>17} | {'İtibari Reel Borç':>17} | {'Durum'}"
        )
        print("-" * 110)
        for s in sonuclar:
            print(
                f"{s.yil:<4} | {s.altin_fiyat_endeksi:>15.2f} | {s.altin_reel_borc_yuku:>15.2f} | "
                f"{s.fiat_fiyat_endeksi:>17.2f} | {s.fiat_reel_borc_yuku:>17.2f} | {s.olay}"
            )
        kriz_satiri = sonuclar[kriz_yili]
        son_satir = sonuclar[-1]
        print(
            f"\nBulgu 1 (Kriz Anı - Yıl {kriz_yili}): Altın rejiminde reel borç yükü {kriz_satiri.altin_reel_borc_yuku:.1f} "
            f"seviyesine fırlayarak borç-deflasyon baskısı yaratır."
        )
        print(
            f"Bulgu 2 (Uzun Vade - Yıl {son_satir.yil}): İtibari fiyat düzeyi {son_satir.fiat_fiyat_endeksi:.1f} olurken "
            f"altın rejiminde fiyat düzeyi {son_satir.altin_fiyat_endeksi:.1f} ile alım gücünü korur/artırır."
        )

    return sonuclar


def _arguman_ayristir(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Altın Standardı vs. İtibari Rejim makroekonomik stres testi (M*V = P*Y)."
    )
    parser.add_argument("--yil", type=int, default=20, help="Simülasyon süresi (yıl)")
    parser.add_argument("--kriz-yili", type=int, default=10, help="Likidite paniği yaşanacak yıl")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    args = _arguman_ayristir(argv)
    makro_rejim_simulasyonu(yillar=args.yil, kriz_yili=args.kriz_yili, yazdir=True)


if __name__ == "__main__":
    main()
