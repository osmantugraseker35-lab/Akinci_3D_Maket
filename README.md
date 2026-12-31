[English](#english) · [Türkçe](#turkce)

![genel](render_34_on.png)
![stand](render_stand.png)
![yan](render_yan.png)
![kuyruk](render_yakin_2.png)

![parçalar](render_parcalar.png)
![geçmeler](render_montaj.png)

<a id="english"></a>

# Bayraktar AKINCI 3D-printable model

> **Before printing** · [Current per-part settings and 3MF files](BASKI.md). If the orientation, support or brim advice below differs, use the current table.

A 1:100 static display model of the Bayraktar AKINCI unmanned aircraft. Not an official product, not connected with Baykar, drawn as a hobby. It shows the exterior only. It has not been printed or tried yet.

The paint scheme follows an air-to-air photo of the Gendarmerie aircraft with tail number J-61.

## Source for it being in service

The first AKINCIs entered the inventory at the ceremony in Çorlu on 29 August 2021.

- https://armyrecognition.com/news/aerospace-news/2021/bayraktar-akinci-ucav-officially-enters-turkish-inventory

## Variant and propeller

The propeller has 5 blades. They can be counted in photos, and Wikipedia says the same.

The model was drawn with the B/C type engine cowling: one exhaust pipe on each side of the cowling, just behind the propeller (photos of J-61 and of PT-10 at Le Bourget 2025). These pipes are not visible on the A type aircraft numbered S1 at Teknofest 2021. The pipes match the PT6-engined B and C; I found no external difference that would tell B from C. This is an inference; I saw no source stating which variant J-61 is.

## Details

In the print (STL):

- Fuselage silhouette, antenna dome on top, long hatch under the nose, nose and belly antennas
- Electro-optical ball in the middle of the belly, drop-shaped antenna under the tail
- Single vertical tail (a boom reaching forward at the top, one small pod at the top of the leading edge and three on each side, two wires at the trailing edge), downward-angled horizontal tail
- Fairing where the wing root meets the fuselage
- Flap, aileron, elevator and rudder lines (also under the wing), fuselage panel lines
- Service hatches on the rear fuselage sides, fine hatch marks under the wing and horizontal tail
- Triangular air intake and panel rings on the cowling sides
- Arched round opening on each side of the fuselage just behind the wing (0.9 mm recess)
- Upswept pointed tips of the outer wing, engine cowlings, side exhausts, chin air intake
- 4 empty pylons under each wing (8 in total)
- Nose and main landing gear
- J-61 recessed 0.3 mm on both sides of the vertical tail (letter height 2.2 mm, strokes at least 0.4 mm)

In the colour files only (OBJ/GLB):

- Red flag, J-61, roundels, propeller warning line
- Black strips on the leading edges of wing, horizontal and vertical tail, dark inside of the fuselage opening
- Black blades with white tip bands, bronze exhausts

Company and product logos were not modelled.

## Size

Span 199.2 mm, length 122 mm, 41 mm from wheels to tail tip. Real dimensions are 20 m, 12.2 m and 4.1 m (https://baykartech.com/en/uav/bayraktar-akinci/). The stand base is 96 x 60 mm; the model sits on its three wheels in 0.6 mm sockets in the base. Total height with the stand is about 49 mm.

## Parts

| File (renksiz_STL) | Part | Face on the bed |
|---|---|---|
| 1_govde_sol | left fuselage half (with half tails) | cut face |
| 2_govde_sag | right fuselage half (with half tails) | cut face |
| 3_kanat_sol | left wing | underside |
| 4_kanat_sag | right wing | underside |
| 5_motor_aski_sol | left lower cowling and pylons, one piece | top face |
| 6_motor_aski_sag | right lower cowling and pylons, one piece | top face |
| 7_kanat_uclari | left and right upswept wing tips | cut face that joins the wing (they stand upright) |
| 8_kucuk_parcalar | two propellers, two fuselage keys, two propeller shafts | flat face |
| 9_inis_takimi | main gear (as a bridge) and nose gear | under the wheels / side face |
| 10_stand | base with wheel sockets | underside |

10 files, 17 bodies. Parts are already in print orientation inside the STL files; do not rotate them. The longest part is 122 mm; it fits the A1 mini and Ender-3 V3 SE beds.

## Printing

- FDM, 0.4 mm nozzle, 0.12 mm layers, 15% infill, supports on only for `1_govde_sol`, `2_govde_sag`, `3_kanat_sol`, `4_kanat_sag`, `8_kucuk_parcalar`, off for all other parts ([BASKI.md](BASKI.md)).
- Keep thin wall detection (or Arachne) on. Lines are 0.4 mm.
- Use a brim for 7_kanat_uclari, 8_kucuk_parcalar and 9_inis_takimi. The wing tips are thin parts 34 mm tall; print them slowly. The main gear prints upright on the flat soles of the two wheels.
- On the fuselage halves the tail surfaces print upright and thin; print the outer wall slowly and give the part time to cool.
- The ceiling of the 0.65 mm deep slot under the wing prints as a bridge.

## Balance

Because of the long tail and the rear-set wing, the centre of gravity falls behind the main wheels. So glue the landing gear pins into the fuselage and all three wheels into their sockets in the base. Once glued, the model stands without any ballast; by calculation the legs carry the load.

The ballast chamber is optional. The noses of the fuselage halves contain a closed cavity (about 0.97 cm3 in total across both halves). With small steel balls it takes about 4.5 g; nuts or screws fit less. Stopping it from tipping without gluing the wheels needs at least 6 g, and 6 g of steel does not fit in this chamber. So glue the wheels in any case; any weight you put in the chamber only reduces the load on the legs.

Assuming solid PLA (a model of about 20 g), the centre of gravity stays 1.3 mm ahead of the main wheels with 4.5 g and 2.5 mm with 6 g. Printed at 15% infill, the margin with 4.5 g is about 1.7 mm. The margin is narrow in every case. These are calculations; nothing was printed or tried.

## Joints

Pins and slots have 0.13 mm clearance on each side, with chamfered mouths. If tight, sand the pin lightly.

- Fuselage keys: D section at the front, square with a chamfered corner at the back.
- Wing tongues: one wide tongue (9 mm) on the left, two narrow tongues (3.2 mm) on the right. The wings cannot be swapped.
- Wing tips: a 3 mm tongue extends from under the 45-degree cut on the wing; the tip seats onto it from above and is glued. Clearance is 0.13 mm. The two tips are mirror images; do not mix them up.
- Lower cowling: the slot under the wing matches the outline of the part, so left and right do not fit each other. Glued.
- Gear: rectangle with a chamfered corner.
- Stand: wheel sockets with 0.13 mm clearance on each side.

## Assembly

1. Fit the two keys into the left fuselage half.
2. If you like, put ballast in the nose chamber and glue it (see Balance), then close the right half and glue it.
3. Push the wing tongues into the slots on the fuselage sides.
4. Seat the wing tips on the tongues and glue them. The tongue groove goes underneath and the tip curves up. An L on the underside means left wing, R means right. In 7_kanat_uclari.stl the body with the smaller Y value (the front one in the slicer) is the right tip.
5. Glue the lower cowlings into the slots under the wings.
6. Fit the propeller shafts into the cowlings and the propellers onto the shafts with a drop of glue each.
7. Push the landing gear into its slots from below and glue the pins. Fit it after the lower cowlings, otherwise the cowling catches on the wheel.
8. Seat all three wheels in the sockets in the base and glue them.

## Uncertainties

- The aircraft variant (above). That J-61 is a Gendarmerie aircraft is inferred from the tail letter.
- The electro-optical ball is not under the nose but in the middle of the belly, behind the wing. In the photos I looked at there is no ball under the nose, only a long hatch and small tubes.
- I found no proper top-down photo for the wing planform and fuselage width. The planform was scaled from angled air-to-air photos and a third-party drawing image.
- Pylon positions and shapes along the span are approximate.
- The propeller diameter (21 mm, about 2.1 m in reality) was measured from a side photo.
- The real landing gear retracts; the model stands with gear down, on its wheels.
- Only the roundels on top of the left wing and on the fuselage sides were made. The ones under the wing are missing because they could not be made out.
- No small flap track fairings under the wing, thin static dischargers or written warnings.
- The real wing twist was not modelled at this scale; the curved look comes from the planform, 2 degrees of dihedral and upswept tips. The tip rise was taken as about 0.65 m, judged by eye from angled photos. Hatch and hatch mark positions are also approximate.

## Regenerating

    python akinci.py .
    blender --background --factory-startup --python akinci_blender.py -- .

Python needs `manifold3d` and `numpy`. The lettering uses Arial Bold from Windows.

## Photo sources

- https://commons.wikimedia.org: "Bayraktar Akıncı in Azerbaijani Air Force 1-5", "Bayraktar Akıncı TurkishArmy Teknofest2021 (1-3)", "Arrière d'un drone akinci au Bourget 2025" and the same series, "Baykar Akinci.jpg"
- Flight and runway photos on https://baykartech.com/en/uav/bayraktar-akinci/ (J-61, PT-7)
- https://en.wikipedia.org/wiki/Bayraktar_Ak%C4%B1nc%C4%B1

## License

Code is MIT (LICENSE), models and images are CC BY 4.0 (LICENSE-MODELS).

---

<a id="turkce"></a>

# Bayraktar AKINCI 3D baskı maketi

> **Baskı öncesi** · [Güncel parça ayarları ve 3MF dosyaları](BASKI.md). Aşağıdaki yön, destek veya kenarlık önerileri farklıysa güncel tabloyu kullanın.

Bayraktar AKINCI insansız hava aracının 1:100 ölçekli durağan sergi maketi. Resmî ürün değildir, Baykar ile bir ilgisi yoktur, hobi amaçlı çizilmiştir. Yalnız dış görünüşü gösterir. Henüz basılıp denenmedi.

Boyama Jandarma'nın J-61 kuyruk numaralı uçağının havada çekilmiş fotoğrafına göredir.

## Hizmette olduğunun kaynağı

İlk AKINCI'lar 29 Ağustos 2021'de Çorlu'daki törenle envantere girdi.

- https://armyrecognition.com/news/aerospace-news/2021/bayraktar-akinci-ucav-officially-enters-turkish-inventory

## Sürüm ve pervane

Pervane 5 palalı. Fotoğraflarda sayılıyor, Wikipedia da aynısını yazıyor.

Maket B/C tipi motor kaportasıyla çizildi: kaportanın iki yanında, pervanenin hemen arkasında birer egzoz borusu var (J-61 ve Le Bourget 2025'teki PT-10 fotoğrafları). Teknofest 2021'deki S1 numaralı A tipi uçakta bu borular görünmüyor. Borular PT6 motorlu B ve C'ye uyuyor, B ile C'yi ise dışarıdan ayıracak bir fark bulamadım. Bu bir çıkarımdır; J-61'in sürümünü yazan bir kaynak görmedim.

## Ayrıntılar

Baskıda çıkanlar (STL):

- Gövde silueti, üstteki anten kubbesi, burun altındaki uzun kapak, burun ve karın antenleri
- Karnın ortasındaki elektro-optik küre, kuyruk altındaki damla biçimli anten
- Tek dikey kuyruk (üstte ileri uzanan boru, hücum kenarı tepesinde bir ve iki yanda üçer küçük kapsül, firar kenarında iki tel), aşağı eğik yatay kuyruk
- Kanat kökünde gövdeye geçiş dolgusu
- Flap, kanatçık, irtifa ve istikamet dümeni çizgileri (kanatta altta da), gövde panel çizgileri
- Arka gövde yanlarındaki servis kapakları, kanat ve yatay kuyruk altındaki ince kapak izleri
- Kaporta yanlarındaki üçgen hava girişi ve panel halkaları
- Kanadın hemen arkasında gövdenin iki yanındaki kemerli yuvarlak ağız (0,9 mm oyuk)
- Dış kanadın yukarı kıvrılıp sivrilen uçları, motor kaportaları, yan egzozlar, çene hava ağzı
- Kanat altında her yanda 4 boş askı (toplam 8)
- Burun ve ana iniş takımı
- Dikey kuyruğun iki yanında 0,3 mm oyuk J-61 (harf yüksekliği 2,2 mm, çizgiler en az 0,4 mm)

Yalnız renkli dosyalarda (OBJ/GLB):

- Al bayrak, J-61, kokartlar, pervane uyarı çizgisi
- Kanat, yatay ve dikey kuyruk hücum kenarlarındaki siyah şeritler, gövde ağzının koyu içi
- Siyah palalar ve beyaz uç bantları, bronz egzozlar

Firma ve ürün logoları yapılmadı.

## Ölçü

Açıklık 199,2 mm, boy 122 mm, tekerlekten kuyruk ucuna 41 mm. Gerçek ölçüler 20 m, 12,2 m ve 4,1 m (https://baykartech.com/en/uav/bayraktar-akinci/). Stand tabanı 96 x 60 mm; maket üç tekerleğiyle tabandaki 0,6 mm yuvalara oturur. Standla toplam yükseklik yaklaşık 49 mm.

## Parçalar

| Dosya (renksiz_STL) | Parça | Tablaya gelen yüz |
|---|---|---|
| 1_govde_sol | sol gövde yarısı (yarım kuyruklarla) | kesim yüzü |
| 2_govde_sag | sağ gövde yarısı (yarım kuyruklarla) | kesim yüzü |
| 3_kanat_sol | sol kanat | alt yüz |
| 4_kanat_sag | sağ kanat | alt yüz |
| 5_motor_aski_sol | sol kaporta altı ve askılar, tek parça | üst yüz |
| 6_motor_aski_sag | sağ kaporta altı ve askılar, tek parça | üst yüz |
| 7_kanat_uclari | sol ve sağ kıvrık kanat ucu | kanatla birleşen kesim yüzü (dik dururlar) |
| 8_kucuk_parcalar | iki pervane, iki gövde kaması, iki pervane mili | düz yüz |
| 9_inis_takimi | ana takım (köprü halinde) ve burun takımı | tekerlek altı / yan yüz |
| 10_stand | tekerlek yuvalı taban | alt yüz |

10 dosya, 17 cisim. Parçalar STL içinde baskı yönünde durur, döndürmeyin. En uzun parça 122 mm; A1 mini ve Ender-3 V3 SE tablasına sığar.

## Baskı

- FDM, 0,4 mm nozül, 0,12 mm katman, %15 dolgu, destek yalnız `1_govde_sol`, `2_govde_sag`, `3_kanat_sol`, `4_kanat_sag`, `8_kucuk_parcalar` için açık, diğer parçalarda kapalı ([BASKI.md](BASKI.md)).
- İnce duvar algılama (ya da Arachne) açık olsun. Çizgiler 0,4 mm.
- 7_kanat_uclari, 8_kucuk_parcalar ve 9_inis_takimi için kenar eteği (brim) kullanın. Kanat uçları 34 mm yüksekliğinde ince parçalar, yavaş basın. Ana takım iki tekerleğin düz tabanında dik basılır.
- Gövde yarılarında kuyruk yüzeyleri dik ve ince basılır; dış duvarı yavaş basın, parça soğumaya vakit bulsun.
- Kanat altındaki 0,65 mm derinlikteki yuvanın tavanı köprü olarak basılır.

## Denge

Uzun kuyruk ve geride kalan kanat yüzünden ağırlık merkezi ana tekerleklerin arkasında kalır. Bu yüzden iniş takımı pimlerini gövdeye, üç tekerleği de tabandaki yuvalarına yapıştırın. Yapıştırılınca maket ağırlık koymadan durur; hesaba göre yükü bacaklar taşır.

Ağırlık haznesi isteğe bağlıdır. Gövde yarılarının burnunda kapalı bir boşluk vardır (iki yarıda toplam yaklaşık 0,97 cm3). Küçük çelik bilyeyle yaklaşık 4,5 g alır; somun ya da vida daha az sığar. Tekerlekleri yapıştırmadan durdurmak için en az 6 g gerekir ve 6 g çelik bu hazneye sığmaz. Onun için tekerlekleri her durumda yapıştırın; hazneye koyduğunuz ağırlık yalnız bacaklardaki yükü azaltır.

Dolu PLA varsayımıyla (yaklaşık 20 g maket) ağırlık merkezi ana tekerleklerin 4,5 g ile 1,3 mm, 6 g ile 2,5 mm önünde kalır. %15 dolguyla basılırsa 4,5 g için pay yaklaşık 1,7 mm olur. Pay her durumda dardır. Bunlar hesaptır, basılıp denenmedi.

## Geçmeler

Pim ve yuvalarda boşluk her yanda 0,13 mm, ağızlar pahlı. Sıkı gelirse pimi hafifçe zımparalayın.

- Gövde kamaları: önde D kesitli, arkada köşesi pahlı kare.
- Kanat dilleri: solda tek geniş dil (9 mm), sağda iki dar dil (3,2 mm). Kanatlar yer değiştirmez.
- Kanat uçları: kanattaki 45 derecelik kesimin altından 3 mm'lik bir dil uzanır, uç üstten bu dile oturur ve yapıştırılır. Boşluk 0,13 mm. İki uç birbirinin aynasıdır, karıştırmayın.
- Kaporta altı: kanat altındaki yuva parçanın dış hattıyla aynıdır, sol ve sağ birbirine oturmaz. Yapıştırılır.
- Takımlar: köşesi pahlı dikdörtgen.
- Stand: tekerlek yuvaları her yanda 0,13 mm boşluklu.

## Montaj

1. Sol gövde yarısına iki kamayı takın.
2. İsterseniz burundaki hazneye ağırlık koyup yapıştırın (Denge bölümü), sonra sağ yarıyı kapatıp yapıştırın.
3. Kanat dillerini gövde yanlarındaki yuvalara itin.
4. Kanat uçlarını dillerin üstüne oturtup yapıştırın. Dil oluğu alta gelir, uç yukarı kıvrılır. Alt yüzdeki harf L ise sol, R ise sağ kanattır. 7_kanat_uclari.stl içinde Y değeri küçük olan (dilimleyicide öndeki) cisim sağ uçtur.
5. Kaporta altlarını kanatların altındaki yuvalara yapıştırın.
6. Pervane millerini kaportalara, pervaneleri millere birer damla yapıştırıcıyla takın.
7. İniş takımlarını alttan yuvalarına itip pimlerini yapıştırın. Kaporta altlarından sonra takılır, yoksa kaporta tekerleğe takılır.
8. Üç tekerleği tabandaki yuvalarına oturtup yapıştırın.

## Emin olunmayanlar

- Uçağın sürümü (yukarıda). J-61'in Jandarma uçağı olduğu kuyruk harfinden çıkarımdır.
- Elektro-optik küre burnun altında değil, karnın ortasında, kanadın arkasında. Baktığım fotoğraflarda burun altında küre yok, yalnız uzun bir kapak ve küçük borular var.
- Kanat planı ve gövde genişliği için düzgün bir üstten fotoğraf bulamadım. Plan, havadan çekilmiş eğik fotoğraflardan ve üçüncü taraf bir çizim görüntüsünden oranlandı.
- Askıların açıklık boyunca yerleri ve biçimi yaklaşıktır.
- Pervane çapı (21 mm, gerçekte yaklaşık 2,1 m) yan fotoğraftan ölçüldü.
- İniş takımı gerçekte katlanır; maket takımları açık, tekerlekleri üstünde durur.
- Kokartın yalnız sol kanat üstünde ve gövde yanlarında olanları yapıldı. Kanat altındakiler okunmadığı için yok.
- Kanat altındaki küçük flap taşıyıcı kaportaları, ince statik boşaltıcılar ve yazılı uyarılar yok.
- Kanadın gerçekteki burulması bu ölçekte modellenmedi; bükümlü görünüş plan biçimi, 2 derece dihedral ve kıvrık uçlarla verildi. Uç yükselişi yaklaşık 0,65 m alındı; eğik fotoğraflardan göz kararı oranlandı. Kapak ve kapak izlerinin yerleri de yaklaşıktır.

## Yeniden üretme

    python akinci.py .
    blender --background --factory-startup --python akinci_blender.py -- .

Python için `manifold3d` ve `numpy` gerekir. Yazılar Windows'taki Arial Bold'dan alınır.

## Fotoğraf kaynakları

- https://commons.wikimedia.org: "Bayraktar Akıncı in Azerbaijani Air Force 1-5", "Bayraktar Akıncı TurkishArmy Teknofest2021 (1-3)", "Arrière d'un drone akinci au Bourget 2025" ve aynı seri, "Baykar Akinci.jpg"
- https://baykartech.com/en/uav/bayraktar-akinci/ sayfasındaki uçuş ve pist fotoğrafları (J-61, PT-7)
- https://en.wikipedia.org/wiki/Bayraktar_Ak%C4%B1nc%C4%B1

## Lisans

Kod MIT (LICENSE), modeller ve görseller CC BY 4.0 (LICENSE-MODELS).
