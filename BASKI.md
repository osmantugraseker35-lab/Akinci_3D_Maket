# FDM baskı ayarları

Her satırdan bir dosya biçimi seçin. PrusaSlicer için 3MF dosyasını açın ve nesne ayarlarını tablodan kontrol edin. STL kullanıyorsanız ayarları elle girin. Adetler ve montaj sırası için [README](README.md) dosyasına bakın.

Deneme profili PrusaSlicer 2.9.8, 0,4 mm uç, ilk katman dahil 0,12 mm katman, %100 ölçek, 3 duvar, 5 alt ve üst katman, %15 dolgu. Her dosya 180 × 180 × 180 mm hacimde ayrı dilimlendi. Destek açık olanlarda eşik 35°, üst temas mesafesi 0,2 mm. Kenarlık değerleri mm cinsindendir.

| STL | 3MF | Kenarlık | Destek | Duvar | Düzenleme |
|---|---|---:|---|---|---|
| [10_stand](renksiz_STL/10_stand.stl) | [3MF](PrusaSlicer/10_stand.3mf) | 0 | Kapalı | Arachne | — |
| [1_govde_sol](renksiz_STL/1_govde_sol.stl) | [3MF](PrusaSlicer/1_govde_sol.3mf) | 0 | Açık | Arachne | İnce detay |
| [2_govde_sag](renksiz_STL/2_govde_sag.stl) | [3MF](PrusaSlicer/2_govde_sag.3mf) | 0 | Açık | Arachne | İnce detay |
| [3_kanat_sol](renksiz_STL/3_kanat_sol.stl) | [3MF](PrusaSlicer/3_kanat_sol.3mf) | 5 | Açık | Arachne | İnce detay |
| [4_kanat_sag](renksiz_STL/4_kanat_sag.stl) | [3MF](PrusaSlicer/4_kanat_sag.3mf) | 5 | Açık | Klasik + ince duvar | İnce detay |
| [5_motor_aski_sol](renksiz_STL/5_motor_aski_sol.stl) | [3MF](PrusaSlicer/5_motor_aski_sol.3mf) | 0 | Kapalı | Arachne | İnce detay |
| [6_motor_aski_sag](renksiz_STL/6_motor_aski_sag.stl) | [3MF](PrusaSlicer/6_motor_aski_sag.3mf) | 0 | Kapalı | Arachne | İnce detay |
| [7_kanat_uclari](renksiz_STL/7_kanat_uclari.stl) | [3MF](PrusaSlicer/7_kanat_uclari.3mf) | 5 | Kapalı | Klasik + ince duvar | — |
| [8_kucuk_parcalar](renksiz_STL/8_kucuk_parcalar.stl) | [3MF](PrusaSlicer/8_kucuk_parcalar.3mf) | 5 | Açık | Arachne | — |
| [9_inis_takimi](renksiz_STL/9_inis_takimi.stl) | [3MF](PrusaSlicer/9_inis_takimi.3mf) | 5 | Kapalı | Arachne | İnce detay |

Kendi yazıcı ve filament profilinizi seçin. Tablaya ortalayıp önizlemede ilk katmanı, destekleri ve geçmeleri kontrol edin. Fiziksel baskı ve montaj denenmedi. Önce küçük bir geçme çifti basın.

Bu ayarlar depodaki hazır baskı dosyaları için geçerlidir. Kaynak betikleri yeniden çalıştırmak STL düzeltmelerini geri alabilir.
