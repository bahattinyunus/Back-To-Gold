"""Back-To-Gold birleşik komut satırı arayüzü (CLI)."""

from __future__ import annotations

import argparse
import io
import sys
from contextlib import redirect_stdout
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from sim.altin_standardi_makro import makro_rejim_simulasyonu
from sim.itibari_erime_analizi import coklu_senaryo_karsilastir, itibari_erime_hesapla
from sim.portfoy_karsilastirma import portfoyleri_simule_et
from sim.satin_alma_gucu import ata_lira_projeksiyonu, tarihsel_backtest_1913_2025


def tum_analizleri_calistir() -> None:
    """Depodaki tüm simülasyonları sırayla çalıştırır."""
    itibari_erime_hesapla(baslangic_gucu=100.0, yillar=50, yillik_ortalama_enflasyon=0.04, yazdir=True)
    coklu_senaryo_karsilastir(yillar=30, yazdir=True)
    tarihsel_backtest_1913_2025(baslangic_usd=100.0, yazdir=True)
    ata_lira_projeksiyonu(yillar=30, fiat_enflasyon=0.08, verimlilik_artisi=0.03, yazdir=True)
    makro_rejim_simulasyonu(yillar=20, kriz_yili=10, yazdir=True)
    portfoyleri_simule_et(baslangic_sermaye=100.0, yillar=30, yazdir=True)


def markdown_rapor_olustur(hedef_yol: Path) -> Path:
    """Tüm simülasyon çıktılarından tek bir Markdown raporu üretir."""
    tampon = io.StringIO()
    with redirect_stdout(tampon):
        tum_analizleri_calistir()

    icerik = (
        "# Back-To-Gold Otomatik Simülasyon Raporu\n\n"
        "Bu rapor `python -m sim.cli rapor` komutu ile üretilmiştir.\n\n"
        "```text\n"
        f"{tampon.getvalue().strip()}\n"
        "```\n"
    )
    hedef_yol.parent.mkdir(parents=True, exist_ok=True)
    hedef_yol.write_text(icerik, encoding="utf-8")
    return hedef_yol


def main(argv: list[str] | None = None) -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    parser = argparse.ArgumentParser(
        prog="back-to-gold",
        description="Back-To-Gold: İtibari para erimesi ve Altın Standardı simülasyon paketi",
    )
    alt = parser.add_subparsers(dest="komut", help="Çalıştırılacak simülasyon modülü")

    alt.add_parser("tumu", help="Tüm simülasyonları tek seferde çalıştır (varsayılan)")

    p_erime = alt.add_parser("erime", help="İtibari para alım gücü erimesi")
    p_erime.add_argument("--enflasyon", type=float, default=0.04)
    p_erime.add_argument("--yil", type=int, default=50)

    p_satin = alt.add_parser("satin-alma", help="1913–2025 backtest ve Ata Lira projeksiyonu")
    p_satin.add_argument("--enflasyon", type=float, default=0.08)
    p_satin.add_argument("--yil", type=int, default=30)

    p_makro = alt.add_parser("makro", help="Altın Standardı vs. İtibari makro stres testi")
    p_makro.add_argument("--yil", type=int, default=20)
    p_makro.add_argument("--kriz-yili", type=int, default=10)

    p_portfoy = alt.add_parser("portfoy", help="Uzun vadeli portföy karşılaştırması")
    p_portfoy.add_argument("--yil", type=int, default=30)

    p_rapor = alt.add_parser("rapor", help="Tüm çıktıları Markdown raporu olarak kaydet")
    p_rapor.add_argument("--cikti", type=Path, default=Path("output/simulasyon_raporu.md"))

    args = parser.parse_args(argv)

    if args.komut in (None, "tumu"):
        tum_analizleri_calistir()
    elif args.komut == "erime":
        itibari_erime_hesapla(yillar=args.yil, yillik_ortalama_enflasyon=args.enflasyon, yazdir=True)
        coklu_senaryo_karsilastir(yillar=min(args.yil, 30), yazdir=True)
    elif args.komut == "satin-alma":
        tarihsel_backtest_1913_2025(yazdir=True)
        ata_lira_projeksiyonu(yillar=args.yil, fiat_enflasyon=args.enflasyon, yazdir=True)
    elif args.komut == "makro":
        makro_rejim_simulasyonu(yillar=args.yil, kriz_yili=args.kriz_yili, yazdir=True)
    elif args.komut == "portfoy":
        portfoyleri_simule_et(yillar=args.yil, yazdir=True)
    elif args.komut == "rapor":
        yol = markdown_rapor_olustur(args.cikti)
        print(f"Simülasyon raporu oluşturuldu: {yol}")


if __name__ == "__main__":
    main()
