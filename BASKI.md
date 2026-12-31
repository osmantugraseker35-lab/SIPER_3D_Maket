[English](#english) · [Türkçe](#turkce)

<a id="english"></a>

# FDM print settings

Pick one file format per row. For PrusaSlicer open the 3MF file and check the object settings against the table. If you use the STL, enter the settings by hand. For quantities and assembly order see the [README](README.md).

Test profile: PrusaSlicer 2.9.8, 0.4 mm nozzle, 0.12 mm layers including the first layer, 100% scale, 3 walls, 5 bottom and top layers, 15% infill. Each file was sliced separately in a 180 × 180 × 180 mm volume. Where support is on, the threshold is 35° and the top contact distance 0.2 mm. Brim values are in mm.

| STL | 3MF | Brim | Support | Walls | Adjustment |
|---|---|---:|---|---|---|
| [10_stand_on](renksiz_STL/10_stand_on.stl) | [3MF](PrusaSlicer/10_stand_on.3mf) | 0 | Off | Arachne | — |
| [1_romork_arka](renksiz_STL/1_romork_arka.stl) | [3MF](PrusaSlicer/1_romork_arka.3mf) | 0 | Off | Arachne | Fine detail |
| [2_romork_on](renksiz_STL/2_romork_on.stl) | [3MF](PrusaSlicer/2_romork_on.3mf) | 0 | Off | Arachne | — |
| [3_romork_ust](renksiz_STL/3_romork_ust.stl) | [3MF](PrusaSlicer/3_romork_ust.3mf) | 0 | Off | Arachne | — |
| [4_cekici_alt](renksiz_STL/4_cekici_alt.stl) | [3MF](PrusaSlicer/4_cekici_alt.3mf) | 0 | Off | Arachne | Fine detail |
| [5_cekici_ust](renksiz_STL/5_cekici_ust.stl) | [3MF](PrusaSlicer/5_cekici_ust.3mf) | 0 | Off | Arachne | Fine detail |
| [6_kutular](renksiz_STL/6_kutular.stl) | [3MF](PrusaSlicer/6_kutular.3mf) | 0 | Off | Arachne | — |
| [7_destek_2adet](renksiz_STL/7_destek_2adet.stl) | [3MF](PrusaSlicer/7_destek_2adet.3mf) | 0 | Off | Arachne | — |
| [8_pim_4adet](renksiz_STL/8_pim_4adet.stl) | [3MF](PrusaSlicer/8_pim_4adet.3mf) | 5 | Off | Arachne | — |
| [9_stand_arka](renksiz_STL/9_stand_arka.stl) | [3MF](PrusaSlicer/9_stand_arka.3mf) | 0 | Off | Arachne | — |

Choose your own printer and filament profile. Centre on the bed and check the first layer, supports and joints in the preview. Physical printing and assembly have not been tried. Print one small joint pair first.

These settings apply to the ready-made print files in the repository. Running the source scripts again may undo the STL fixes.

---

<a id="turkce"></a>

# FDM baskı ayarları

Her satırdan bir dosya biçimi seçin. PrusaSlicer için 3MF dosyasını açın ve nesne ayarlarını tablodan kontrol edin. STL kullanıyorsanız ayarları elle girin. Adetler ve montaj sırası için [README](README.md) dosyasına bakın.

Deneme profili PrusaSlicer 2.9.8, 0,4 mm uç, ilk katman dahil 0,12 mm katman, %100 ölçek, 3 duvar, 5 alt ve üst katman, %15 dolgu. Her dosya 180 × 180 × 180 mm hacimde ayrı dilimlendi. Destek açık olanlarda eşik 35°, üst temas mesafesi 0,2 mm. Kenarlık değerleri mm cinsindendir.

| STL | 3MF | Kenarlık | Destek | Duvar | Düzenleme |
|---|---|---:|---|---|---|
| [10_stand_on](renksiz_STL/10_stand_on.stl) | [3MF](PrusaSlicer/10_stand_on.3mf) | 0 | Kapalı | Arachne | — |
| [1_romork_arka](renksiz_STL/1_romork_arka.stl) | [3MF](PrusaSlicer/1_romork_arka.3mf) | 0 | Kapalı | Arachne | İnce detay |
| [2_romork_on](renksiz_STL/2_romork_on.stl) | [3MF](PrusaSlicer/2_romork_on.3mf) | 0 | Kapalı | Arachne | — |
| [3_romork_ust](renksiz_STL/3_romork_ust.stl) | [3MF](PrusaSlicer/3_romork_ust.3mf) | 0 | Kapalı | Arachne | — |
| [4_cekici_alt](renksiz_STL/4_cekici_alt.stl) | [3MF](PrusaSlicer/4_cekici_alt.3mf) | 0 | Kapalı | Arachne | İnce detay |
| [5_cekici_ust](renksiz_STL/5_cekici_ust.stl) | [3MF](PrusaSlicer/5_cekici_ust.3mf) | 0 | Kapalı | Arachne | İnce detay |
| [6_kutular](renksiz_STL/6_kutular.stl) | [3MF](PrusaSlicer/6_kutular.3mf) | 0 | Kapalı | Arachne | — |
| [7_destek_2adet](renksiz_STL/7_destek_2adet.stl) | [3MF](PrusaSlicer/7_destek_2adet.3mf) | 0 | Kapalı | Arachne | — |
| [8_pim_4adet](renksiz_STL/8_pim_4adet.stl) | [3MF](PrusaSlicer/8_pim_4adet.3mf) | 5 | Kapalı | Arachne | — |
| [9_stand_arka](renksiz_STL/9_stand_arka.stl) | [3MF](PrusaSlicer/9_stand_arka.3mf) | 0 | Kapalı | Arachne | — |

Kendi yazıcı ve filament profilinizi seçin. Tablaya ortalayıp önizlemede ilk katmanı, destekleri ve geçmeleri kontrol edin. Fiziksel baskı ve montaj denenmedi. Önce küçük bir geçme çifti basın.

Bu ayarlar depodaki hazır baskı dosyaları için geçerlidir. Kaynak betikleri yeniden çalıştırmak STL düzeltmelerini geri alabilir.
