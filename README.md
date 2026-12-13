# Back-To-Gold: İtibari Para Çıkmazı ve Altına Dönüş Tezi

> *"Kağıt para eninde sonunda içsel değerine, yani sıfıra geri döner."* — Voltaire

Bu depo; modern itibari (*fiat*) para rejimlerinin tarihsel erime döngülerini, merkez bankalarının yeniden fiziksel altına yönelişini ve tam rezervli bir **Altın Standardı** (örneğin **1 Ata Lira = 1 Birim**) sisteminin makroekonomik dinamiklerini inceleyen açık kaynaklı bir **araştırma ve Python simülasyon** arşividir.

---

## 1. Temel Tez: Neden "Back to Gold"?

Tarih boyunca devlet otoritesiyle basılan tüm karşılıksız paralar, bütçe açıklarını kapatma ve parasal genişleme iştahı nedeniyle alım gücünü yitirmiştir:

* **İtibari Paranın Erozyonu:** 1913'te Fed kurulduğunda **100 $** olan tüketim sepeti, bugün **3.200 $+** seviyesine yükselmiştir (alım gücünde **%96'yı aşan** kayıp).
* **Emtianın Kalıcılığı:** Altın bir devlet taahhüdü değil, fiziksel bir elementtir. Arzı yalnızca madencilik maliyeti ve yer altındaki rezervlerle (yıllık ortalama **%1,5 – %2,0** artış) sınırlıdır.
* **Karşı Taraf Riski Yokluğu:** Fiziksel altın, başka bir kurumun veya devletin ödeme sözüne bağlı olmayan tek küresel rezerv varlıktır.

---

## 2. Para Rejimleri Karşılaştırması

| Kriter | İtibari Para Düzeni (TL / USD / EUR) | Tam Altın Para Düzeni (1 Ata Lira = 1 Birim) |
| :--- | :--- | :--- |
| **Para Arzı Esnekliği** | Sınırsız; emisyon ve kredi genişlemesiyle büyür. | Katı; yeryüzündeki fiziksel altın stoğu ile sınırlıdır. |
| **Fiyat Eğilimi** | Kronik enflasyon. | **Verimlilik deflasyonu** (teknolojiyle fiyatların düşmesi). |
| **Kriz Müdahalesi** | Faiz indirimi ve parasal genişleme (QE). | Merkez bankası karşılıksız likidite basamaz. |
| **Mali Disiplin** | Bütçe açıkları borçlanma ve para basımıyla finanse edilir. | Harcama kapasitesi gerçek altın rezerviyle kısıtlıdır. |
| **Uzun Vadeli Saklama** | Zamanla erir, enflasyona karşı koruma gerektirir. | Alım gücünü yüzyıllar boyu korur. |

---

## 3. Sistemin İki Yüzü: Kazançlar ve Yapısal Riskler

Bu çalışma, altın standardını yalnızca tek taraflı övmek yerine hem avantajlarını hem de yapısal risklerini dengeli biçimde modeller:

1. **Enflasyonun Tasfiyesi:** Bugün `1,00 Ata Lira` olan bir ürün sepeti, teknolojik verimlilik altın madenciliğinden hızlı büyüdükçe zamanla `0,80` – `0,70 Ata Lira` seviyelerine geriler.
2. **Deflasyonist Durgunluk Sarmalı:** Fiyatların sürekli düşmesi beklentisi, tüketicilerin harcamayı ertelemesine ve reel borç yükünün ağırlaşmasına yol açabilir.
3. **Likidite ve Son Kredi Merci Eksikliği:** 1929 Büyük Buhranı'nda görüldüğü üzere, bankacılık paniklerinde piyasaya acil likidite sağlanamaması krizleri derinleştirir.
4. **Üretken Varlık Ayrımı:** Altın mükemmel bir **değer saklama aracıdır (sigorta)**; ancak kira, temettü veya nakit akışı üretmediği için uzun vadeli servet büyümesinde üretken varlıklarla dengelenmesi gerekir.

---

## 4. Depo Mimarisi

```text
Back-To-Gold/
├── README.md
├── LICENSE
├── requirements.txt
├── docs/
│   ├── 01-klasik-altin-standardi.md
│   ├── 02-deflasyon-ve-likidite-krizleri.md
│   ├── 03-1929-buhrani-ve-nixon-soku.md
│   ├── 04-itibari-paranin-omru-ve-rezerv-donusumu.md
│   └── 05-dijital-altin-bitcoin-ve-cbdc.md
├── sim/
│   ├── __init__.py
│   ├── veri.py
│   ├── itibari_erime_analizi.py
│   ├── satin_alma_gucu.py
│   ├── altin_standardi_makro.py
│   ├── portfoy_karsilastirma.py
│   └── cli.py
└── tests/
    └── test_simulations.py
```

---

## 5. Araştırma Dokümanları (`docs/`)

| # | Doküman | Kapsam |
| :--- | :--- | :--- |
| 01 | [Klasik Altın Standardı (1870–1914)](docs/01-klasik-altin-standardi.md) | Darphane paritesi, Ata Lira (6,6147 g saf altın) modeli, David Hume'un Fiyat-Altın Akım mekanizması ve 1914 kırılması. |
| 02 | [Deflasyon ve Likidite Krizleri](docs/02-deflasyon-ve-likidite-krizleri.md) | Verimlilik deflasyonu vs. Irving Fisher'ın borç-deflasyon sarmalı, son kredi merci eksikliği ve Gresham Yasası. |
| 03 | [1929 Buhranı ve 1971 Nixon Şoku](docs/03-1929-buhrani-ve-nixon-soku.md) | Executive Order 6102, Bretton Woods, Triffin İkilemi ve 15 Ağustos 1971 sonrası küresel itibari deney. |
| 04 | [İtibari Paranın Ömrü ve Rezerv Dönüşümü](docs/04-itibari-paranin-omru-ve-rezerv-donusumu.md) | Kağıt paraların 4 aşamalı yaşam döngüsü, 1913–2025 USD erimesi ve merkez bankalarının fiziksel altına dönüşü. |
| 05 | [Dijital Altın, Bitcoin ve CBDC](docs/05-dijital-altin-bitcoin-ve-cbdc.md) | Fiziksel Altın, Bitcoin (21M tavan), Tokenize Altın (PAXG/XAUT) ve CBDC'lerin karşılaştırmalı analizi. |

---

## 6. Kurulum ve Simülasyonları Çalıştırma

Simülasyon paketi **harici bağımlılık gerektirmez**; yalnızca Python 3.9+ standart kütüphanesi ile çalışır.

```bash
git clone https://github.com/bahattinyunus/Back-To-Gold.git
cd Back-To-Gold
```

### Birleşik CLI ile Tüm Analizleri Çalıştırma

```bash
# Tüm simülasyonları tek seferde çalıştır
python -m sim.cli

# Alt modülleri ayrı çalıştır
python -m sim.cli erime --enflasyon 0.08 --yil 40
python -m sim.cli satin-alma --enflasyon 0.10 --yil 30
python -m sim.cli makro --yil 20 --kriz-yili 10
python -m sim.cli portfoy --yil 30

# Tüm sonuçları tek bir Markdown raporuna kaydet
python -m sim.cli rapor --cikti output/simulasyon_raporu.md
```

### Bağımsız Betikler Olarak Çalıştırma

```bash
python sim/itibari_erime_analizi.py --senaryolar
python sim/satin_alma_gucu.py
python sim/altin_standardi_makro.py
python sim/portfoy_karsilastirma.py
```

### Testleri Çalıştırma

```bash
python -m unittest discover -s tests -v
```

---

## 7. Lisans

Bu proje [MIT Lisansı](LICENSE) altında açık kaynak olarak sunulmaktadır. İçerikler eğitim, araştırma ve makroekonomik modelleme amaçlıdır; yatırım tavsiyesi niteliği taşımaz.

---

<!-- ARAT-DYNAMICS-BRAND -->
<div align="center">

<h3>Back To Gold — SİSTEM TASARIMI</h3>

<p>
  <i>Disiplinler arası sistem düşüncesi ve ileri teknoloji odağında geliştirilen proje.</i>
</p>

<p>
  <a href="https://github.com/ARAT-DYNAMICS">
    <img src="https://img.shields.io/badge/ARAT_DYNAMICS-ENGINEERING-0B1F3A?style=for-the-badge" alt="Arat Dynamics Engineering" />
  </a>
  <a href="https://github.com/bahattinyunus/Back-To-Gold#readme">
    <img src="https://img.shields.io/badge/PROJECT%20FOCUS-S%C4%B0STEM%20TASARIMI-C8102E?style=for-the-badge" alt="PROJECT FOCUS: SİSTEM TASARIMI" />
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/OPEN_SOURCE-ARAT_DYNAMICS-1E293B?style=for-the-badge" alt="Open source by Arat Dynamics" />
  </a>
</p>

<p>
  <strong>Building What Comes Next</strong><br/>
  <sub>Tasarım &amp; Mühendislik: <a href="https://github.com/ARAT-DYNAMICS"><strong>Arat Dynamics</strong></a> &nbsp;·&nbsp; <a href="https://github.com/bahattinyunus"><strong>Bahattin Yunus ÇETİN</strong></a></sub>
</p>

<p>
  <sub><a href="https://github.com/bahattinyunus/Back-To-Gold#readme">↑ Başa Dön</a></sub>
</p>

</div>
<!-- /ARAT-DYNAMICS-BRAND -->
