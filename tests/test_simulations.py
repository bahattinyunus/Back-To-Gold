"""Back-To-Gold simülasyon modülleri için birim testleri."""

from __future__ import annotations

import math
import tempfile
import unittest
from pathlib import Path

from sim.altin_standardi_makro import makro_rejim_simulasyonu
from sim.cli import markdown_rapor_olustur
from sim.itibari_erime_analizi import (
    coklu_senaryo_karsilastir,
    csv_disa_aktar,
    itibari_erime_hesapla,
    yarilanma_omru,
)
from sim.portfoy_karsilastirma import portfoyleri_simule_et
from sim.satin_alma_gucu import ata_lira_projeksiyonu, tarihsel_backtest_1913_2025
from sim.veri import ATA_LIRA_BRUT_GRAM, ATA_LIRA_SAF_GRAM


class TestBackToGoldSimulations(unittest.TestCase):
    def test_ata_lira_fiziksel_sabitler(self) -> None:
        self.assertAlmostEqual(ATA_LIRA_BRUT_GRAM, 7.216, places=3)
        self.assertAlmostEqual(ATA_LIRA_SAF_GRAM, 6.6146667, places=4)

    def test_yarilanma_omru(self) -> None:
        # %4 enflasyonda alım gücü ~17.67 yılda yarılanır
        self.assertAlmostEqual(yarilanma_omru(0.04), math.log(2) / math.log(1.04), places=6)
        self.assertTrue(math.isinf(yarilanma_omru(0.0)))

    def test_itibari_erime_hesapla(self) -> None:
        satirlar = itibari_erime_hesapla(
            baslangic_gucu=100.0,
            yillar=50,
            yillik_ortalama_enflasyon=0.04,
            adim=5,
            yazdir=False,
        )
        self.assertEqual(satirlar[0].yil, 0)
        self.assertAlmostEqual(satirlar[0].kalan_alim_gucu, 100.0, places=4)
        self.assertEqual(satirlar[-1].yil, 50)
        beklenen_50 = 100.0 / (1.04**50)
        self.assertAlmostEqual(satirlar[-1].kalan_alim_gucu, beklenen_50, places=4)
        self.assertGreater(satirlar[-1].kumulatif_kayip_yuzde, 85.0)

    def test_coklu_senaryo_ve_csv(self) -> None:
        senaryolar = coklu_senaryo_karsilastir(yillar=30, yazdir=False)
        self.assertGreaterEqual(len(senaryolar), 4)
        with tempfile.TemporaryDirectory() as tmp:
            hedef = Path(tmp) / "erime.csv"
            satirlar = itibari_erime_hesapla(yillar=10, adim=5, yazdir=False)
            csv_disa_aktar(satirlar, hedef)
            self.assertTrue(hedef.exists())
            icerik = hedef.read_text(encoding="utf-8")
            self.assertIn("kalan_alim_gucu", icerik)

    def test_tarihsel_backtest_1913_2025(self) -> None:
        sonuclar = tarihsel_backtest_1913_2025(baslangic_usd=100.0, yazdir=False)
        self.assertEqual(sonuclar[0].yil, 1913)
        self.assertEqual(sonuclar[-1].yil, 2025)
        # 1913'ten 2025'e USD nakit %96'dan fazla erimiş olmalı
        self.assertLess(sonuclar[-1].nakit_reel_guc_1913_usd, 4.0)
        # Fiziksel altın reel satın alma gücünü korumuş/artırmış olmalı
        self.assertGreater(sonuclar[-1].altin_reel_guc_1913_usd, 100.0)

    def test_ata_lira_projeksiyonu_deflasyon(self) -> None:
        satirlar = ata_lira_projeksiyonu(
            yillar=30,
            fiat_enflasyon=0.08,
            altin_arz_artisi=0.017,
            verimlilik_artisi=0.03,
            yazdir=False,
        )
        # Verimlilik > altın arz artışı => Ata Lira cinsinden sepet ucuzlar
        self.assertLess(satirlar[-1].altin_sepet_fiyati_ata, 1.0)
        self.assertGreater(satirlar[-1].itibari_sepet_fiyati, 5.0)

    def test_makro_rejim_stres_testi(self) -> None:
        sonuclar = makro_rejim_simulasyonu(yillar=20, kriz_yili=10, yazdir=False)
        # Kriz yılında altın rejiminde reel borç yükü sıçramalı
        self.assertGreater(sonuclar[10].altin_reel_borc_yuku, sonuclar[9].altin_reel_borc_yuku)
        # 20. yıl sonunda itibari fiyat endeksi altın fiyat endeksinden belirgin yüksek olmalı
        self.assertGreater(sonuclar[-1].fiat_fiyat_endeksi, sonuclar[-1].altin_fiyat_endeksi * 2)

    def test_portfoy_karsilastirma(self) -> None:
        sonuclar = portfoyleri_simule_et(baslangic_sermaye=100.0, yillar=30, yazdir=False)
        nakit, altin, dengeli, hibrit = sonuclar
        # Nakit erir, altın korur, dengeli ve hibrit portföyler reel büyür
        self.assertLess(nakit.bitis_reel, 50.0)
        self.assertGreater(altin.bitis_reel, 100.0)
        self.assertGreater(dengeli.bitis_reel, altin.bitis_reel)
        self.assertGreater(hibrit.bitis_reel, dengeli.bitis_reel)

    def test_markdown_rapor_olustur(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            hedef = Path(tmp) / "rapor.md"
            yol = markdown_rapor_olustur(hedef)
            self.assertTrue(yol.exists())
            metin = yol.read_text(encoding="utf-8")
            self.assertIn("İTİBARİ PARA ERİME ANALİZİ", metin)
            self.assertIn("TARİHSEL BACKTEST", metin)


if __name__ == "__main__":
    unittest.main()
