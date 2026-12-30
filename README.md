# SİPER Ürün-1 fırlatma aracı, 1:72 3D baskı maketi

> **Baskı öncesi** · [Güncel parça ayarları ve 3MF dosyaları](BASKI.md). Aşağıdaki yön, destek veya kenarlık önerileri farklıysa güncel tabloyu kullanın.

> **Uyarı:** Resmi olmayan bir hobi maketidir. ASELSAN, ROKETSAN, TÜBİTAK SAGE, SSB, MSB, Türk Silahlı Kuvvetleri, Mercedes-Benz veya başka bir kurumla bağlantısı yoktur.
> Ölçüler ve ayrıntılar kamuya açık sayfa ve fotoğraflardan çıkarılmıştır; teknik referans olarak kullanılmamalıdır.

SİPER Ürün-1 hava savunma sisteminin fırlatma aracının basılabilir maketi: Mercedes-Benz Zetros 6x6 çekici, iki dingilli yarı römork ve altı kapalı fırlatma kutusu.
Yalnız dış görünüş, durağan sergi maketidir. Mühimmat ve iç yapı modellenmedi.

Henüz basılıp denenmedi.

![3/4 görünüm](render_34.png)

| Yol konumu | Dik konum |
|---|---|
| ![yan](render_yan.png) | ![dik](render_dik.png) |

## Hizmette olduğunun kaynağı

SİPER Ürün-1, 28 Ekim 2024'te envantere girdi: [Anadolu Ajansı](https://www.aa.com.tr/tr/savunma-sanayisi/celik-kubbenin-caydirici-gucu-siper-urun-1-sistemi-envantere-girdi/3377216), [TRT Haber](https://www.trthaber.com/haber/savunma/siper-envantere-girdi-884940.html), [TurDef](https://turdef.com/article/siper-product-1-long-range-ad-system-enters-inventory) (fırlatıcının treyler olduğu da burada geçer).

## Ölçüler (1:72)

Açıklanan tek ölçü fırlatma kutusudur: 6450 x 850 x 800 mm ([fuar panosu, DonanımHaber](https://www.donanimhaber.com/celik-kubbe-nin-neferi-siper-urun-2-ilk-defa-sergilendi--183848)). Panoda Ürün-1'in platformu "semi treyler" olarak yazılır.
Araç ölçüleri, bu kutu ölçek alınarak teslimat töreni fotoğrafından hesaplandı. Kesin ölçü değildir.

| | Tahmin edilen gerçek | Maket |
|---|---|---|
| Fırlatma kutusu | 6,45 x 0,85 x 0,80 m | 89,6 x 11,8 x 11,1 mm |
| Toplam boy | 21,1 m | 292,6 mm |
| Römork eni | 2,65 m | 36,8 mm (aynalarla 40,8) |
| Kabin tavanı | 2,9 m | 40 mm |
| Kutuların üstü, yol konumu | 3,9 m | 54,5 mm |
| Kutuların ucu, dik konum | 8,7 m | 121 mm |
| Teker çapı | 1,2 m | 16,7 mm |
| Dingil arası, römork | 1,59 m | 22,1 mm |
| Dingil arası, çekici | 4,33 + 1,46 m | 60,1 + 20,3 mm |

Stand 310 x 53 mm, iki parça.

## Parçalar

| STL | Parça | Baskı yönü | Renk |
|---|---|---|---|
| `1_romork_arka` | römorkun arka yarısı, tekerlekler, egzoz saptırıcı, arka ayaklar | güvertesi tablada (baş aşağı) | kum, lastik ve saptırıcı yanları siyah, hortumlar kırmızı |
| `2_romork_on` | römorkun ön şasesi, basamak, krikolar, park ayakları, kabin altı merdiveni | üstü tablada (baş aşağı) | kum, ayak uçları siyah |
| `3_romork_ust` | kumanda dolabı, büyük ön dolap, kaz boynu, stepne, direkçik | dik | kum, stepne ve hortumlar siyah |
| `4_cekici_alt` | çekici şasesi, altı teker, depo, tampon | üstü tablada (baş aşağı) | kum, lastik ve tampon siyah |
| `5_cekici_ust` | kabin, kaput, dolaplar, beşinci teker | dik | kum, camlar koyu, sinyaller turuncu |
| `6_kutular` | altı fırlatma kutusu ve alt çerçeve | üstü tablada (baş aşağı) | kum, arka kapaklar kırmızı |
| `7_destek_2adet` | dik konum kaldırma çerçevesi, sağ ve sol bir arada | yatık | kum |
| `8_pim_4adet` | dört ayrı geçme pimi | yatık | görünmez |
| `9_stand_arka` | standın arka yarısı | alt yüzü tablada | antrasit, yazı beyaz |
| `10_stand_on` | standın ön yarısı | alt yüzü tablada | antrasit, yazı beyaz |

![parçalar](render_parcalar.png)

## Baskı

0,4 mm uç, 0,12 mm katman, 3 duvar, %15 dolgu, destek yok. STL'ler baskı yönünde kaydedilmiştir, döndürmeyin.
En uzun parça standın arka yarısıdır (160,9 mm); A1 mini tablasına düz sığar.
Antenler ve vinç direkçiği yaklaşık 1 ile 1,6 mm kalınlığındadır, parçayı tabladan alırken dikkat edin.
Arkadaki iki hortum 1,3 mm kalınlığındadır ve alt kısımları boştadır; `1_romork_arka` parçasında hortumlardan tutmayın.
`renksiz_STL` tek renk baskı içindir. Renkler yalnız `renkli_OBJ` ve `renkli_GLB` dosyalarındadır, tek renk basarsanız elle boyayın.

## Geçmeler

Her yanda boşluk 0,13 mm, ağızlar pahlı.

| Birleşme | Pim | Giriş |
|---|---|---|
| Ön şase – arka yarı | 5 mm yüksekliğinde iki dil, biri 6 mm biri 4 mm geniş | yatay, 5,5 mm |
| Üst yapı – ön şase | iki ayrı pim, bir köşesi kırık 4 x 3 mm | her yanda 2,7 mm (yuva 3,2 mm) |
| Çekici üstü – çekici altı | aynı iki pim | her yanda 2,7 mm (yuva 3,2 mm) |
| Römork – çekici (beşinci teker) | D pim | 3 mm |
| Kutular – güverte veya destek | dört dikdörtgen pim, iç köşesi kırık; öndekiler 3,8 mm, arkadakiler 3 mm uzun | 3,5 mm |
| Destek – güverte | dört pim, kutularınkiyle aynı | 3,5 mm |

![montaj kesitleri](render_montaj.png)

## Montaj sırası

1. Ön şasenin iki dilini arka yarıya sokun. Geniş dil sol taraftadır.
2. Ön şaseye iki pim koyun, üst yapıyı oturtun.
3. Çekici altına iki pim koyun, çekici üstünü oturtun.
4. Römorkun kaz boynunu çekicinin D pimine indirin.
5. Yol konumu: kutuları doğrudan güvertedeki dört yuvaya oturtun.
   Dik konum: önce iki destek çerçevesini güverteye takın (eğik koldaki pim yuvaları çerçevenin yalnız bir düz yüzüne açıktır; açık yüzler birbirine, kapalı yüzler dışa baksın; kırık pim köşesi yüzünden sol ve sağ çerçeve yer değiştirince oturmaz), sonra kutuları çerçevelerin eğik yüzündeki pim yerlerine, yukarı arka taraftan yerleştirin.
6. Standın iki yarısını kırlangıç dillerle birleştirip aracı yuvalara oturtun.

Destek çerçeveleri yol konumunda kullanılmaz.

**Yapıştırma.** Ön şasenin iki dilini, `8_pim_4adet` pimlerini (üst yapı ve çekici üstü) ve standın iki yarısını yapıştırın. Kutuları ve destek çerçevelerini yapıştırmayın; yol ve dik konum arasında sökülüp takılırlar. Beşinci teker pimi ve aracın stand yuvaları isteğe bağlıdır.

## Dış ayrıntılar

- Kabin: eğik tek parça ön cam ve silecekler, içeride kalan camlar ve çerçeveleri, kaputa oyulu dilimli ızgara, çamurluktaki oval sinyal lambaları, aynalar, sağda hava borusu, tavan kapağı ve ikaz lambaları.
- Çekici: altı açık ince tampon kirişi, yuvarlak lambalar, çekme kancaları, vinç kutusu, yakıt tankı, filtre kutusu, basamaklar, kabin arkası dolaplar, beşinci teker, oluklu kanallar.
- Tekerlekler: lastik siyah, jant gövde renginde, göbek diski ve altı delik.
- Römork: yan dolaplar ve kapak çizgileri, merdivenler, kriko silindirleri, park ve arka destek ayakları, arka saptırıcıda çapraz kafes, iki stop lambası grubu ve üç takoz, altından sarkan iki U hortum, havalandırmalı kutu, kumanda dolabı ve çapraz bağları, stepne, direkçik, antenler.
- Kutular: 3 yan yana 2 kat. Yan sütunların önü düz, orta sütun daralan ağızlı. Panel çizgileri, kırmızı arka kapaklar.

| ![ön yakın plan](render_detay_on.png) | ![arka](render_arka.png) |
|---|---|

![stand](render_stand.png)

## Emin olunmayanlar

- Araç ölçüleri tek bir fotoğraftan perspektif hesabıyla çıkarıldı; boyda yüzde 5 kadar hata olabilir.
- Tam karşıdan ve tam yandan fotoğraf bulunamadı. Ön yüz ve sol yan, 3/4 fotoğraflardan tahmin edildi. Sol yan sağın aynısı yapıldı (hava borusu yalnız sağda).
- Dik konum açısı 65 derece alındı. Atış görüntüsünden göz kararı ölçüldü, resmi değer değildir.
- Gerçek kaldırma düzeneği (hidrolik silindirlerin yeri ve sayısı) fotoğraflarda net görünmüyor. Destek çerçevesi onun sadeleştirilmiş bir temsilidir.
- Üst yapının ve dolapların arka yüzü, römorkun alt tarafı yaklaşıktır.
- Arka kafesin kiriş düzeni ve hortumların bağlandığı noktalar tek arka 3/4 fotoğraftan sadeleştirilerek alındı.
- Ön tamponun altı, kaz boynu altındaki oluklu kanallar ve hortumlar sadeleştirildi.
- Basılabilmesi için tekerlek üstleri çamurluk altında gövdeye bağlandı, şase araları dolu yapıldı.

Bilerek konmayanlar: firma logoları ve yazıları, kablo ve hortumların çoğu, ızgaradaki yıldız, teker yanak yazıları, kutu üstündeki küçük yazılar.

## Dosyalar ve yeniden üretme

`siper.py` (manifold3d, numpy, fontTools; yazı için Windows'taki Arial Bold) STL'leri, `siper_blender.py` renkli modelleri, `siper.blend` dosyasını ve renderları üretir. `ortak.py` geçme, yazı, stand ve dışa aktarma yardımcılarıdır.

```
python siper.py
blender --background --factory-startup --python siper_blender.py -- .
```

## Fotoğraf kaynakları

Yalnız bakmak için kullanıldı, depoda yoktur:

- DefenceTurk, 2025 teslimat töreni: [ön 3/4](https://www.defenceturk.net/wp-content/uploads/2026/02/Siper-1-scaled.jpg), [arka 3/4](https://pbs.twimg.com/media/HFTftH8aYAANyrF.jpg)
- [ROKETSAN atış görseli, DonanımHaber](https://www.donanimhaber.com/images/images/haber/183594/src/siper-urun-1-hava-savunma-sistemi-tsk-envanterine-girdi183594_0.jpg) (dik konum)

## Lisans

Kod MIT (`LICENSE`), modeller ve görseller CC BY 4.0 (`LICENSE-MODELS`).
