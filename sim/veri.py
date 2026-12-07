"""Back-To-Gold tarihsel referans veri setleri ve fiziksel altın sabitleri."""

from __future__ import annotations

from dataclasses import dataclass

# Fiziksel Altın ve Ata Lira (Cumhuriyet Altını) Sabitleri
TROY_ONS_GRAM: float = 31.1034768
ATA_LIRA_BRUT_GRAM: float = 7.216
ATA_LIRA_AYAR: float = 22.0 / 24.0  # %91,6667 saflık (22 Ayar)
ATA_LIRA_SAF_GRAM: float = ATA_LIRA_BRUT_GRAM * ATA_LIRA_AYAR  # ~6,6147 gram 24K saf altın
ATA_LIRA_ONS: float = ATA_LIRA_SAF_GRAM / TROY_ONS_GRAM  # ~0,21267 troy ons

# Uzun dönem küresel yıllık fiziksel altın arz artışı (maden üretimi / toplam stok)
YILLIK_ALTIN_ARZ_ARTISI: float = 0.017  # %1,7


@dataclass(frozen=True)
class TarihselVeriNoktasi:
    """ABD TÜFE (CPI-U) ve yıllık ortalama ons altın fiyatı referans noktası."""

    yil: int
    cpi_endeksi: float  # 1913 = 9.9 bazlı yaklaşık US CPI-U
    altin_usd_ons: float  # USD / Troy Ons
    not_bilgisi: str = ""


# Tarihsel kilometre taşları (US BLS CPI-U & LBMA/Hazine referans fiyatları)
TARIHSEL_USD_ALTIN: tuple[TarihselVeriNoktasi, ...] = (
    TarihselVeriNoktasi(1913, 9.9, 20.67, "Fed kuruldu; Klasik Altın Standardı"),
    TarihselVeriNoktasi(1920, 20.0, 20.67, "I. Dünya Savaşı sonrası enflasyon dalgası"),
    TarihselVeriNoktasi(1929, 17.1, 20.67, "Büyük Buhran başlangıcı"),
    TarihselVeriNoktasi(1934, 13.4, 35.00, "Altın Rezerv Yasası; USD %41 devalüe edildi"),
    TarihselVeriNoktasi(1944, 17.6, 35.00, "Bretton Woods Sistemi kuruldu"),
    TarihselVeriNoktasi(1960, 29.6, 35.27, "Triffin İkilemi uyarısı"),
    TarihselVeriNoktasi(1971, 40.5, 40.81, "Nixon Şoku; altın penceresi kapatıldı"),
    TarihselVeriNoktasi(1980, 82.4, 615.00, "Stagflasyon ve Volcker şoku zirvesi"),
    TarihselVeriNoktasi(1990, 130.7, 383.51, "Soğuk Savaş sonu"),
    TarihselVeriNoktasi(2000, 172.2, 279.11, "Dot-com dönemi; altın dip seviyesi"),
    TarihselVeriNoktasi(2008, 215.3, 871.96, "Küresel Finans Krizi ve QE başlangıcı"),
    TarihselVeriNoktasi(2015, 237.0, 1160.06, "Düşük faiz dönemi"),
    TarihselVeriNoktasi(2020, 258.8, 1769.64, "Pandemi parasal genişlemesi"),
    TarihselVeriNoktasi(2024, 313.7, 2386.20, "Merkez bankalarının rekor altın alımları"),
    TarihselVeriNoktasi(2025, 321.5, 3050.00, "Çok kutuplu rezerv dönüşümü"),
)


ENFLASYON_SENARYOLARI: dict[str, float] = {
    "Hedef Enflasyon (%2)": 0.02,
    "ABD Uzun Dönem (%3,2)": 0.032,
    "Küresel Ortalama (%4)": 0.04,
    "Yüksek Enflasyon (%10)": 0.10,
    "Kronik Enflasyon (%35)": 0.35,
}
