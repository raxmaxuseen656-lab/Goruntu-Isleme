Ders 1 – Python Turtle ile Yedi Renkli Daire Çizimi
1. Giriş

Bu projede, Python'un Turtle Graphics kütüphanesi kullanılarak renkli bir dairesel tasarım oluşturulmaktadır. Program, gökkuşağının yedi farklı rengini temsil eden bölümlere ayrılmış bir daire çizmektedir.

2. Amaçlar
Python ile temel grafik programlamayı öğrenmek.
Döngülerin ve listelerin kullanımını anlamak.
Geometrik şekiller çizmek için matematiksel hesaplamalar yapmak.
Açılar ve koordinatlarla çalışmayı öğrenmek.
3. Kullanılan Kütüphaneler
turtle: Grafik çizimleri oluşturmak için.
math: Matematiksel ve trigonometrik hesaplamalar için.
4. Uygulama

Programda yedi farklı renkten oluşan bir liste kullanılmaktadır. Daire yedi eşit bölüme ayrılmaktadır. Bir döngü yardımıyla her bölümün açısı hesaplanmakta ve ilgili renk kullanılarak çizim gerçekleştirilmektedir.

5. Beklenen Çıktı

Beyaz bir arka plan üzerinde yedi farklı renkten oluşan dairesel bir tasarım.

6. Sonuç

Bu uygulama, Python programlamasında döngülerin, matematiksel fonksiyonların ve grafik çizim tekniklerinin kullanımını göstermektedir.

Ders 3 – İlgi Bölgesi (ROI) ve Görüntü Dönüşümleri
1. Giriş

Bu derste, bir görüntü üzerinde belirli bir alanın seçilmesi ve seçilen alana farklı görüntü dönüşümlerinin uygulanması ele alınmaktadır. Seçilen bu alan, İlgi Bölgesi (Region of Interest, ROI) olarak adlandırılmaktadır.

2. Amaçlar
İlgi Bölgesi (ROI) kavramını anlamak.
Görüntü kırpma ve yeniden boyutlandırma işlemlerini öğrenmek.
Görüntü döndürme işlemini uygulamak.
Dijital yakınlaştırma işlemini gerçekleştirmek.
Görüntü koordinat sistemini anlamak.
3. Kullanılan Kütüphaneler
OpenCV
NumPy
4. Uygulama

Program, bir görüntüyü yükleyerek belirlenen koordinatlar aracılığıyla dikdörtgen şeklinde bir ilgi bölgesi seçmektedir.

Seçilen bölge üzerinde kırpma, döndürme ve dijital yakınlaştırma gibi işlemler gerçekleştirilmektedir.

5. Beklenen Çıktı

Orijinal görüntünün, seçilen ilgi bölgesinin, döndürülmüş görüntünün ve yakınlaştırılmış görüntünün karşılaştırmalı olarak gösterilmesi.

6. Sonuç

İlgi bölgesi seçimi ve görüntü dönüşümleri, belirli görüntü alanlarının analiz edilmesini ve işlenmesini sağladığı için bilgisayarlı görü uygulamalarında önemli bir yere sahiptir.

Ders 4 – Görüntü Aritmetiği ve Filigran Ekleme
1. Giriş

Bu derste, dijital görüntüler üzerinde gerçekleştirilen aritmetik işlemler ve görüntülere filigran (watermark) ekleme yöntemleri incelenmektedir.

2. Amaçlar
Görüntü toplama ve çıkarma işlemlerini anlamak.
Piksel yoğunluğu üzerinde gerçekleştirilen işlemleri öğrenmek.
NumPy ve OpenCV aritmetik işlemleri arasındaki farkları incelemek.
Görüntülere filigran oluşturmayı ve uygulamayı öğrenmek.
3. Kullanılan Kütüphaneler
OpenCV
NumPy
OS
4. Uygulama

Programda NumPy ve OpenCV kullanılarak gerçekleştirilen aritmetik işlemler karşılaştırılmaktadır.

Ayrıca bir filigran katmanı oluşturularak orijinal görüntüyle birleştirilmektedir.

Görüntü toplama ve harmanlama işlemleri için cv2.add() ve cv2.addWeighted() fonksiyonları kullanılmaktadır.

5. Beklenen Çıktı

Aritmetik işlemler sonucunda değişime uğramış görüntüler ve üzerine filigran eklenmiş son görüntü.

6. Sonuç

Görüntü aritmetiği, dijital görüntü işlemenin temel konularından biridir. Filigran uygulamaları ise görüntülerin tanımlanması ve korunması açısından önemlidir.

Ders 5 – Canny Kenar Algılama ve Video İşleme
1. Giriş

Bu derste, Canny algoritması kullanılarak video görüntülerinde kenar algılama işlemi gerçekleştirilmektedir. Bu yöntem, görüntülerdeki önemli sınırların ve yapısal özelliklerin belirlenmesini sağlamaktadır.

2. Amaçlar
Kenar algılama kavramını anlamak.
Gri tonlamaya dönüştürme işlemini öğrenmek.
Gaussian bulanıklaştırma yöntemini uygulamak.
Canny kenar algılama algoritmasını kullanmak.
Video karelerini işlemek ve kaydetmek.
3. Kullanılan Kütüphaneler
OpenCV
NumPy
OS
4. Uygulama

Program, video karelerini gri tonlamalı görüntülere dönüştürmektedir.

Ardından Gaussian bulanıklaştırma uygulanarak görüntüdeki gürültü azaltılmaktadır.

Canny algoritması kullanılarak kenarlar belirlenmekte ve tespit edilen kenarlar orijinal video kareleri üzerinde gösterilmektedir.

İşlenen kareler yeni bir video dosyası olarak kaydedilmektedir.

5. Beklenen Çıktı

Algılanan kenarların yeşil renkle vurgulandığı işlenmiş bir video.

6. Sonuç

Canny kenar algılama yöntemi; nesne tanıma, görüntü analizi ve sınır belirleme gibi bilgisayarlı görü uygulamalarında yaygın olarak kullanılmaktadır.

Ders 6 – Histogram Analizi
1. Giriş

Bu derste, görüntülerin parlaklık, kontrast ve piksel yoğunluğu dağılımlarını incelemek amacıyla histogram analizi gerçekleştirilmektedir.

2. Amaçlar
Görüntü histogramlarını anlamak.
Piksel yoğunluk değerlerini analiz etmek.
Ortalama parlaklık değerini hesaplamak.
Görüntü kontrastını incelemek.
Farklı görüntü koşullarını karşılaştırmak.
3. Kullanılan Kütüphaneler
OpenCV
NumPy
4. Uygulama

Program, farklı parlaklık ve kontrast seviyelerine sahip gri tonlamalı görüntüler oluşturmaktadır.

Bu görüntülerin histogramları hesaplanmakta ve istatistiksel ölçümler kullanılarak görüntü kalitesi değerlendirilmektedir.

5. Beklenen Çıktı

Karanlık, düşük kontrastlı, normal ve parlak görüntülerin histogram grafikleriyle birlikte karşılaştırılması.

6. Sonuç

Histogram analizi, görüntü kalitesinin değerlendirilmesine ve uygun görüntü iyileştirme yöntemlerinin seçilmesine yardımcı olmaktadır.

Ders 7 – Görüntü Kontrastını İyileştirme Teknikleri
1. Giriş

Bu derste, histogram tabanlı yöntemler kullanılarak görüntülerin parlaklık ve kontrast özelliklerinin iyileştirilmesi ele alınmaktadır.

2. Amaçlar
Kontrast iyileştirme kavramını anlamak.
Histogram germe yöntemini öğrenmek.
Histogram eşitleme işlemini uygulamak.
CLAHE yöntemini anlamak.
Gri tonlamalı ve renkli görüntü iyileştirme yöntemlerini karşılaştırmak.
3. Kullanılan Kütüphaneler
OpenCV
NumPy
4. Uygulama

Programda normalizasyon, histogram eşitleme ve Kontrast Sınırlamalı Adaptif Histogram Eşitleme (CLAHE) yöntemleri uygulanmaktadır.

Renkli görüntülerde ise LAB renk uzayı kullanılarak renk bilgisi mümkün olduğunca korunurken parlaklık ve kontrast iyileştirilmektedir.

5. Beklenen Çıktı

Orijinal görüntü ile farklı kontrast iyileştirme yöntemleri uygulanmış görüntülerin karşılaştırılması.

6. Sonuç

Kontrast iyileştirme teknikleri, görüntülerin görünürlüğünü artırmakta ve önemli ayrıntıların daha kolay belirlenmesini sağlamaktadır.

Ders 8 – Gerçek Zamanlı Histogram Analizi
1. Giriş

Bu derste, kamera veya video kaynağından alınan görüntüler üzerinde gerçek zamanlı histogram analizi gerçekleştirilmektedir.

Bu uygulama sayesinde video sırasında parlaklık ve kontrast değişimleri gözlemlenebilmektedir.

2. Amaçlar
Gerçek zamanlı görüntü işleme kavramını anlamak.
Görüntü histogramlarını hesaplamak.
Parlaklık ve kontrast analizi yapmak.
Video akışlarıyla çalışmak.
Histogram bilgilerini dinamik olarak görüntülemek.
3. Kullanılan Kütüphaneler
OpenCV
NumPy
4. Uygulama

Program, kamera veya video dosyasından görüntü karelerini almaktadır.

Her kare için histogram hesaplanmakta ve sonuçlar orijinal görüntüyle birlikte gösterilmektedir.

Kullanıcı, çalışma sırasında farklı görüntü iyileştirme modlarını seçebilmektedir.

5. Beklenen Çıktı

Kamera görüntüsünün ve ilgili histogram grafiğinin aynı anda gösterildiği canlı bir video penceresi.

6. Sonuç

Gerçek zamanlı histogram analizi, görüntü kalitesinin izlenmesinde ve aydınlatma koşullarının dijital görüntüler üzerindeki etkisinin anlaşılmasında önemli bir yöntemdir.

Ders 9 – Gaussian ve Tuz-Biber Gürültüsü
1. Giriş

Bu deneyde, farklı gürültü türlerinin dijital görüntüler üzerindeki etkileri incelenmektedir.

2. Amaçlar
Gaussian gürültüsünü anlamak.
Tuz-biber gürültüsünü öğrenmek.
Gürültünün görüntü kalitesine etkisini incelemek.
Temiz ve gürültülü görüntüleri karşılaştırmak.
3. Kullanılan Kütüphaneler
OpenCV
NumPy
4. Uygulama

Programda normal dağılımdan elde edilen rastgele değerler kullanılarak Gaussian gürültüsü oluşturulmaktadır.

Tuz-biber gürültüsü ise rastgele seçilen bazı piksellerin siyah veya beyaz değerlere dönüştürülmesiyle oluşturulmaktadır.

5. Beklenen Çıktı

Orijinal görüntünün, Gaussian gürültüsü eklenmiş görüntünün ve tuz-biber gürültüsü eklenmiş görüntünün karşılaştırılması.

6. Sonuç

Gürültü simülasyonu, görüntü bozulmalarının anlaşılmasını sağlamakta ve uygun gürültü giderme yöntemlerinin seçilmesine yardımcı olmaktadır.

Ders 10 – Gerçek Zamanlı Gürültü Giderme
1. Giriş

Bu derste, farklı görüntü filtreleme yöntemleri kullanılarak gerçek zamanlı gürültü azaltma işlemleri gerçekleştirilmektedir.

2. Amaçlar
Görüntü gürültüsünü anlamak.
Ortalama filtreleme yöntemini öğrenmek.
Gaussian filtreleme uygulamak.
Medyan filtreleme uygulamak.
Bilateral filtreleme yöntemini anlamak.
Görüntü keskinliğini karşılaştırmak.
3. Kullanılan Kütüphaneler
OpenCV
NumPy
Time
4. Uygulama

Program, canlı video görüntülerini alarak farklı filtreleme yöntemlerini uygulamaktadır.

Kullanıcı, klavye kontrolleri aracılığıyla ortalama, Gaussian, medyan ve bilateral filtreler arasında geçiş yapabilmektedir.

Orijinal ve filtrelenmiş görüntüler karşılaştırılmakta, ayrıca Laplasyen varyansı kullanılarak görüntü keskinliği ölçülmektedir.

5. Beklenen Çıktı

Orijinal görüntü, filtrelenmiş görüntü ve filtreleme sonucunda oluşan farkların üç ayrı panelde gösterilmesi.

6. Sonuç

Görüntü filtreleme yöntemleri, önemli görsel bilgileri mümkün olduğunca koruyarak gürültüyü azaltmak için kullanılmaktadır.

Ders 11 – Kenar Algılamadan Önce Görüntüler Neden Bulanıklaştırılır?
1. Giriş

Bu derste, kenar algılama algoritmaları uygulanmadan önce görüntü yumuşatma işleminin neden önemli olduğu açıklanmaktadır.

2. Amaçlar
Görüntü gürültüsünü anlamak.
Gaussian yumuşatma yöntemini öğrenmek.
Canny kenar algılama algoritmasını anlamak.
Bulanıklaştırma öncesi ve sonrası kenar algılama sonuçlarını karşılaştırmak.
Gürültüden kaynaklanan yanlış kenarları belirlemek.
3. Kullanılan Kütüphaneler
OpenCV
NumPy
4. Uygulama

Program, farklı geometrik şekiller ve gürültü içeren bir test görüntüsü oluşturmaktadır.

İlk olarak gürültülü görüntüye doğrudan Canny kenar algılama uygulanmaktadır.

Daha sonra Gaussian bulanıklaştırma uygulanmış görüntü üzerinde aynı işlem gerçekleştirilmektedir.

Her iki durumda tespit edilen kenar piksel sayıları hesaplanarak sonuçlar karşılaştırılmaktadır.

5. Beklenen Çıktı

Gaussian bulanıklaştırmanın Canny kenar algılama öncesinde istenmeyen kenarları nasıl azalttığını gösteren karşılaştırmalı görüntüler.

6. Sonuç

Bulanıklaştırma işlemi, görüntü gürültüsünü azaltarak gereksiz kenarların tespit edilmesini önlemeye yardımcı olmakta ve kenar algılama sonuçlarını iyileştirmektedir.

Ders 12 – Adaptif Eşikleme
1. Giriş

Bu derste, görüntülerdeki nesneleri arka plandan ayırmak amacıyla kullanılan eşikleme teknikleri incelenmektedir.

2. Amaçlar
İkili eşikleme yöntemini anlamak.
Adaptif eşikleme yöntemini öğrenmek.
Otsu eşikleme yöntemini anlamak.
Global ve yerel eşikleme yöntemlerini karşılaştırmak.
Farklı eşikleme parametrelerini analiz etmek.
3. Kullanılan Kütüphaneler
OpenCV
NumPy
4. Uygulama

Programda sabit eşikleme, Otsu eşikleme ve adaptif eşikleme yöntemleri karşılaştırılmaktadır.

Ayrıca Gaussian ve ortalama tabanlı adaptif eşikleme yöntemleri uygulanmaktadır.

Gerçek zamanlı işlem sırasında farklı parametreler değiştirilebilmektedir.

5. Beklenen Çıktı

Orijinal görüntü ile farklı eşikleme yöntemlerinden elde edilen sonuçların karşılaştırılması.

6. Sonuç

Adaptif eşikleme, eşik değerlerini görüntünün yerel bölgelerine göre hesapladığı için özellikle düzensiz aydınlatma koşullarına sahip görüntülerde yararlıdır.

Ders 13 – Morfolojik Görüntü İşleme
1. Giriş

Bu derste, ikili görüntülerin temizlenmesi ve nesne şekillerinin iyileştirilmesi amacıyla kullanılan morfolojik işlemler ele alınmaktadır.

2. Amaçlar
İkili görüntü maskelerini anlamak.
Morfolojik açma işlemini öğrenmek.
Morfolojik kapama işlemini öğrenmek.
Gürültü giderme yöntemlerini anlamak.
Delikleri ve bağlantılı bölgeleri tespit etmek.
3. Kullanılan Kütüphaneler
OpenCV
NumPy
4. Uygulama

Program, istenmeyen gürültüler ve delikler içeren ikili bir maske oluşturmaktadır.

Küçük istenmeyen nesneleri kaldırmak ve ana nesnenin yapısını iyileştirmek amacıyla morfolojik işlemler uygulanmaktadır.

Ayrıca kontur hiyerarşisi kullanılarak nesneler ve iç bölgelerindeki delikler belirlenmektedir.

5. Beklenen Çıktı

Gürültülü orijinal maske ile morfolojik işlemler sonucunda temizlenmiş maskenin karşılaştırılması.

6. Sonuç

Morfolojik işlemler, ikili görüntülerin temizlenmesinde ve nesne tespiti ile analizine hazırlanmasında önemli bir rol oynamaktadır.

Ders 14 – Renk Maskeleme ve Morfolojik İşlemler
1. Giriş

Bu derste, HSV renk uzayı ve morfolojik işlemler kullanılarak gerçek zamanlı video görüntülerinde belirli renklerin tespit edilmesi ele alınmaktadır.

2. Amaçlar
RGB ve HSV renk uzaylarını anlamak.
Renk eşikleme yöntemini öğrenmek.
Renk maskeleri oluşturmak.
Morfolojik açma ve kapama işlemlerini uygulamak.
Maskelerdeki istenmeyen gürültüleri gidermek.
3. Kullanılan Kütüphaneler
OpenCV
NumPy
4. Uygulama

Program, kameradan alınan görüntüleri HSV renk uzayına dönüştürmektedir.

Kaydırma çubukları aracılığıyla Hue (renk tonu), Saturation (doygunluk) ve Value (parlaklık) eşik değerleri ayarlanabilmektedir.

Oluşturulan renk maskesi, morfolojik işlemler kullanılarak temizlenmekte ve ardından orijinal görüntüye uygulanmaktadır.

5. Beklenen Çıktı

Kamera görüntüsünün, ham renk maskesinin, temizlenmiş maskenin ve tespit edilen renk bölgelerinin canlı olarak gösterilmesi.

6. Sonuç

Renk maskeleme yöntemi; nesne bölütleme, renk tanıma ve otomatik görsel denetim uygulamalarında kullanılmaktadır.

Ders 15 – Kontur Tespiti, Sınırlayıcı Kutular ve Ağırlık Merkezleri
1. Giriş

Bu derste, konturlar kullanılarak nesnelerin tespit edilmesi, konumlarının belirlenmesi ve boyutlarının hesaplanması ele alınmaktadır.

2. Amaçlar
Kontur tespitini anlamak.
Sınırlayıcı kutu hesaplamayı öğrenmek.
Nesnelerin ağırlık merkezlerini hesaplamak.
Ayrı nesneleri belirlemek.
Nesneleri alanlarına göre filtrelemek.
3. Kullanılan Kütüphaneler
OpenCV
NumPy
4. Uygulama

Program, görüntüleri gri tonlamaya dönüştürmekte ve Gaussian yumuşatma uygulamaktadır.

Ardından eşikleme yöntemi kullanılarak ikili bir maske oluşturulmaktadır.

Morfolojik işlemlerle istenmeyen gürültüler giderilmektedir.

Son olarak konturlar tespit edilerek nesnelerin sınırlayıcı kutuları ve merkez koordinatları hesaplanmaktadır.

5. Beklenen Çıktı

Tespit edilen nesnelerin dikdörtgen sınırlayıcı kutular ve merkez noktalarıyla gösterildiği bir görüntü.

6. Sonuç

Kontur tespiti, bilgisayarlı görü alanında nesnelerin tanımlanması, ölçülmesi ve konumlarının belirlenmesi için kullanılan önemli tekniklerden biridir.

Ders 16 – Nesne Takibi
1. Giriş

Bu derste, video kareleri boyunca nesnelerin hareketlerinin takip edilmesi ele alınmaktadır.

Sistem, tespit edilen nesnelere benzersiz kimlik numaraları atayarak hareketlerini izlemektedir.

2. Amaçlar
Nesne takibi kavramını anlamak.
Hareketli nesneleri tespit etmek.
Nesnelerin merkez koordinatlarını hesaplamak.
Benzersiz nesne kimlikleri oluşturmak.
Nesne hareketlerini video kareleri boyunca takip etmek.
3. Kullanılan Kütüphaneler
OpenCV
NumPy
4. Uygulama

Programda merkez noktası tabanlı bir takip yöntemi kullanılmaktadır.

Her nesnenin merkez koordinatları hesaplanmakta ve önceki karelerde tespit edilen nesnelerin konumlarıyla karşılaştırılmaktadır.

Eşleşen nesnelerin mevcut kimlik numaraları korunurken yeni nesnelere yeni kimlik numaraları atanmaktadır.

5. Beklenen Çıktı

Tespit edilen nesnelerin sınırlayıcı kutular, takip kimlikleri ve hareket bilgileriyle gösterildiği bir video.

6. Sonuç

Nesne takibi; trafik izleme, güvenlik sistemleri ve otomatik video analizi gibi alanlarda kullanılmaktadır.

Ders 17 – Görüntü İşleme için Grafiksel Kullanıcı Arayüzü
1. Giriş

Bu derste, görüntü işleme işlemlerinin etkileşimli bir uygulama üzerinden kontrol edilmesini sağlayan grafiksel kullanıcı arayüzü geliştirilmektedir.

2. Amaçlar
Grafiksel kullanıcı arayüzü geliştirmeyi öğrenmek.
Video ve kamera girişlerini kullanmak.
Görüntü işleme parametrelerini kontrol etmek.
Etkileşimli kontrol elemanları oluşturmak.
Gerçek zamanlı işlem sonuçlarını görüntülemek.
Ekran görüntülerini ve işlenmiş videoları kaydetmek.
3. Kullanılan Kütüphaneler
OpenCV
NumPy
Tkinter
CustomTkinter
Pillow
4. Uygulama

Program, kullanıcıların video yükleyebildiği veya canlı kamera görüntüsü başlatabildiği etkileşimli bir uygulama oluşturmaktadır.

Arayüzde parlaklık, kontrast, güven skoru eşiği, oynatma hızı ve ilgi bölgesi seçimi için kontrol elemanları bulunmaktadır.

Kullanıcılar ayrıca işlenmiş videoları kaydedebilmekte ve ekran görüntüleri alabilmektedir.

5. Beklenen Çıktı

Kontrol paneli, canlı görüntü alanı, işlem ayarları ve analiz raporlarını içeren grafiksel bir uygulama.

6. Sonuç

Grafiksel kullanıcı arayüzleri, görüntü işleme sistemlerinin kullanımını kolaylaştırmakta ve bilgisayarlı görü algoritmalarının pratik uygulamalara entegre edilmesini sağlamaktadır.

Ders 18 – KVKK Kapsamında Yüz Maskeleme ve Gizlilik Koruması
1. Giriş

Bu derste, görüntü ve videolardaki yüzlerin tespit edilerek maskelenmesi yoluyla kişisel gizliliğin korunması ele alınmaktadır.

2. Amaçlar
Yüz tespitini anlamak.
Kişisel gizlilik koruma tekniklerini öğrenmek.
Gaussian bulanıklaştırma uygulamak.
Mozaik efektleri oluşturmak.
Tespit edilen yüz bölgelerini maskelemek.
3. Kullanılan Kütüphaneler
OpenCV
NumPy
OS
Time
4. Uygulama

Program, yüz tespit yöntemleri kullanarak görüntülerdeki yüz bölgelerini belirlemektedir.

Tespit edilen bölgelere bulanıklaştırma, mozaikleme ve kapatma gibi farklı anonimleştirme yöntemleri uygulanmaktadır.

Kullanıcı, görüntü veya video işleme sırasında maskeleme yöntemleri arasında geçiş yapabilmektedir.

5. Beklenen Çıktı

Tespit edilen yüzlerin farklı maskeleme teknikleri kullanılarak anonimleştirildiği görüntü veya video.

6. Sonuç

Yüz maskeleme, video gözetimi, medya işleme ve kişisel verilerin korunması açısından önemli bir tekniktir. Ancak yalnızca yüzlerin maskelenmesi, her durumda tam anonimleştirme veya KVKK'ya uygunluk sağlandığı anlamına gelmez.

Ders 19 – Su Yüzeyinde Hedef Tespiti
1. Giriş

Bu derste, görüntü işleme teknikleri kullanılarak su yüzeyindeki nesnelerin tespit edilmesi ele alınmaktadır.

2. Amaçlar
Su yüzeyi analizini anlamak.
Renk tabanlı bölütleme yöntemini öğrenmek.
Hareketli nesneleri tespit etmek.
Görüntü kontrastını analiz etmek.
Su yüzeyindeki olası hedefleri belirlemek.
3. Kullanılan Kütüphaneler
OpenCV
NumPy
4. Uygulama

Program, CLAHE yöntemi kullanarak görüntü görünürlüğünü iyileştirmekte ve renk bilgileri aracılığıyla su yüzeyini analiz etmektedir.

Su bölgesi diğer alanlardan ayrılmakta ve maskeleme teknikleri kullanılarak olası hedefler belirlenmektedir.

Tespit performansını iyileştirmek amacıyla renk ve hareket bilgileri birlikte değerlendirilebilmektedir.

5. Beklenen Çıktı

Su bölgesinin, tespit edilen hedeflerin ve ilgili tespit maskelerinin gösterildiği işlenmiş bir video.

6. Sonuç

Su yüzeyinde hedef tespiti, görüntü işleme tekniklerinin çevresel izleme ve otomatik görsel analiz uygulamalarında nasıl kullanılabileceğini göstermektedir.

Ders 20 – Otonom Karar Destek Sistemi
1. Giriş

Bu derste, tespit edilen nesnelerin konumlarını ve hareketlerini analiz ederek anlamlı bilgiler üreten otonom bir karar destek sistemi geliştirilmektedir.

2. Amaçlar
Otonom görsel analiz kavramını anlamak.
Nesne tespiti ve takibini öğrenmek.
Nesne konumlarını hesaplamak.
Mesafe ve hız tahmini yapmak.
Karar süreçlerini destekleyen bilgiler üretmek.
Analiz sonuçlarını kaydetmek.
3. Kullanılan Kütüphaneler
OpenCV
NumPy
JSON
Math
Collections
4. Uygulama

Program, video kareleri boyunca nesneleri tespit etmekte ve takip etmektedir.

Tespit edilen nesnelere kimlik numaraları atanmakta ve hareketleri hesaplanmaktadır.

Kalibrasyon bilgileri kullanılarak mesafe ve hız tahminleri yapılmaktadır.

Elde edilen sonuçlar, daha sonra analiz edilmek üzere JSON formatında kaydedilebilmektedir.

5. Beklenen Çıktı

Takip edilen nesnelerin, kimlik numaralarının, hareket ölçümlerinin ve analiz bilgilerinin gösterildiği bir video ekranı.

6. Sonuç

Otonom karar destek sistemleri, bilgisayarlı görü teknolojilerinin görsel verileri anlamlı bilgilere dönüştürerek otomatik izleme ve karar verme süreçlerini nasıl destekleyebileceğini göstermektedir.

Ders 21 – YOLOv8 ile Gerçek Zamanlı Nesne Tespiti
1. Giriş

Bu derste, YOLOv8 derin öğrenme modeli kullanılarak gerçek zamanlı nesne tespiti gerçekleştirilmektedir.

2. Amaçlar
Derin öğrenme tabanlı nesne tespitini anlamak.
YOLOv8 modelinin çalışma prensibini öğrenmek.
Gerçek zamanlı videoda nesneleri tespit etmek.
Güven skorlarını anlamak.
Trafikle ilgili nesneleri belirlemek.
Tespit hassasiyetini ayarlamak.
3. Kullanılan Kütüphaneler
OpenCV
NumPy
Ultralytics YOLOv8
PyTorch
4. Uygulama

Program, önceden eğitilmiş bir YOLOv8 modelini yükleyerek kamera veya video kaynağından alınan görüntü karelerini işlemektedir.

Model, nesneleri tespit ederek sınırlayıcı kutular, sınıf etiketleri ve güven skorları oluşturmaktadır.

Sistem ayrıca güven skoru eşiğinin ayarlanmasına ve trafikle ilgili nesne sınıflarının filtrelenmesine olanak sağlamaktadır.

5. Beklenen Çıktı

Tespit edilen nesnelerin sınırlayıcı kutular, sınıf etiketleri ve güven skorlarıyla gösterildiği gerçek zamanlı video ekranı.

6. Sonuç

YOLOv8, gerçek zamanlı nesne tespiti için etkili bir yaklaşım sunmaktadır. Trafik izleme, güvenlik ve akıllı ulaşım sistemleri gibi alanlarda kullanılabilmektedir.

Ders 22 – Gerçek Zamanlı Yol Güvenliği Analizi
1. Giriş

Bu derste, YOLO tabanlı nesne tespiti ve nesne takibi kullanılarak gerçek zamanlı bir yol güvenliği analiz sistemi geliştirilmektedir.

2. Amaçlar
Akıllı trafik izleme sistemlerini anlamak.
Araçları gerçek zamanlı olarak tespit etmek.
Araçları video kareleri boyunca takip etmek.
Farklı araç kategorilerini belirlemek.
Trafik şeritlerindeki hareketliliği analiz etmek.
Trafik yoğunluğunu tahmin etmek.
Trafik izleme raporları oluşturmak.
3. Kullanılan Kütüphaneler
OpenCV
NumPy
Ultralytics YOLO
PyTorch
LAP
JSON
Collections
4. Uygulama

Program, otomobil, motosiklet, otobüs ve kamyon gibi araçları tespit etmek amacıyla YOLO modelini kullanmaktadır.

Bir takip algoritması, araçlara benzersiz kimlik numaraları atayarak hareketlerini izlemektedir.

Sistem, önceden belirlenen trafik şeritlerini analiz etmekte, araç hareketliliğini hesaplamakta ve trafik yoğunluğunu tahmin etmektedir.

Performans bilgileri ve trafik istatistikleri JSON formatında kaydedilebilmektedir.

5. Beklenen Çıktı

Tespit edilen araçların, takip bilgilerinin, şerit hareketliliğinin, trafik yoğunluğunun ve performans istatistiklerinin gösterildiği gerçek zamanlı bir trafik izleme ekranı.

6. Sonuç

Bu proje, bilgisayarlı görü ve derin öğrenme teknolojilerinin birleştirilerek akıllı ulaşım sistemlerinin geliştirilmesinde ve yol güvenliği analizlerinin desteklenmesinde nasıl kullanılabileceğini göstermektedir.

GENEL PROJE BİLGİLERİ
Kullanılan Temel Teknolojiler
Python
OpenCV
NumPy
Bilgisayarlı Görü (Computer Vision)
Görüntü İşleme (Image Processing)
Derin Öğrenme (Deep Learning)
YOLOv8
Genel Öğrenme Kazanımları

Bu proje kapsamında gerçekleştirilen 22 uygulamalı ders sayesinde görüntü işleme, görüntü iyileştirme, gürültü giderme, nesne tespiti, nesne takibi, gerçek zamanlı video analizi ve bilgisayarlı görü uygulamaları alanlarında teorik bilgi ve pratik beceriler kazanılmıştır.

Python programlama dili ile OpenCV ve NumPy kütüphaneleri kullanılarak çeşitli görüntü işleme algoritmaları uygulanmıştır.

Ayrıca YOLOv8 derin öğrenme modeli kullanılarak gerçek zamanlı nesne tespiti ve trafik analizi uygulamaları geliştirilmiştir.

Bu çalışmalar, görüntü işleme ve bilgisayarlı görü teknolojilerinin mühendislik alanındaki pratik kullanımının anlaşılmasına katkı sağlamıştır.

Hazırlayan

Roda Abokor

Elektrik-Elektronik Mühendisliği Öğrencisi

GitHub Deposu

Goruntu-Isleme – Image Processing Projects
