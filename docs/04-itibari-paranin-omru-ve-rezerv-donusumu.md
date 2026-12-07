# 04. İtibari Paranın Ömrü ve Küresel Rezerv Dönüşümü

> *"Kağıt para eninde sonunda içsel değerine, yani sıfıra geri döner."* — Voltaire

## 1. Tarihsel Döngü: Neden Her Kağıt Para Sıfıra Döner?

Tarihte dolaşıma sokulan itibari (fiat) para birimlerinin ortalama ömrü birkaç on yılla sınırlıdır. Roma Denarius'unun gümüş içeriğinin düşürülmesinden Fransız *Assignat*larına, Weimar Markı'ndan modern gelişmekte olan ülke para birimlerine kadar döngü dört aşamada tekrarlanır:

```mermaid
flowchart LR
    A["1. Altın/Gümüş Çapası<br/>(Güven İnşası)"] --> B["2. Kısmi Rezerv ve Esneme<br/>(Savaş / Kriz Finansmanı)"]
    B --> C["3. Çapanın Koparılması<br/>(Örn. 1971 Nixon Şoku)"]
    C --> D["4. Enflasyon / Rejim Değişimi<br/>(Yeni Sert Varlığa Dönüş)"]
```

1. **Altın/Gümüş Çapası:** Halkın güvenini kazanmak için yeni para birimi fiziksel değerli madene endekslenir.
2. **Kısmi Rezerv ve Esneme:** Savaş, ekonomik durgunluk veya popülist harcama baskısıyla kasadaki altından daha fazla kağıt/dijital para yaratılır.
3. **Çapanın Koparılması:** Altına çevrilebilirlik "geçici olarak" askıya alınır ve para tamamen devlet taahhüdüne dönüşür.
4. **Alım Gücü Erozyonu veya Rejim Değişimi:** Borç/GSYİH yükü sürdürülemez hale geldiğinde para birimi alım gücünü hızla yitirir; güveni yeniden tesis etmek için sistem tekrar sert bir varlığa (altın veya yeni bir çıpa) yönelir.

---

## 2. ABD Doları'nın ve Küresel İtibari Paraların Erozyonu

ABD Doları, modern çağın en güçlü rezerv parası olmasına rağmen, 1913'te Federal Reserve'ün (Fed) kuruluşundan bu yana alım gücünün **%96'sından fazlasını** kaybetmiştir:

| Yıl | 1913'te 100 $ Olan Sepetin Maliyeti | 100 $'ın Kalan Alım Gücü | Altın Fiyatı (USD/Ons) |
| :--- | :--- | :--- | :--- |
| **1913** | 100 $ | 100,00 $ | 20,67 $ |
| **1934** | 135 $ | 74,07 $ | 35,00 $ |
| **1971** | 409 $ | 24,45 $ | 40,80 $ |
| **1980** | 832 $ | 12,02 $ | 615,00 $ |
| **2000** | 1.739 $ | 5,75 $ | 279,00 $ |
| **2020** | 2.615 $ | 3,82 $ | 1.770,00 $ |
| **2025** | ~3.200 $ | ~3,12 $ | ~3.000+ $ |

*Not: 1913'te 100 $ ile yaklaşık **4,84 ons** fiziksel altın alınabiliyordu. Aynı 4,84 ons altın bugün yaklaşık **14.500 $+** değerindedir; yani altın yalnızca enflasyona karşı korumakla kalmamış, reel satın alma gücünü koruyarak itibari erimeyi açıkça ortaya koymuştur.*

---

## 3. Merkez Bankalarının Sessiz Dönüşü (2022–2026)

2020 sonrası dönemde iki yapısal gelişme, merkez bankalarının rezerv yönetimini kökten değiştirdi:
1. **Küresel Borç Sarmalı:** Gelişmiş ülkelerde kamu borcu/GSYİH oranları %100–%250 bandına yerleşti; devlet tahvillerinin "risksiz varlık" algısı zayıfladı.
2. **Rezervlerin Silahlaşması:** 2022'de döviz rezervlerinin jeopolitik yaptırımlarla dondurulabilmesi, başka bir ülkenin yükümlülüğü olan tahvillerin **karşı taraf riski (counterparty risk)** taşıdığını gösterdi.

Bunun sonucunda:
* **Çin, Hindistan, Türkiye, Polonya, Singapur ve Orta Doğu** merkez bankaları 2022'den itibaren üst üste yıllık **1.000 tonun üzerinde** net fiziksel altın alımı gerçekleştirdi (tarihsel ortalamanın iki katından fazla).
* Pek çok merkez bankası, yurtdışında (Londra/New York) sakladığı fiziksel altınları kendi sınırları içine geri taşıma (*repatriation*) politikası izlemeye başladı.
* Altın, küresel merkez bankası rezervlerinde Euro'yu geride bırakarak **en büyük ikinci rezerv varlık** konumuna yükseldi.

> [!IMPORTANT]
> **Karşı Taraf Riski (Counterparty Risk):** Bir devlet tahvili veya banka mevduatı, bir başkasının ödeme sözüdür. Fiziksel altın ise kimsenin borcu olmayan, temerrüde düşmeyen tek küresel rezerv varlıktır.

---

## 4. Değer Saklama vs. Sermaye Büyümesi (Portföy Dengesi)

Bireysel ve kurumsal ölçekte itibari paradan altına geçiş, **alım gücü erimesini durduran savunma hattıdır**. Ancak stratejik bir ayrım yapmak şarttır:

* **Altın = Finansal Sigorta:** Yüzyıllar boyunca satın alma gücünü korur, kriz ve enflasyon şoklarında kalkan görevi görür. Fakat kira, temettü veya faiz gibi **nakit akışı üretmez**.
* **Üretken Varlıklar = Büyüme Motoru:** Karlı şirket hisseleri, teknoloji girişimleri, verimli tarım/gayrimenkul varlıkları reel değer üretir ve bileşik getiri sağlar.

Bu nedenle uzun vadeli servet yönetiminde ideal yaklaşım "ya hep ya hiç" değil, **savunma (altın) ile hücumun (üretken varlıklar)** dengelenmesidir. Bu dengeyi sayısal olarak test etmek için `sim/portfoy_karsilastirma.py` simülasyonunu inceleyebilirsiniz.

---

**Önceki Bölüm:** [03. 1929 Buhranı ve Nixon Şoku](03-1929-buhrani-ve-nixon-soku.md) | **Sonraki Bölüm:** [05. Dijital Altın, Bitcoin ve CBDC](05-dijital-altin-bitcoin-ve-cbdc.md)
