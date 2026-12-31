[English](#english) · [Türkçe](#turkce)

![3/4 görünüm](render_34.png)

| Road position · Yol konumu | Upright position · Dik konum |
|---|---|
| ![yan](render_yan.png) | ![dik](render_dik.png) |

![parçalar](render_parcalar.png)

![montaj kesitleri](render_montaj.png)

| ![ön yakın plan](render_detay_on.png) | ![arka](render_arka.png) |
|---|---|

![stand](render_stand.png)

<a id="english"></a>

# SİPER Product-1 launcher vehicle, 1:72 3D-printable model

> **Before printing** · [Current per-part settings and 3MF files](BASKI.md). If the orientation, support or brim advice below differs, use the current table.

> **Warning:** This is an unofficial hobby model. It is not connected with ASELSAN, ROKETSAN, TÜBİTAK SAGE, SSB, MSB, the Turkish Armed Forces, Mercedes-Benz or any other organisation.
> Dimensions and details were taken from public pages and photos; do not use it as a technical reference.

A printable model of the launcher vehicle of the SİPER Product-1 air defence system: Mercedes-Benz Zetros 6x6 tractor, two-axle semi-trailer and six closed launch boxes.
Exterior only, a static display model. Ammunition and internals were not modelled.

It has not been printed or tried yet.

## Source for it being in service

SİPER Product-1 entered the inventory on 28 October 2024: [Anadolu Agency](https://www.aa.com.tr/tr/savunma-sanayisi/celik-kubbenin-caydirici-gucu-siper-urun-1-sistemi-envantere-girdi/3377216), [TRT Haber](https://www.trthaber.com/haber/savunma/siper-envantere-girdi-884940.html), [TurDef](https://turdef.com/article/siper-product-1-long-range-ad-system-enters-inventory) (which also says the launcher is a trailer).

## Size (1:72)

The only published dimension is the launch box: 6450 x 850 x 800 mm ([exhibition board, DonanımHaber](https://www.donanimhaber.com/celik-kubbe-nin-neferi-siper-urun-2-ilk-defa-sergilendi--183848)). The board gives the Product-1 platform as "semi trailer".
Vehicle dimensions were calculated from a delivery ceremony photo using this box as the scale. They are not exact.

| | Estimated real | Model |
|---|---|---|
| Launch box | 6.45 x 0.85 x 0.80 m | 89.6 x 11.8 x 11.1 mm |
| Overall length | 21.1 m | 292.6 mm |
| Trailer width | 2.65 m | 36.8 mm (40.8 with mirrors) |
| Cab roof | 2.9 m | 40 mm |
| Top of boxes, road position | 3.9 m | 54.5 mm |
| End of boxes, upright position | 8.7 m | 121 mm |
| Wheel diameter | 1.2 m | 16.7 mm |
| Axle spacing, trailer | 1.59 m | 22.1 mm |
| Axle spacing, tractor | 4.33 + 1.46 m | 60.1 + 20.3 mm |

Stand 310 x 53 mm, two pieces.

## Parts

| STL | Part | Print orientation | Colour |
|---|---|---|---|
| `1_romork_arka` | rear half of the trailer, wheels, exhaust deflector, rear legs | deck on the bed (upside down) | sand, tyres and deflector sides black, hoses red |
| `2_romork_on` | front chassis of the trailer, step, jacks, parking legs, ladder under the cab | top on the bed (upside down) | sand, leg ends black |
| `3_romork_ust` | control cabinet, large front cabinet, gooseneck, spare wheel, small mast | upright | sand, spare and hoses black |
| `4_cekici_alt` | tractor chassis, six wheels, tank, bumper | top on the bed (upside down) | sand, tyres and bumper black |
| `5_cekici_ust` | cab, hood, cabinets, fifth wheel | upright | sand, windows dark, indicators orange |
| `6_kutular` | six launch boxes and lower frame | top on the bed (upside down) | sand, rear covers red |
| `7_destek_2adet` | lifting frame for upright position, right and left together | lying down | sand |
| `8_pim_4adet` | four separate fitting pins | lying down | not visible |
| `9_stand_arka` | rear half of the stand | underside on the bed | anthracite, lettering white |
| `10_stand_on` | front half of the stand | underside on the bed | anthracite, lettering white |

## Printing

0.4 mm nozzle, 0.12 mm layers, 3 walls, 15% infill, no supports. The STLs are saved in print orientation; do not rotate them.
The longest part is the rear half of the stand (160.9 mm); it fits flat on the A1 mini bed.
The antennas and small crane mast are about 1 to 1.6 mm thick; take care when removing the part from the bed.
The two hoses at the back are 1.3 mm thick and their lower ends hang free; do not hold `1_romork_arka` by the hoses.
`renksiz_STL` is for single-colour printing. Colours are only in the `renkli_OBJ` and `renkli_GLB` files; if you print in one colour, paint by hand.

## Joints

Clearance is 0.13 mm on each side, mouths are chamfered.

| Joint | Pin | Insertion |
|---|---|---|
| Front chassis – rear half | two 5 mm high tongues, one 6 mm and one 4 mm wide | horizontal, 5.5 mm |
| Upper structure – front chassis | two separate pins, 4 x 3 mm with one clipped corner | 2.7 mm on each side (slot 3.2 mm) |
| Tractor top – tractor bottom | the same two pins | 2.7 mm on each side (slot 3.2 mm) |
| Trailer – tractor (fifth wheel) | D pin | 3 mm |
| Boxes – deck or support | four rectangular pins with the inner corner clipped; front ones 3.8 mm, rear ones 3 mm long | 3.5 mm |
| Support – deck | four pins, same as those of the boxes | 3.5 mm |

## Assembly order

1. Push the two tongues of the front chassis into the rear half. The wide tongue is on the left side.
2. Put two pins into the front chassis and seat the upper structure.
3. Put two pins into the tractor bottom and seat the tractor top.
4. Lower the trailer's gooseneck onto the D pin of the tractor.
5. Road position: seat the boxes straight into the four slots on the deck.
   Upright position: first fit the two support frames to the deck (the pin slots on the slanted arm are open to only one flat face of the frame; the open faces should face each other and the closed faces outward; because of the clipped pin corner, left and right frames do not fit if swapped), then place the boxes onto the pin seats on the slanted face of the frames from the upper rear side.
6. Join the two halves of the stand with the dovetail tongues and seat the vehicle in the sockets.

The support frames are not used in road position.

**Gluing.** Glue the two tongues of the front chassis, the `8_pim_4adet` pins (upper structure and tractor top) and the two halves of the stand. Do not glue the boxes and support frames; they are removed and fitted to switch between road and upright positions. The fifth wheel pin and the vehicle's stand sockets are optional.

## Exterior details

- Cab: slanted one-piece windscreen and wipers, recessed windows and frames, slatted grille cut into the hood, oval indicator lamps on the fenders, mirrors, air pipe on the right, roof hatch and warning lights.
- Tractor: thin bumper beam with open underside, round lamps, tow hooks, winch box, fuel tank, filter box, steps, cabinets behind the cab, fifth wheel, corrugated ducts.
- Wheels: tyre black, rim body colour, hub disc and six holes.
- Trailer: side cabinets and door lines, ladders, jack cylinders, parking and rear support legs, cross lattice on the rear deflector, two tail light groups and three chocks, two U hoses hanging below, vented box, control cabinet and its cross braces, spare wheel, small mast, antennas.
- Boxes: 3 side by side in 2 layers. Side columns have flat fronts, the middle column a tapering mouth. Panel lines, red rear covers.

## Uncertainties

- Vehicle dimensions were derived from a single photo by perspective calculation; length may be off by up to 5 percent.
- No straight front or straight side photo was found. The front face and left side were estimated from 3/4 photos. The left side was made the same as the right (the air pipe is on the right only).
- The upright angle was taken as 65 degrees. It was judged by eye from a firing image and is not an official value.
- The real lifting mechanism (position and number of hydraulic cylinders) is not clearly visible in photos. The support frame is a simplified representation of it.
- The rear faces of the upper structure and cabinets and the underside of the trailer are approximate.
- The beam layout of the rear lattice and the points where the hoses connect were taken, simplified, from a single rear 3/4 photo.
- The underside of the front bumper and the corrugated ducts and hoses under the gooseneck are simplified.
- To make it printable, the tops of the wheels were joined to the body under the fenders and the gaps in the chassis were filled.

Deliberately left out: company logos and lettering, most cables and hoses, the star on the grille, tyre sidewall lettering, small writing on the boxes.

## Files and regenerating

`siper.py` (manifold3d, numpy, fontTools; Arial Bold from Windows for lettering) produces the STLs; `siper_blender.py` produces the colour models, the `siper.blend` file and the renders. `ortak.py` holds the joint, lettering, stand and export helpers.

```
python siper.py
blender --background --factory-startup --python siper_blender.py -- .
```

## Photo sources

Used for reference only, not in the repository:

- DefenceTurk, 2025 delivery ceremony: [front 3/4](https://www.defenceturk.net/wp-content/uploads/2026/02/Siper-1-scaled.jpg), [rear 3/4](https://pbs.twimg.com/media/HFTftH8aYAANyrF.jpg)
- [ROKETSAN firing image, DonanımHaber](https://www.donanimhaber.com/images/images/haber/183594/src/siper-urun-1-hava-savunma-sistemi-tsk-envanterine-girdi183594_0.jpg) (upright position)

## License

Code is MIT (`LICENSE`), models and images are CC BY 4.0 (`LICENSE-MODELS`).

---

<a id="turkce"></a>

# SİPER Ürün-1 fırlatma aracı, 1:72 3D baskı maketi

> **Baskı öncesi** · [Güncel parça ayarları ve 3MF dosyaları](BASKI.md). Aşağıdaki yön, destek veya kenarlık önerileri farklıysa güncel tabloyu kullanın.

> **Uyarı:** Resmi olmayan bir hobi maketidir. ASELSAN, ROKETSAN, TÜBİTAK SAGE, SSB, MSB, Türk Silahlı Kuvvetleri, Mercedes-Benz veya başka bir kurumla bağlantısı yoktur.
> Ölçüler ve ayrıntılar kamuya açık sayfa ve fotoğraflardan çıkarılmıştır; teknik referans olarak kullanılmamalıdır.

SİPER Ürün-1 hava savunma sisteminin fırlatma aracının basılabilir maketi: Mercedes-Benz Zetros 6x6 çekici, iki dingilli yarı römork ve altı kapalı fırlatma kutusu.
Yalnız dış görünüş, durağan sergi maketidir. Mühimmat ve iç yapı modellenmedi.

Henüz basılıp denenmedi.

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
