# 02. Deflasyon, Likidite Krizleri ve Sistemin Yapısal Riskleri

> *"Altın standardı parayı siyasilerden korur; ancak ekonomiyi likidite paniklerinden korumaz."*

Tam altın para düzenini savunurken yalnızca enflasyonun tasfiyesine odaklanmak tek taraflı bir analiz olur. Sabit veya çok yavaş büyüyen bir para arzının **deflasyon**, **kredi daralması** ve **bankacılık panikleri** üzerindeki etkilerini net biçimde ayrıştırmak gerekir.

---

## 1. İki Farklı Deflasyon Türü

Ekonomi literatüründe "fiyatların düşmesi" tek bir olgu değildir. Altın standardında iki tamamen farklı mekanizma ortaya çıkar:

| Özellik | Verimlilik Deflasyonu (Sağlıklı) | Borç-Deflasyon Sarmalı (Yıkıcı) |
| :--- | :--- | :--- |
| **Kaynak** | Teknoloji, otomasyon, ucuz enerji, ölçek ekonomisi | Para arzı daralması, banka iflasları, kredi çöküşü |
| **Fiyat Hareketi** | Kademeli, öngörülebilir düşüş (yıllık %1–%3) | Ani ve sert çöküş (yıllık %10+) |
| **Reel Ücretler** | Yükselir; işçi aynı altınla daha çok mal alır | Nominal ücretler düşer, işsizlik fırlar |
| **Borç Yükü** | Yönetilebilir | Nominal borç sabit kalırken gelir düşer → **iflas dalgası** |
| **Tarihsel Örnek** | 1873–1896 ABD/İngiltere sanayileşme dönemi | 1929–1933 Büyük Buhran |

### Fisher Denkleminden Okuma

Klasik miktar teorisi denklemi:

$$M \cdot V = P \cdot Y$$

Burada:
* $M$: Para arzı (altın standardında yıllık ~%1,7 artar)
* $V$: Paranın dolaşım hızı
* $P$: Genel fiyat düzeyi
* $Y$: Reel mal ve hizmet üretimi (teknolojik büyümeyle yıllık ~%3–%4 artar)

$V$ sabit varsayıldığında, $Y$ üretimi $M$ altın arzından hızlı büyüdükçe fiyat düzeyi $P$ doğal olarak düşer:

$$\Delta P \approx \Delta M - \Delta Y \approx \%1{,}7 - \%3{,}5 = -\%1{,}8$$

Bu senaryoda bugün **1,00 Ata Lira** olan bir ürün sepeti, 10 yıl sonra verimlilik artışı sayesinde yaklaşık **0,83 Ata Lira** seviyesine geriler.

---

## 2. Ertelenmiş Tüketim ve Yatırım Yavaşlaması Riski

Sürekli fiyat düşüşünün psikolojik ve davranışsal bir yan etkisi vardır:
1. **Harcama Erteleme:** Tüketici, *"Bu ürün gelecek yıl daha az altına alınabilecek"* düşüncesiyle zorunlu olmayan (dayanıklı tüketim, konut, lüks) harcamaları erteler.
2. **Yüksek Reel Faiz:** Nominal faiz sıfıra yaklaşsa bile fiyatlar %3 düşüyorsa reel borçlanma maliyeti +%3 olur. Bu durum girişimcilerin yeni fabrika ve yatırım iştahını baskılar.
3. **Nakit İstifleme (Hoarding):** Paranın dolaşım hızı ($V$) düşer. $V$ düştükçe $M \cdot V$ daralır ve deflasyon kendi kendini besler.

---

## 3. Irving Fisher'ın Borç-Deflasyon Sarmalı (1933)

Altın standardı ile **kısmi rezervli bankacılık** (fractional reserve banking) aynı anda var olduğunda sistem kırılganlaşır. Kriz anında yaşanan zincirleme reaksiyon:

```mermaid
flowchart TD
    A["Varlık Balonu Patlar / Güven Şoku"] --> B["Mudiler Bankalardan Fiziksel Altın Çeker"]
    B --> C["Bankalar Kredileri Geri Çağırır"]
    C --> D["Şirketler Borç Ödemek İçin Zararına Satış Yapar"]
    D --> E["Fiyatlar Çöker (Şiddetli Deflasyon)"]
    E --> F["Reel Borç Yükü Artar, İflaslar Yayılır"]
    F --> B
```

---

## 4. Son Kredi Merci (Lender of Last Resort) Eksikliği

Modern itibari sistemlerde bir bankacılık paniği çıktığında merkez bankası (Fed, ECB, TCMB) sınırsız likidite sağlayarak ödeme sisteminin donmasını engelleyebilir (Walter Bagehot kuralı: *panik anında iyi teminat karşılığı yüksek faizle sınırsız borç ver*).

Tam altın standardında ise:
* Merkez bankası elindeki **fiziksel altın rezerviyle sınırlıdır**.
* Panik anında karşılıksız banknot basarsa kendi altın paritesini kaybeder ve kur çöker.
* Bu nedenle likidite krizlerinde sistem dışarıdan kurtarılamaz; temizlik **iflaslar ve borç silinmeleri** yoluyla sert biçimde gerçekleşir.

---

## 5. Gresham Yasası ve Kısmi Rezerv Çelişkisi

> *"Kötü para, iyi parayı piyasadan kovar."* — Sir Thomas Gresham

Tarihte saf altın sikkeler dolaşımda iken devletler sık sık sikkenin altın ayarını düşürerek (tağşiş / debasement) veya altına tam karşılığı olmayan kağıt sertifikalar çıkararak harcamalarını finanse etmiştir. Böyle bir durumda:
* Halk, saf altın sikkeleri (iyi para) yastık altında saklar veya eritir.
* Günlük alışverişte ayarı bozuk sikke veya kağıt parayı (kötü para) harcar.
* Sonuçta fiziksel altın dolaşımdan çekilir ve piyasa fiilen itibari paraya kayar.

> [!IMPORTANT]
> Bu nedenle tam altın standardının sürdürülebilirliği yalnızca altının varlığına değil, **%100 rezerv disiplinini** (kağıt/dijital taleplerin tam fiziksel karşılığa sahip olmasını) koruyan kurumsal denetime bağlıdır.

---

**Önceki Bölüm:** [01. Klasik Altın Standardı](01-klasik-altin-standardi.md) | **Sonraki Bölüm:** [03. 1929 Buhranı, Bretton Woods ve 1971 Nixon Şoku](03-1929-buhrani-ve-nixon-soku.md)
