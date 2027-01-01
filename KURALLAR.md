# Yayın kuralları

## Haber nasıl eklenir
1. `haberler/ID.json` dosyasını yaz. ID: `YYYY-AA-GG-kisa-ad` (küçük harf, rakam, tire).
2. `python3 ekle.py ID` çalıştır. Dosyayı denetler ve `liste.json` sonuna ekler. Aynı ID ile yeniden çalıştırmak sürümü artırır, yani sitedeki haberi günceller.
3. `git pull --rebase` sonrası `main` dalına gönder. Site 10 dakikada bir bakar.

## Alanlar
`baslik` (en çok 70 karakter), `slug`, `ozet` (180-320 karakter; aşağıdaki Giriş metni kuralı), `kategori` (gundem, politika, ekonomi, dunya, spor, magazin, teknoloji, saglik, yasam, egitim, kultur-sanat, otomotiv, yerel), `etiketler` (2-4; son dakika haberinde "Son dakika"), `icerik` (HTML: p, h2, ul, ol, table, strong), isteğe bağlı `tarih` ("YYYY-AA-GGTSS:DD", Türkiye saati, ileri saatte yayın), isteğe bağlı `onay: true` (sahibin onayını bekler), `gorsel` {`dosya`: Wikimedia Commons'taki tam dosya adlarından 3-6 aday (liste), `alt`, `aciklama`}. Site lisansı açık, yatay ve en az 1000 piksel olan ilk adayı kullanır; künye ve lisansı kendisi yazar. Hiçbiri uymazsa haber yayınlanmaz, onay bekler. Dosya adlarını yalnızca arama sonuçlarından (commons.wikimedia.org) aynen al, uydurma. Bütün adaylar aynı konuyu göstermeli.
Fragman: `[gg_video id="YOUTUBE_ID" baslik="Başlık"]` (yalnızca yapımcının resmî kanalı).

## Yazım
- Her olgu, sayfası açılmış en az iki kaynaktan ya da resmî açıklamadan doğrulanır. Çelişen bilgi kesinmiş gibi yazılmaz.
- Metin tamamen özgün, 2-6 ara başlıklı (uzunluk için aşağıdaki "Dil, derinlik ve uzunluk"); okura iş gören bilgi (tablo, tarih, adım) içerir. Dolgu cümle yok.
- Dış haber sitesine bağlantı verilmez; bilginin asıl sahibi metinde anılır ("AFAD'a göre").
- Aynı konu ikinci kez yazılmaz; gelişme varsa mevcut haber güncellenir.
- Görsel: konuyla ilgili yer, nesne, bina fotoğrafı. Tanınmış ya da özel kişilerin fotoğrafı kullanılmaz; İSTİSNA: Kim Kimdir yazıları ile tek bir sporcu ya da sanatçıyı anlatan haberler (en alttaki "Kişi haberinde kapak" bölümü). Kim Kimdir yazısında kapakta kişinin kendi serbest lisanslı fotoğrafı ZORUNLUDUR (KONULAR.md, "KAPAKTA KİŞİNİN KENDİSİ"). Arşiv ya da temsilî ise açıklamada yazılır. Yazılı kart yapılmaz.
- Görsel güncel görünmeli: son 5-6 yılda çekilmiş, net, renkli, yüksek çözünürlüklü fotoğraf seç. Aramaya yıl ekle (2022, 2023, 2024, 2025, 2026) ve adında yeni tarih geçen dosyaları adayların başına koy. Adından ya da açıklamasından eski olduğu anlaşılan (siyah beyaz, 2015 öncesi, taranmış, kartpostal) dosyaları kullanma; istisna yalnızca tarih konulu haberlerdir. Tarihi belirsiz dosyayı ancak daha iyisi yoksa en sona yaz.

## Giriş metni kuralı (`ozet`; başlığın altında büyük harflerle görünen metin, Sercan'ın isteği, 22 Aralık 2026)
Bu metin bilgi notu değil, yazının GİRİZGÂHIDIR: iyi bir gazetenin deneyimli yazı işleri müdürünün kaleminden çıkmış gibi. 2-3 cümle, 180-320 karakter.
- İlk cümle haberin özünü ve asıl bilgiyi verir. İkinci cümle anlamını açar: neyi değiştirdiğini, hangi gerilimi ya da soruyu taşıdığını, neden önemli olduğunu. Cümleler birbirine bağlı aksın.
- Kopuk bilgi kırıntılarını yan yana dizme. Yaş, tarih, görev süresi gibi künye bilgisi ancak cümleye anlam katıyorsa girer.
- Başlığı ve ilk paragrafı tekrar etme. İlk paragraf girizgâhın bıraktığı yerden devam eder.
- Süs değil isabet: içi boş övgü, klişe ("gönüllerde taht kurdu", "adından söz ettirdi", "damga vurdu"), ünlem, üç nokta, soru yığını yok. Doğrulanmamış yorum yok. Ölüm ve afet haberinde sade ve ağırbaşlı ol, edebiyat yapma.
- Kötü: "Tarihi geniş kitlelere sevdiren İlber Ortaylı, 13 Mart 2026'da 78 yaşında hayatını kaybetti. Yedi yıl Topkapı Sarayı Müzesi'ni yönetti."
- İyi: "Tarihi akademinin dışına taşıyıp gündelik sohbetin konusu yapan İlber Ortaylı, geride kitaplarından fazlasını bıraktı. Arşivlerden Topkapı Sarayı'na uzanan hayatı, bir bilim insanının toplumla nasıl konuşabileceğinin de hikâyesi."
- Kötü: "Faizsiz evlilik kredisi 50 bin lira artıyor. İkisi de 18-25 yaşında olan çiftler 300 bin lira alacak."
- İyi: "Yeni yılda evlenecek gençlere verilen faizsiz kredi 300 bin liraya kadar çıkıyor. Ancak tutarı artık çiftin yaşı belirliyor: 25 yaşın altındakilerle birkaç yaş büyükler arasında 50 bin liralık fark var."

## Dil, derinlik ve uzunluk (Sercan'ın isteği, 22 Aralık 2026; görev metnindeki eski kelime sayılarının yerine geçer)
Sercan'ın eleştirisi: "Kısa kısa cümleler, bomboş gibi, sanki ilkokul çocuğu yazıyor. Kültürlü insanların okuduğunu, akademisyenlerin seviyesinde yazman gerektiğini unutma." Hedef üslup: nitelikli bir gazetenin pazar eki ya da saygın bir düşünce dergisi. Okur eğitimli, seçici, sabırlıdır; ona bilgi listesi değil, kurulmuş bir düşünce sunulur.
ÜSLUP KURALLARI
- Düşünceyi birden çok yargıyı bağlayan, akan cümlelerle kur. Neden-sonuç, karşıtlık, koşul ve zaman ilişkisini Türkçenin kendi araçlarıyla ver: -ken, -dıkça, -mekle birlikte, -sa da, -dığı için, -mak yerine, oysa, nitekim, üstelik, ne var ki, bu nedenle.
- Aynı özneyle başlayan ardışık cümleleri birleştir. "X yaptı. X söyledi. Bu Y'dir." dizilişi YASAK.
- Ortalama cümle 15-22 kelime. 9 kelimeden kısa cümle en çok yüzde 15; yalnızca vurgu için ve seyrek. En az beşte biri 20 kelimeden uzun. ekle.py bunu ölçer ve geçmeyeni reddeder. Ama yapay uzatma, noktalı virgülle yapıştırma da yok; cümle bir solukta okunabilmeli.
- Paragraf 3-5 cümle ve tek bir düşünce taşır; ilk cümle savı kurar, sonrakiler onu açar, son cümle bir sonraki paragrafa bağlar.
- Olguyu verdikten sonra anlamını söyle: neyin göstergesi, neyle çelişiyor, kime ne getiriyor. Yorum, metindeki veriden çıkmalı; veriyi aşan yargı yazılmaz.
- Türkçe düşünerek kur; İngilizceden çeviri kokan kalıplardan kaçın ("tablo gösteriyor ki", "bu, ... anlamına geliyor", "gözler ... çevrildi", "masada", "kapıyı araladı"). Bir kalıbı yazıda ikinci kez kullanma.
- Ara başlıkların yarıdan fazlası soru olmasın; en çok iki soru başlığı, kalanı içeriği özetleyen ifade.
- Klişe, slogan, ünlem, okura "siz" diye ders verme yok. Ağdalı, eskimiş sözcüklerle de süslenmez; incelik açıklıktan gelir.
ÖRNEK. Kötü: "Komisyon bugün toplandı. Rakam çıkmadı. TÜRK-İŞ toplantıya katılmadı. Talebi 46 bin lira."
İyi: "Komisyon üçüncü kez toplanmasına karşın bir rakam üzerinde uzlaşamadı; işçi tarafını temsil etmesi gereken TÜRK-İŞ ise, yapısına itiraz ettiği bu kurulun toplantısına katılmak yerine 46 bin liralık talebini dışarıdan duyurmayı seçti."
UZUNLUK
- Kısa haber 450-600, ayrıntılı haber 650-900, kişi yazısı ve dizi rehberi 600-1.100 kelime. Örnek yazılar: 2026-12-22-ilber-ortayli-kimdir (kişi), 2026-12-22-asgari-ucret-ucuncu-toplanti-yapildi ve 2026-12-22-final-yapan-diziler (haber); yazmadan önce birini oku, bu düzeyin altına düşme. Kaynakta olmayan duygu, sahne ya da "ilk kez" iddiası ekleme. Son dakika haberi ilk anda 250 kelimeyle girilebilir, bilgi geldikçe 450'nin üstüne çıkarılır.
- Uzunluk tekrardan değil derinlikten gelir. Şunlardan konuya uyanları ekle: olayın arka planı ve buraya nasıl gelindiği, geçmiş yıllarla ya da başka ülkelerle karşılaştırma, kimin nasıl etkileneceği, uzmanların ya da tarafların ayrıştığı nokta, henüz bilinmeyenler, bundan sonraki takvim.
- Her paragraf yeni bir bilgi ya da düşünce taşısın. Aynı bilgi girişte, tabloda ve metinde üç kez söylenmez; tablo varsa metin tabloyu yorumlar.
- Ana anlatım paragraftır. Liste ve tablo yalnızca karşılaştırma, takvim ya da adım için. İki cümlelik ara başlık altları bırakma.
- Doğrulanmış malzeme 450 kelimeyi doldurmuyorsa şişirme; konu haber değeri taşımıyordur, başka konu seç.

Etiket sayısı: 3-4. Yalnızca haberde gerçekten geçen kişi, kurum, yer ve konu adları; daha fazlası arama sıralamasına katkı vermez.

## Konu fikri
Reddit ve benzeri yerler yalnızca konu fikri için taranabilir; metin, görsel, video kopyalanmaz, özel kişilerin anlattıkları haber yapılmaz. Olgular her zamanki gibi iki kaynaktan doğrulanır.

## Gelişen olaylar (her çalışmada ilk iş)
Son 48 saatin "Son dakika" haberlerini yeniden ara. Sitedeki sayı ya da bilgi eskidiyse önce onu güncelle: haber depodaysa aynı ID ile, ESKI-HABERLER.md'deyse sitedeki adresiyle (slug) güncelle. Yeni haber yazmak bundan sonra gelir.

## Görsel seçenekleri
- `gorsel.pexels` (Pexels ya da Pixabay'de aranır): İngilizce kısa arama ("stethoscope on desk"). Yalnızca genel konularda (sağlık, yaşam, eğitim, ekonomi, teknoloji, yemek, hava) kullan; kişi değil nesne ya da mekân ara. Gerçek olay (deprem, kaza, yangın), belirli yer, kurum ve kulüp haberinde kullanma, orada Commons adayı ver. Yanına her zaman `dosya` adaylarını da yaz: Pexels ya da Pixabay anahtarı yoksa onlar kullanılır.
- Site Commons fotoğraflarında çekim yılına bakar: 2019 ve sonrası önceliklidir, 2016 öncesi kullanılmaz. Tarih konulu haberde `gorsel.eski: true` yaz.
- Yayındaki haberin görselini de değiştirmek için `gorsel.yenile: true` ekleyip ekle.py'yi yeniden çalıştır.
- `yerel` (`"gorsel": {"yerel": "ad.jpg", ...}`): Sercan'ın sohbette gönderdiği fotoğraf ile Kim Kimdir yazılarında `foto-istek.json` yoluyla hazırlanan fotoğraf içindir (KONULAR.md, "KAPAKTA KİŞİNİN KENDİSİ"), `gorseller/` klasöründeki JPEG'i alır. Zamanlanmış görevler yalnızca şu arşivdekileri kullanabilir (yanına yedek olarak `dosya` da yazılır): `ceyrek-altin.jpg` (çeyrek altınlar; altın, düğün, takı haberleri); `ronaldo-al-nassr.jpg` (Ronaldo haberleri; açıklamaya mutlaka "Fotoğraf: Mehrdad Esfahani / SNN, Wikimedia Commons, CC BY 4.0 (kırpıldı)." yazılır). İnternetten bulunan fotoğraf bu yolla ASLA konmaz. Sitede eklenti 1.16.0 kurulu olmadan çalışmaz. ilber-ortayli.jpg (künye: "Fotoğraf: Khutuck / Wikimedia Commons, kamu malı (kırpıldı, yanları genişletildi)."). hulya-kocyigit.jpg (künye: "Fotoğraf: F.N. Broers / Anefo, Hollanda Ulusal Arşivi, Wikimedia Commons, CC BY-SA 3.0 NL (kırpıldı, yanları genişletildi)."). kadir-inanir.jpg (künye: "Fotoğraf: Sabri76 / Wikimedia Commons, CC BY-SA 3.0 (kırpıldı, büyütüldü, yanları genişletildi)."). susuz-yaz-kocyigit-erol-tas.jpg (Susuz Yaz ve Erol Taş yazılarında; künye: "Fotoğraf: F.N. Broers / Anefo, Hollanda Ulusal Arşivi, Wikimedia Commons, CC0 (kırpıldı)."). turkan-soray.jpg (künye: "Fotoğraf: © Nevit Dilmen / Wikimedia Commons, CC BY-SA 3.0 (kırpıldı, netleştirildi)."). isla-saona.jpg (Survivor haberleri; künye: "Fotoğraf: Tamas Iklodi / Wikimedia Commons, CC BY-SA 3.0 (kırpıldı)."). acun-ilicali.jpg (künye: "Fotoğraf: Zafer / Wikimedia Commons, CC BY 4.0 (kırpıldı)."). turabi-camkiran.jpg (künye: "Fotoğraf: Mehmet Çamkıran / Wikimedia Commons, CC BY 3.0 (kırpıldı)."). mert-hakan-yandas.jpg (kırmızı formalı olan Yandaş; künye: "Fotoğraf: mlsz.hu – Macaristan Futbol Federasyonu / Wikimedia Commons (kırpıldı)."). robert-downey-jr.jpg (Avengers ve Downey haberleri; künye: "Fotoğraf: Gage Skidmore / Wikimedia Commons, CC BY-SA 2.0 (kırpıldı)."). kuba-goruntu-*.jpg (yazı içi; yalnız Trump’ın Küba görüntüleri haberinde). arda-guler.jpg (Arda Güler haberleri; künye: LawEnthusiast / Wikimedia Commons, CC BY-SA 4.0, kırpıldı, ışığı düzenlendi, yanları genişletildi; yazı sonuna künye eklenir). samancilar-soz-kapagi.jpg (yalnız Menderes Samancılar’ın Türkiye sineması haberi; kendi tasarımımız). kuba-havana-tersane.jpg (yalnız 28 Aralık Küba saldırısı haberleri; açıklamada "ABD'nin etiketi, bağımsız doğrulanmadı" yazılır). celal-sengor.jpg (künye: "Fotoğraf: ErturacMK / Wikimedia Commons, CC BY-SA 3.0 (kırpıldı)."). dostoyevski.jpg (künye: "Tablo: Vasili Perov, Tretyakov Galerisi / Wikimedia Commons, kamu malı (kırpıldı)."). erol-tas.jpg (künye: "Fotoğraf: F.N. Broers / Anefo, Hollanda Ulusal Arşivi, Wikimedia Commons, CC0 (kırpıldı, yanları genişletildi)."). emily-bronte.jpg (künye: "Resim: Branwell Brontë / Wikimedia Commons, kamu malı (kırpıldı, solu genişletildi)."; kimliği tartışmalı, açıklamada belirt). orhan-pamuk.jpg (künye: "Fotoğraf: David Shankbone / Wikimedia Commons, CC BY 3.0 (kırpıldı)."). magnus-carlsen.jpg (künye: "Fotoğraf: Andreas Kontokanis / Wikimedia Commons, CC BY-SA 2.0 (kırpıldı, yanları genişletildi)."). KULLANILMAZ: Halil İnalcık 1981 HURI fotoğrafı (çekeni bilinmiyor, kamu malı etiketi tutarsız). ferhan-sensoy.jpg (künye: "Fotoğraf: Serkan Yakın, sekoloji.com/detay / Wikimedia Commons, CC BY-SA 3.0 (kırpıldı, sağı genişletildi)."). sabahattin-ali.jpg (künye: "Fotoğraf: çekeni bilinmiyor / Wikimedia Commons, kamu malı (kırpıldı)."). michael-jordan.jpg (künye: "Fotoğraf: Joshua Massel / Wikimedia Commons, CC BY-SA 2.0 (kırpıldı, kenarlara bulanık fon eklendi)"). elon-musk.jpg (künye: "Fotoğraf: Gage Skidmore / Wikimedia Commons, CC BY-SA 4.0 (kırpıldı)."). albert-einstein.jpg (künye: "Fotoğraf: Ferdinand Schmutzer / Wikimedia Commons, kamu malı (kırpıldı)."). richarlison.jpg (künye: "Fotoğraf: Hossein Zohrevand / Tasnim Haber Ajansı, Wikimedia Commons, CC BY 4.0 (kırpıldı, kenarlara bulanık fon eklendi)"). ingmar-bergman.jpg (künye: "Fotoğraf: Louis Huch / Svenska Filminstitutet, Wikimedia Commons, kamu malı (büyütüldü, yanları genişletildi)."). max-von-sydow.jpg (künye: "Fotoğraf: Mario Antonio Pena Zapatería / Wikimedia Commons, CC BY-SA 2.0 (kırpıldı, yanları genişletildi)."). gunnar-bjornstrand.jpg (künye: "Fotoğraf: Wikimedia Commons, kamu malı (kırpıldı, yanları genişletildi)."). bibi-andersson.jpg (künye: "Fotoğraf: Harry Pot / Anefo, Hollanda Ulusal Arşivi, Wikimedia Commons, CC BY-SA 3.0 NL (kırpıldı, yanları genişletildi)."). yedinci-muhur-bergman-ekerot.jpg (yalnız bu filmle ilgili yazılarda; künye: "Fotoğraf: Louis Huch / Svensk Filmindustri, Wikimedia Commons, kamu malı (kırpıldı, büyütüldü, yanları genişletildi)."). 12-kizgin-adam.jpg (yalnız bu filmle ilgili yazılarda; künye: "Fotoğraf: United Artists / Wikimedia Commons, kamu malı (kırpıldı)."). bisiklet-hirsizlari.jpg (yalnız bu filmle ilgili yazılarda; künye: "Fotoğraf: Wikimedia Commons, kamu malı (kırpıldı).").
- Yazıyı yayından çekmek: `{"yama": true, "slug": "...", "gizle": true}`; geri getirmek için `"goster": true`. Yazı silinmez, panelde Taslak olur. YALNIZCA Sercan isteyince; zamanlanmış görevler kullanmaz. Eklenti 1.20.0 gerekir.
- Yalnızca görsel değiştirmek: `{"yama": true, "slug": "haberin-adresi", "gorsel": {...}}`.

## Depo öncesi haberleri güncelleme
ESKI-HABERLER.md'deki haberler artık güncellenebilir: sitedeki adresini (`slug`) aynen kullanarak tam haber dosyası yaz. Site aynı adresteki haberi bulup metnini değiştirir. Adresi sitede görmeden tahmin etme.

Kaza, çökme, yangın haberinde şehrin turistik yeri (türbe, kale, manzara, meydan) kullanma, haberle ilgisiz durur. Önce o ilin ambulans, itfaiye, AFAD aracı ya da hastane fotoğrafını ara; bulunmazsa `gorsel.sondakika: true` yaz, gazetenin kendi Son Dakika görseli kullanılır. Bu haberlerde `gorsel.pexels` KULLANMA. Başka bir olayın enkaz fotoğrafı kullanılmaz.

## GÖRSEL SEÇİMİ, SON HALİ (Sercan'ın isteği, 22 Aralık 2026 akşamı; aşağıdaki ve yukarıdaki görsel kurallarıyla çelişirse BU geçerlidir)
Sercan her görsel için ayrı ayrı uyarmak istemiyor. Haberi göndermeden önce kendine sor: "Bu fotoğrafı gören, haberin konusunu anlar mı?" Anlamıyorsa değiştir.
1. Önce olayın yerinin, kurumun ya da kişinin mesleğinin gerçek ve güncel fotoğrafı (Commons).
2. KAZA, YANGIN, ÇÖKME, DEPREM, SUÇ, ÖLÜM haberinde `gorsel.pexels` YASAK (ekle.py reddeder). Pexels/Pixabay fotoğrafı etikete göre körlemesine geliyor; 22 Aralık'ta üç kişinin öldüğü yangın haberine ateş gösterisi yapan bir sanatçının fotoğrafı geldi, bu bir daha olmaz. Bu haberlerde yalnızca adı ne olduğunu açıkça söyleyen Commons dosyası (yangın: "Fire close up texture.jpg", "Flames, closeup.jpg" ya da "Fire trucks in Istanbul.jpg"; arama kurtarma: "An AFAD vehicle.jpg"; `eski: true` yaz, açıklamaya "Temsilî fotoğraf." koy) kullan. Böyle bir dosya aramada görünmüyorsa `sondakika: true`.
   Diğer konularda pexels araması tek anlamlı, somut ve nesne odaklı olsun ("microscope laboratory" gibi); gösteri, eğlence, mizah ya da mecaz çağrıştırabilecek tek sözcüklü aramalar ("fire", "crash", "explosion", "dark") kullanılmaz.
3. Temsilî fotoğraf yakın çekim ve tarafsız olsun: yabancı polis, itfaiye, ambulans aracı, tabela, plaka, para, bayrak görünmesin. Ceset, yaralı, ağlayan insan, çocuk yok.
4. Konuyla bağı zayıf genel fotoğraf (futbol yönetimi haberine top, siyaset haberine manzara, kurum haberine masa) kullanma.
5. `gorsel.sondakika` yalnızca büyük olayın ilk dakikalarında ve uygun hiçbir fotoğraf bulunamazsa; günde en çok 1. İlk güncellemede fotoğrafla değiştir.
6. Aynı ya da birbirine çok benzeyen görsel aynı gün iki haberde kullanılmaz.

## Yabancı ve yapay görsel yasağı
- Türkiye'deki bir haberde yabancı ülkeye ait araç, üniforma, tabela, plaka, para, bina ya da bayrak görünen fotoğraf kullanılmaz.
- `gorsel.pexels` yalnızca ülkesi belli olmayan yakın çekimler içindir (yemek, ilaç, telefon, kitap, doğa, hava). Ambulans, polis, itfaiye, hastane, okul, mahkeme, trafik, para gibi ülkeye göre değişen konularda kullanma; para gerekiyorsa aramayı "turkish lira" yap.
- Poz verilmiş, stüdyo havalı, simgesel (el sıkışma, ampul, grafik oku) stok fotoğraflardan kaçın.
- Yurt dışındaki olayda o ülkenin fotoğrafı kullanılır.
- Son dakika haberi (deprem, kaza, çökme, yangın, saldırı) ve elde o yerden gerçek, güncel fotoğraf yoksa: `gorsel.sondakika: true`. Yanına varsa `dosya` adaylarını da yaz. Günde en çok 2-3 haberde kullan; sıradan haberde kullanma. Ana sayfada iki kırmızı Son Dakika görseli YAN YANA DURMAZ (Sercan'ın isteği): yenisini koyarken bugün başka haberde kullanılmışsa önce o haberin görselini olayı anlatan tarafsız bir nesne fotoğrafıyla değiştir (`gorsel.pexels` + `yenile: true`; ör. maden için "black coal pieces"). ekle.py ikincisini reddeder; aynı anda iki büyük olay olursa ve değiştirecek görsel yoksa `"sondakika": "zorunlu"` yaz. "Son dakika" etiketi yalnızca son 12 saatin gelişmesi içindir, eskiyince kaldırılır.

## Onay kuralının güncel hali (22 Aralık 2026 akşamı, Sercan: "Böyle şeyleri sorma, yayınla")
Bu bölüm görev metnindeki onay listesinin YERİNE GEÇER. Haberler sorulmadan yayınlanır. Can kaybı, çocukların da hayatını kaybettiği kaza, yangın ve afet haberleri dâhil. Bu haberlerde şunlara uy:
- Ölen, yaralanan ve mağdur kişilerin adı, fotoğrafı, adresi yazılmaz. İstismar ya da şiddet mağduru çocuğu tanıtacak hiçbir ayrıntı (okul, mahalle, akraba) verilmez.
- Sayılar kaynaklarda çelişiyorsa beklemek yerine çelişki metinde açıkça yazılır, netleşince güncellenir.
- Tek kaynaklı iddia yazılmaz; ikinci kaynak bulununca yazılır.
- Dava ve soruşturma haberi masumiyet karinesine uygun, isimsiz ya da resmî açıklamadaki kadar yazılır.
`onay: true` yalnızca, adı açıkça yazılması gereken bir kişi ya da kuruma ağır suçlama içeren ve resmî açıklamaya dayanmayan haber içindir; mümkünse böyle haber hiç yazılmaz. İntihar haberi yazılmaz.

## Canlı akış (22 Aralık 2026, Sercan'ın isteği)
Site canlı görünmeli, ama haber sayısı hedef DEĞİLDİR; "Tık süzgeci" bölümü önce gelir.
- Sürekli okunan konular: hava ve uyarılar, zam ve akaryakıt, altın ve döviz, maaş-emekli-asgari ücret, memur alımı ve sınav takvimi, maç sonucu ve programı, transfer (yalnızca resmî açıklama), kült sinema (KONULAR.md; dizi haberi ve rehberi yazılmaz), telefon ve uygulama yenilikleri, sağlık önerisi (uzman ya da kurum), ulaşım, resmî karar, dünyadan ilginç haber.
- Son saatlerin haberini seç; dünden kalan haberi yalnızca yeni bir bilgi varsa yaz.
- Başlık merak uyandırabilir ama yanıltamaz: asıl bilgiyi saklama ("O isim açıkladı!" gibi), üç nokta ve ünlem kullanma, tık tuzağı kurma.
- Sayıyı doldurmak için kalite düşürülmez. Doğrulanmış ikinci haber yoksa bir haber yeter.

## Google'da anlık arananlar (konu seçiminde ilk ölçüt, Sercan'ın isteği, 22 Aralık 2026)
Her çalışmada konu seçmeden önce şu sayfayı WebFetch ile aç: https://trends.google.com/trending/rss?geo=TR (o an Türkiye'de yükselen aramalar, yaklaşık hacim, ilgili haberler). ÖNEMLİ: Sayfa bazen aylar öncesinin kopyasını verir. Yayın tarihi (pubDate) bugünün tarihi değilse listeyi kullanma; adresin sonuna `&t=` ve o anki saat-dakikayı ekleyip bir kez daha dene. Yine eskiyse ya da açılmazsa web aramasıyla o saatin en çok konuşulan konularını bul.
- Haberlerin en az yarısı bu listeden çıksın. Hacmi yüksek, son 6 saatte yükselmiş ve sitede henüz olmayan konu önce gelir.
- Önce insanların NEDEN aradığını bul (maç, transfer, karar, dizi, ölüm, zam). Sebebi doğrulanamayan aramayı yazma; hacmi yüksek olsa da söylenti, ifşa, suçlama, intihar ve bahis konularına girme. Transferde yalnızca kulüp ya da oyuncu açıklaması haberdir, iddia "iddia" olarak ve sahibiyle anılır.
- Aranan kişi tanınmıyorsa haberle birlikte "kimdir" bilgisi ver; yalnız kamuya açık bilgi.
- Listedeki tek kelimelik genel aramalarda ("fiyat", "hisse") ilgili haber başlıklarından asıl konuyu bul.

## Arama uyumu (SEO)
- Aranan ifade doğal biçimde başlığın ilk yarısında, slug'da, özette, ilk paragrafta ve bir ara başlıkta geçsin; aynı ifadeyi zorla tekrarlama.
- İlk iki cümle aramanın yanıtını doğrudan versin. Ara başlıklardan en az biri insanların gerçekten sorduğu soru olsun ("Saat kaçta?", "Ne zaman başlıyor?") ve hemen altında kısa, net yanıt bulunsun.
- Tarih, saat, tutar, kanal gibi bilgileri tabloda ver. Gelişen konuda yeni haber açmak yerine aynı haberi güncelle.
- Yalnızca aramadan pay almak için içi boş "saat kaçta, hangi kanalda" haberi yazma; okur aradığını bulmalı.

## Türkiye ağırlığı ve portal gündemi (Sercan'ın isteği, 22 Aralık 2026; konu seçiminde bağlayıcı)
- Her 10 haberin 8-9'u Türkiye'den ya da Türkiye'yi doğrudan ilgilendiren haber, en çok 1-2'si yurt dışından olsun. Google'da yükselen aramalardan seçerken de aynı oran geçerli. Seçmeden önce bugün yazılanları say; yurt dışı payı dolduysa yeni dış haber yazma (çok büyük dünya olayı hariç).
- Google listesinin yanında https://www.mynet.com/ ve https://www.mynet.com/haber sayfalarına da bak: büyük portalların öne çıkardığı, bizde olmayan Türkiye haberlerini kaçırma. Bu sayfalar yalnızca KONU fikri içindir; başlık, cümle, görsel alınmaz, bilgi en az iki başka kaynaktan ya da resmî açıklamadan doğrulanır, metin baştan kendi cümlelerimizle yazılır.
- Her çalışmadaki iki haberden biri Google'da yükselen aramadan, diğeri portalların öne çıkardığı Türkiye gündeminden seçilebilir.

## Değer testi (her haber için, sayıdan önce gelir; Sercan: "mükemmel bir iş çıkar", 22 Aralık 2026)
Google, okura değer katmadan çok sayıda sayfa üretmeyi spam sayar ve siteyi aramada geri atabilir. Bu yüzden her haberde aşağıdakilerden en az ikisi bulunsun, yoksa haberi YAZMA:
1. Kendi hesabımız ya da karşılaştırmamız (bütçeye etkisi, geçen yılla fark, illere göre tablo).
2. "Bu bana ne ifade ediyor?" sorusunun somut yanıtı (kim etkilenir, ne zaman, ne yapmalı).
3. Diğer haberlerde dağınık olan bilginin tek yerde, doğrulanmış ve düzenli hali.
4. Çelişen bilgiyi açıkça gösterme, neyin henüz bilinmediğini söyleme.
Başka bir haberin yeniden yazılmış hali değer sayılmaz. İyi ikinci haber yoksa bir haber yeter; günde 15-20 güçlü haber, 30 sıradan haberden iyidir.

## Son okuma (göndermeden önce)
Metni baştan sona bir kez okur gibi oku: Başlık ile metin uyuşuyor mu, sayılar tabloyla aynı mı, tekrar eden cümle var mı, "bugün/yarın" ertesi gün yanlış anlaşılır mı (tarih yaz), Türkçe karakter ve ekler doğru mu? Kalıp cümle ("gözler ... çevrildi", "merak konusu oldu") kullanma.

## Site içi bağlantı
Metinde konuyla gerçekten ilgili 1-3 haberimize bağlantı ver: `<a href="https://www.genclikgazetesi.com/SLUG/">anlamlı ifade</a>`. SLUG yalnızca haberler/ klasöründeki yayınlanmış haberlerden ya da sitede açılan adresten alınır. "Tıklayın" yazma. Dış siteye bağlantı yasağı sürüyor.

## Aynı olay, tek güncel haber
Gelişen olayda eski sayılarla ikinci bir haber açık kalmasın. Güncel haber dışındaki eski haber varsa onu da güncelle ya da farklı bir açıya çevirip güncel habere bağlantı ver.
Konya olayında güncel haber: 2026-12-22-konya-coken-bina-son-durum. 2026-12-22-konya-gecenin-akisi yalnızca gecenin kronolojisidir, sayıları güncellenmez.

## Son dakika taraması
Hızlı bakış için https://www.turkiyegazetesi.com.tr/son-dakika (saatli liste) ve "son dakika" web araması kullanılır. TRT ve AA'nın RSS adresleri bazen saatler, günler öncesinin kopyasını verir; saat bugünün son saatleri değilse kullanma. Listede görülen başlık kaynak değildir, haber en az iki güvenilir kaynağın sayfasından doğrulanır. Ölen ve yaralanan özel kişilerin adı yazılmaz.

## Günlük kategori planı (hedef, kota değil; değer testi önce gelir)
Günlük haberler toplam 16-21: Gündem 3-4, Politika EN AZ 1, EN ÇOK 5 (Sercan, 29 Aralık 2026: kesin), Ekonomi 2-3, Spor 2-3, Dünya 1-2, Yaşam 1, Sağlık 1, Eğitim 1, Teknoloji 1, Magazin 0-1 (zorunlu değil: bu kategoride az haber olması magazin yazmak için neden sayılmaz; yalnız ödül, festival, konser, gişe/reyting verisi ya da sanatçının kendi resmî duyurusu; söylenti ve özel hayat asla), Kültür-Sanat 0-1, Otomotiv ya da Yerel 1.
Bunun dışında: 10.18 çalışmasında HER GÜN 1 kült film (13.00'te yayınlanır); 16.18 çalışmasında salı ve cuma dosya, 10.18 çalışmasında filmin 2-4 kişisi de kim kimdir olarak yazılır (12.50; KONULAR.md, Kim kimdir), eski filmlerden kalan listeden günde 1 kişi 17.00'de; futbolcu yazılmaz; dizi rehberi YAZILMAZ, son dakika haberleri gerektiği kadar.
Her çalışmada bugün yayınlananları say, sayısı dolan kategoriden (son dakika hariç) yeni haber seçme, hiç girilmemiş kategoriye öncelik ver.

## Haberde video
Görüntüsü önemli olan haberde (test, maç özeti, kurtarma, açıklama, fragman) video aranır ve metnin üst bölümüne, ilk iki paragraftan sonra konur: `[gg_video id="YOUTUBE_ID" baslik="Kısa ad (Kanal)"]`. Haber başına en çok 1.
- Yalnızca asıl sahibinin ya da resmî yayıncının YouTube kanalı: bakanlık, kurum, kulüp, lig yayıncısı, yapımcı, TRT Haber, AA. Kişisel, derleme ve yeniden yükleme kanalları kullanılmaz.
- Kanalı doğrula: WebFetch ile `https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v=ID&format=json` aç, `author_name` ve başlığa bak. YouTube sayfası açılmazsa `https://noembed.com/embed?url=https://www.youtube.com/watch?v=ID` aynı bilgiyi verir. Doğrulanamazsa video koyma. ID uydurma, yalnızca arama sonucundan al.
- Ceset, yaralı, ölüm anı ya da çocuk yüzü içerebilecek video konmaz.

## Hesaplama araçları ve geri sayım
Oran ve tarihler `araclar.json` dosyasında; site saatte bir okur. Yalnızca "hesaplama araçları güncellemesi" görevi ya da resmî tarih değişikliği haberi yazan çalışma değiştirir. Değerler resmî kaynaktan doğrulanır, biçim bozulmaz (bozuk bölüm yok sayılır).
Konusu uyan haberde şu sayfalara bağlantı verilebilir (önce sayfanın sitede açıldığını kontrol et): vize-final-hesaplama, yks-net-hesaplama, lgs-net-hesaplama, brutten-nete-maas-hesaplama, maas-zam-hesaplama, kidem-tazminati-hesaplama, yillik-izin-hesaplama, kac-gun-kaldi, yks-kac-gun-kaldi, lgs-kac-gun-kaldi, ramazana-kac-gun-kaldi, yariyil-tatiline-kac-gun-kaldi.

## İzin isteyen sayfalar (22 Aralık 2026; bütün zamanlanmış görevler için, diğer maddelerden önce gelir)
Zamanlanmış çalışmada ekranda kimse yoktur. Web araması sonucunda çıkmamış bir adresi WebFetch ile açmak izin sorar ve çalışma dakikalarca bekleyip durur.
- WebFetch ile yalnızca O ÇALIŞMADAKİ web araması sonuçlarında görünen adresleri aç. Google Trends RSS, mynet.com ana sayfaları, turkiyegazetesi.com.tr/son-dakika, YouTube oembed ve noembed adreslerini, aramada çıkmadıysa hiç deneme; bu dosyada ya da görev metninde yazması yetmez.
- Bunların yerine: "son dakika", "Google Trends Türkiye bugün", "en çok aranan" ve "mynet haber" gibi 3-4 web araması yap, çıkan güncel haberlerden konu seç.
- Video kanalı arama sonucunda (kanal adı ve başlık birlikte) açıkça görünmüyorsa video koyma, haberi videosuz yayınla.
- Alt ajan (Agent) kullanma; bütün aramayı ve sayfa açmayı kendin yap. Alt ajanda adres aramada görünmemiş sayıldığı için izin sorusu çıkabiliyor.
- Bir araç izin isterse ya da zaman aşımına uğrarsa aynı şeyi ikinci kez deneme, başka kaynakla devam et.
- Depo: add_repo'yu her zaman `access: "push"` ile ve İLK iş olarak çağır. Gönderim reddedilirse add_repo'yu `push` ile bir kez daha çağırıp yeniden gönder. Yine olmazsa haberi ve hata metnini aynen son mesaja yaz.

## liste.json çakışırsa
İki çalışma aynı anda gönderirse `git pull --rebase` liste.json'da çakışma verir. Çözüm: `git checkout --ours liste.json` (rebase sırasında "ours" depodaki güncel listedir), kendi ID'lerin için `python3 ekle.py ID` komutunu yeniden çalıştır, `git add -A`, `GIT_EDITOR=true git rebase --continue`, gönder. Zorla gönderme (`--force`) yok.

## Kurum ve kulüp haberinde görsel (Sercan'ın isteği, 22 Aralık 2026)
Genel fotoğraf (top, çim saha, masa) koyma; görsel kurumu tanıtsın. Sıra: 1) o kurumun binası, tesisi, stadyumu, tabelası ya da bayrağı (Commons'ta gerçek fotoğraf; web aramasında dosya adını gör), 2) olayın geçtiği yer. Logoyu tek başına kapak yapma: logolar tescilli marka ve eser sayılır, serbest lisanslı değildir. Fotoğrafta tabelada görünmesinde sakınca yok. TFF için: TFFRivaFacility (1).jpg, TFFRivaFacility (6).jpg.

## Logo (Sercan'ın isteği, 22 Aralık 2026) — DURUM: AÇIK (eklenti 1.14.1, 22 Aralık 2026)
Haber doğrudan bir kurum, marka ya da uygulama hakkındaysa ve o yerin iyi, güncel fotoğrafı yoksa logo kapak olabilir.
- Biçim: `"gorsel": {"logo": true, "dosya": ["Dosya adı.svg"], "alt": "... logosu", "aciklama": "... logosu."}`. Dosya adını web aramasında (commons.wikimedia.org) gör; güncel logo olsun, eski logo (adında yıl aralığı olan) değil.
- Eklenti yalnızca Commons'ta kamu malı ya da serbest lisanslı logoyu alır. Kulüp armaları, TFF ve serbest olmayan logolar için deneme; bina, tesis, stadyum fotoğrafı kullan.
- Kaza, suç, dava, ölüm haberinde logo kullanma; kurumu haksız yere suçlar gibi durur. Logoyu değiştirme, üzerine yazı koyma.
- Günde en çok 3-4 haber.

## GÖZLE KONTROL EDİLMİŞ GÖRSELLER (22 Aralık 2026; önce buraya bak, `dosya` + `eski: true` ile kullan)
Zamanlanmış çalışmalar fotoğrafı göremez; bu dosyalar tek tek bakılıp seçildi. Aynı gün aynı dosyayı iki haberde kullanma.
- Yangın: Fire close up texture.jpg (yalnız alev), Fire trucks in Istanbul.jpg, FireEngineIstanbul (11).jpg, FireEngineIstanbul (9).jpg, FireEngineIstanbul (5).jpg
- Kaza, yaralanma, sağlık ekibi: Emergency Ambulance (Sağlık Bakanlığı) (Türkiye).jpg
- Arama kurtarma, afet: An AFAD vehicle.jpg
- Deprem: Seismogram at Weston Observatory.JPG, Historischer Seismograph.jpg
- Maden: Coal lumps.jpg, Lumps of coal.jpg, Coal miner hard hat with headlamp..jpg
- Bilim, laboratuvar: Compound Microscope Image.jpg
- Galatasaray: Galatasaray Nef Stadium entrance 2022.jpg, Galatasaray Arena North-West Corner.jpg, Galatasaray Nef Stadium 2022 (2).jpg
- TFF: TFFRivaFacility (1).jpg; Beşiktaş: Vodafone Park.jpg, Tüpraş Stadyumu 20231011 2.jpg
- Mahkeme, dava: Legal Gavel (27571702173).jpg, Don’t let the gavel scare you (5442878).jpg
- Altın: HER altın ve sabah piyasa haberinde Sercan'ın gönderdiği çeyrek altın fotoğrafı kullanılır (Sercan'ın isteği, 28 Aralık 2026; eski külçe görseli kuralının yerine): `"yerel": "ceyrek-altin.jpg", "dosya": ["Gold bullion bars.jpg"], "eski": true, "alt": "Çeyrek altınlar", "aciklama": "Çeyrek altınlar (arşiv)."`. Başka altın görseli arama; aynı görselin tekrarlanması burada sorun değil.
- Elektrik, enerji: Transmission Lines at Sunset.jpg
- Kar, kış (İstanbul): Istanbul photos by J.Lubbock 2015 457.jpg, Istanbul photos by J.Lubbock 2015 469.jpg
- Hastane, acil servis: ADÜ hastanesi ek bina.jpg, Taksim Eğitim Araştırma Hastanesi.jpg

### Pexels'ten gözle seçilenler (numarayla: `"gorsel": {"pexels_id": [35790726], "alt": "...", "aciklama": "Temsilî fotoğraf."}`)
`pexels` (arama) YASAK: doğum yardımı haberine yetişkin ayakları olan fotoğraf getirdi (24 Aralık 2026); ekle.py kabul etmez. Yalnız numara kullan. Listede olmayan numara YAZMA; numara uydurulmaz. Aynı numara 30 gün içinde ikinci kez kullanılmaz (bkz. TEKRAR YOK).
- Tarım, sera, kırsal yatırım (Yalova’da seralar ve tarlalar, drone çekimi; tanım Pexels sayfasından): 19851402
- Para, maaş, zam, ekonomi: 35790726, 35790727, 35790728, 35790730 (elde Türk lirası), 12944672 (bozuk para ve banknot)
- Para, emekli (İstanbul’da çay bardağı yanında Türk madenî paraları; tanım Pexels sayfasından): 7314473
- Saat, uyku, yaz saati (çalar saat): 19561331, 19909507
- Ekmek, fırın: 1118332 (sepette çeşitli ekmekler), 16521891 (tahta üzerinde uzun ekmekler); 18656839 (camında Türk bayrağı olan fırın; Sercan seçti, 29 Aralık 2026); ikisinin tanımı da Pexels sayfasından okundu, insan ve marka yok
- Akaryakıt, benzin, motorin, ÖTV (araca takılı pompa tabancası, yakın çekim; tanımlar Pexels sayfasından): 28641279, 20500733, 21811094, 11116152, 14437598
- Doğal gaz, boru hattı (açık alanda sanayi tipi gaz boruları, yakın çekim; tanım Pexels sayfa başlığından): 16138946
- Cezaevi, infaz, ceza (gökyüzü önünde dikenli telli çit, yüz yok; tanım Pexels sayfasından): 38253355, 36748230
- Döviz kuru: 7763040 (döviz bürosu tabelası), 4386149 (euro ve dolar banknotları), 15965061 (euro banknotları)
- Noter, sözleşme, resmî belge, başvuru (belge imzalayan el, yüz yok): 8730982, 8730977, 8441815, 7567600, 7054502, 8441783
- Elektrik faturası, sayaç: 12274476 (duvarda elektrik sayaçları)
- Bankamatik, emekli promosyonu, banka (bankamatik başında adam silüeti, Kastamonu Cide; Sercan seçti, 27 Aralık 2026): 20374573
- Pazar, gıda fiyatı, enflasyon, tüketici: 36856578, 36856580, 37310871, 30931742, 25033572, 35206309, 30931726, 24906755, 15818123
- Yağmur, hava durumu (İstanbul): 7971274 (İstiklal ve tramvay), 40378030, 7635646, 33411997, 34267924, 19207646
- Kar, köy sokağı (Kars, taş evler, Ocak 2025; tanım Pexels sayfasından): 30475762
- Sel, su baskını: 28447757, 28447763, 14562092, 17682749
- Trafik kazası (yalnız araç, insan yok): 2265634 (kırık cam), 11627918 (hasarlı araç ve şerit), 28443036, 29879066
- Hastane, sağlık sistemi (boş koridor, oda): 29948395, 5203594, 38816564, 11660581, 11660582, 19921278, 7380355, 11782003
- Sınav, YKS, LGS, ÖSYM (yüzsüz): 6683391, 6683393, 6683394, 6684222, 6684268, 6684209
- Genç işçi, kurye, güvencesizlik (gece kurye, yüz yok): 29934237, 30573891, 4153793 (pencerede insan silüeti); gündüz kurye: 7363190, 12203654, 7363198
- İş başvurusu, özgeçmiş (masada CV ve dizüstü): 4101343
- Memur, kamu personeli, ofis çalışanları (bilgisayar başında çalışan grup): 12903158 (Sercan seçti, 26 Aralık 2026)
- Cep telefonu, IMEI, telefon fiyatı, vergi (masada yan yana iki akıllı telefon, yatay; SIM yuvası gibi parça fotoğrafı koyma, telefonun kendisi görünsün, Sercan 27 Aralık 2026): 27568716, 30639093
- Söyleşi, konferans, tiyatro (boş salon, kırmızı koltuklar, insan yok; şehir manzarası yerine bu, Sercan 27 Aralık 2026): 19658083, 29858810
- Televizyon, dizi/yarışma çekimi (set, kamera ekranı): 8389883, 8799984
- Televizyon izleme (TV ekranına tutulan kumanda, yüz yok, yatay; tanım Pexels sayfasından; yayın akışı haberlerinde kamera yerine bu, Sercan 31 Aralık 2026): 7400892
- Yapay zekâ, robot (mavi zeminde robot eli): 8386440, 8386369
- Dijital mahremiyet, internet bağımlılığı, şantaj uyarısı (karanlık odada silüet, yüz belli değil; cinsellik çağrıştıran görsel ASLA kullanılmaz): 9092444, 24880319
- Uzay, bilimkurgu, gökyüzü (Samanyolu altında insan silüeti): 37682339, 20619855
- Sahte ya da kaçak içki (mantarlı, etiketsiz boş şişeler, marka yok; sayfa açıklamasından seçildi): 19342033
- Boş sınıf, okul (yeşil tahta, ahşap sıralar, yatay; Sercan seçti): 36650154
- Fizik, matematik, bilim (kara tahtada formül): 6256258, 22690751
- Engellilik, bakım (tekerlekli sandalyeyi tutan el, yüz yok): 7446613; 8415561 (tekerlekli sandalyeyi iten kişi; Sercan seçti, 25 Aralık 2026)
- Nüfus, doğum oranı, çocuk parkı (boş salıncak, insan yok; sayfa açıklamasından seçildi): 34164757, 2928186 (yakın çekim salıncak 20140927 kullanma: telefonda ne olduğu seçilmiyor)
- Doğum, bebek, aile yardımı (yalnız örgü patik, insan yok; sayfa açıklamasından seçildi): 12426614, 39462002
- Muayene, sağlık ücreti (doktor masasında stetoskop, defter ve ilaç; insan yok; tanım Pexels sayfa başlığından): 5407237
- İlaç, eczane: 37330388, 5452239, 3873149, 3873146, 7034131, 3873143
- Trafik, ulaşım (İstanbul): 8619299, 6152378, 35209816, 29421730, 12695029, 13515500, 29957531
- Polis, asayiş, operasyon: 12777394 (Türk polis aracı; adı geçen kişiye suç yükleyen haberde kullanma)
- Büyük deprem, enkaz (yalnız Türkiye'de ağır yıkım yapan deprem ya da 6 Şubat konulu haber; küçük ya da hasarsız depremde kullanma, sismograf koy; açıklamaya "Arşiv fotoğrafı" yaz): 40273787, 28041688, 15823381, 16689670

## Çalışma düzeni, son hâli (22 Aralık 2026 akşamı; görev metnindeki saat, sıklık ve sayıların yerine geçer)
Haftalık kullanım hakkı bitmesin diye çalışma sayısı azaltıldı.
- Günlük haberler günde 7 kez çalışır: 06.41, 08.41, 11.41, 14.41, 17.41, 19.41, 21.41. Her çalışmada 1-2 haber hazırla (Tık süzgeci). İlki izleyen tam saate (07.00, 09.00, 12.00, 15.00, 18.00, 20.00, 22.00), ikincisi 40 dakika sonrasına. Süzgeçten geçen konu yoksa hiç haber yazmadan bitir; bu başarısızlık sayılmaz.
- Son dakika nöbeti 07.11-23.11 arasında iki saatte bir çalışır. Son 60-90 dakikaya değil, son 2 saatin gelişmelerine bak; 07.11 çalışmasında bütün geceye bak (23.00'ten sonrası). Yeni bir şey yoksa 2-3 aramadan sonra depoyu eklemeden bitir.
- Tutumlu çalış: aynı bilgiyi yeniden arama, uzun sayfaları gereksiz açma. Günlük haber çalışmasında en çok 25, nöbette en çok 12 web çağrısı kullan. Doğrulama kuralı (en az iki kaynak) değişmez.

## Tık süzgeci (Sercan, 23 Aralık 2026: "Olsun diye haber koymayalım. Daha niş işler paylaşılabilir."; sayı ve kota veren bütün maddelerin yerine geçer)
Yazmadan önce sor: "Okur bunu telefonda görse dokunur mu, bir arkadaşına yollar mı?" Aşağıdakilerden en az BİRİ yoksa haberi yazma:
1. Okurun cebine, işine, okuluna ya da gününe doğrudan dokunuyor ve ne yapacağını söylüyor (zam, maaş, başvuru, son gün, ceza).
2. Şu anda gerçekten çok aranıyor ya da konuşuluyor (Google listesinde bugünün tarihiyle görüldü ya da büyük portalların hepsinde öne çıkmış).
3. NİŞ İŞ: başka sitede hazır bulunmayan, bizim hesabımız, karşılaştırmamız ya da derlememiz.
- YAZILMAZ: kurum bülteni ve istatistik açıklaması (örnek: "5G abone sayısı 48 milyona ulaştı"), sektör raporu, atama, protokol, ziyaret, açılış; kimsenin aramadığı yönetmelik ayrıntısı; başlığı "ne anlatıyor" diye biten yorumlar. Veri ilginçse okurun sorusuna çevrilir ("Telefonum 5G çekiyor mu, tarifem değişir mi?"); çevrilemiyorsa bırakılır.
- Günde en az bir niş iş hedefle. Örnek alınacaklar: "Yeni asgari ücretle ne alınır? 25 ürün" ve "Asgari ücretle kaç çeyrek altın alınıyordu? 1974'ten bugüne". Sıradaki konular KONULAR.md içinde "Niş işler" başlığında.

## Yayın listesi
`YAYIN.md` dosyasını GitHub kendisi üretir (takvim.py). Görevler bu dosyayı yazmaz, elle değiştirmez.

## Başlık kalıcılığı (Sercan, 23 Aralık 2026)
Rekor, sayı ya da birkaç gün içinde değişecek bilgi içeren dosya ve rehber yazılarında başlık kalıcı olsun ("Cristiano Ronaldo için 1000 gol neden bu kadar önemli?"); değişen sayı başlığa, özete ve slug alanına konmaz, metinde tarihiyle verilir. Günlük fiyat, maç sonucu ve son dakika haberleri bunun dışındadır.

## Kısaca kutusu, video özeti ve Engelsiz köşesi (Sercan, 23 Aralık 2026)
- KISACA: 700 kelimeyi aşan her yazı `<h2>Kısaca</h2><ul>...</ul>` ile BAŞLAR (metnin ilk öğesi; tema bunu kutuya çevirir). 3-4 madde, madde başına en çok 2 kısa cümle. Gündelik sözcükler, etken çatı; terim, benzetme ve iç içe cümle yok. Amaç zihinsel engelli, yaşlı ya da Türkçeyi yeni öğrenen birinin de konuyu anlaması. Akademik üslup kuralı bu kutuda GEÇMEZ, metnin geri kalanında geçer. Son dakika haberinde kutu yok.
- VİDEO ÖZETİ: Videonun hemen altına `<p><strong>Videonun yazılı özeti:</strong> ...</p>`: kim konuşuyor, ne söylüyor, ekranda ne görünüyor; 1-3 cümle, işitme engelli okur için. Yalnızca haber kaynaklarında yazan içerik; içeriği doğrulanamayan videoya özet UYDURMA, paragrafı koyma.
- ENGELSİZ: Engelli, yaşlı ve bakım veren okura gerçekten iş gördüren rehberler. Etiketlerin ilki `Engelsiz`. Haftada en çok 1-2 yazı. Kaynak Bakanlık, SGK, ÖSYM, GİB ya da Resmî Gazete; her tutarın geçerli olduğu dönem yazılır, tarih konur, tutar değişince aynı yazı güncellenir. Saygılı dil: "engelli kişi"; "özürlü", "sakat", "hasta", "engeline rağmen", acıma ve kahramanlık dili yok.
- Bakanlığın sosyal yardım hattı ALO 144'tür; ALO 183 artık Şiddetle Mücadele Hattı.

## Yurt dışındaki afet ve kazalar (Sercan, 24 Aralık 2026; KESİN)
- Türkiye'yi ilgilendirmeyen dış olay (Peru'daki toprak kayması gibi yerel sel, kaza, heyelan, yangın, küçük çatışma) GİRİLMEZ; can kaybı 50-100 olsa da girilmez.
- Yalnızca bütün dünyanın konuştuğu çok büyük afet (yüzlerce-binlerce can kaybı, büyük deprem, tsunami) ya da Türk vatandaşlarını, Türkiye'nin sınırını, yardım ekiplerini ilgilendiren olay girilir.
- Girilen dış haber SON DAKİKA OLARAK VERİLMEZ: "Son dakika" etiketi ve `sondakika` görseli yok, sıradan "dunya" haberi olarak yazılır. Son dakika yalnız Türkiye içindir.

## Görsel zevki (Sercan, 24 Aralık 2026)
- "Klas" fotoğraf: yatay, yüksek çözünürlüklü, sade kompozisyon, konusu bir bakışta seçilen, ışığı güzel. Belge gibi çekilmiş sıradan bina, rampa, tabela, köşe fotoğrafı kapağa konmaz.
- Aşırı yakın çekim de olmaz: telefonda ana sayfa kapağı kare kesiliyor, konu ortada ve bütün görünmeli.

## Girizgâh ve anlatım akışı (Sercan, 24 Aralık 2026; KESİN, bütün haberlere)
- Konuya "pat diye" girilmez. Dosya ve rehberlerde ana metin 2-3 paragraflık girizgâhla açılır: önce okurun tanıdığı bir durum ya da genel çerçeve, sonra konunun neden önemli olduğu, en son konuya geçiş ve yazının ne anlatacağı. Kısa haberde bir paragraf bağlam yeter. "Kısaca" kutusu girizgâhın yerine geçmez.
- Metin içinde soru-cevap ağzı YASAK: "Deli miydi? Hayır, değildi.", "Kusursuz muydu? Değildi.", "Evet, ama…" gibi. Bölüm, başlıktaki soruyu yanıtlayan tek sözcükle değil, konuyu kuran bir cümleyle başlar; yanıt anlatının içinde verilir.
- Ara başlık soru olabilir, ama art arda soru başlığı konmaz; bir yazıda çoğu ara başlık anlatım biçiminde olsun. Sıkça sorulan sorular bölümü bu kuralın dışındadır.
- Her bölüm bir öncekine bağlanır; paragraflar kopuk bilgi notu gibi durmaz.
- KRONOLOJİ: Kişi, tarih, olay dosyalarında anlatım zaman sırasını izler (doğum/başlangıç → gelişme → sonuç → bugün); ara başlıklara dönem yılları yazılabilir. Efsane, tartışma ve değerlendirme bölümleri hayat öyküsünden SONRA gelir. Haberlerde de olayın önü, kendisi ve sonrası karışmadan verilir.
- ÖLÇÜT: "Üniversitede bir akademisyen okurken 'Bu ne biçim cümle, bu ne biçim anlatım?' dememeli." Günlük konuşma ağzı, okura takılma ("Telefonunuzla anlatalım"), slogan gibi bitiş, eksiltili cümle yok; iddialar ölçülü ve dayanaklı yazılır. Terimler ilk geçtiği yerde sade bir cümleyle açıklanır. Örnek yazı: 2026-12-24-dosya-einstein.
- Sercan 24 Aralık 2026'da Yunanistan ilk yardım çantası haberini kaldırttı: yeniden yazılmaz, geri getirilmez. Başka ülkenin yerel kuralı ya da cezası haber yapılmaz.

## Büyük transfer haberi (Sercan, 24 Aralık 2026)
- "Basit bir transfer haberi gibi değil, dolu dolu, prestijimize yakışır": girizgâh, kronolojik kariyer, anlaşmanın resmî (KAP) ayrıntıları, takımın neden ihtiyaç duyduğu, kimlerle nasıl oynayabileceği, beklenti ve risk, ne zaman oynayabileceği, kariyer tablosu. Yorum objektif olsun, "bizim değerlendirmemiz" diye açıkça belirtilsin, söylenti ile resmî bilgi ayrılsın. Yalnız büyük isimler ve Sercan'ın seçtikleri için. Örnek: 2026-12-24-richarlison-trabzonspor.

## Gömülü video uyarısı (24 Aralık 2026)
- FIFA'nın YouTube videoları başka sitede OYNAMIYOR ("Video kullanılamıyor"); yazıya konmaz. Dünya Kupası görüntüsü taşıyan başka kanal videoları da aynı engele takılabilir, konmaz. oEmbed'in yanıt vermesi videonun sitede oynayacağını göstermez.
- Futbolda kulübün kendi kanalındaki derleme seçilir (örnek: Tottenham Hotspur STKrmBq7MTs). Taraftar kanallarının "skills" derlemeleri telifli görüntü içerdiği için konmaz.

## Kitap dosyası (Sercan, 24 Aralık 2026)
- Kitap ve film yazılarında arka kapak tanıtımının ötesinde olay açıklanmaz, son ima edilmez; fragman sürprizi bozuyorsa konmaz. YAZARIN YA DA YÖNETMENİN HAYATI BU YAZIDA ANLATILMAZ (Sercan, 27 Aralık 2026: "eseri anlatırken sahiplerinin hayatlarına girmeyelim, hayatı için kim kimdir bölümünü hazırlıyoruz"): kişi en çok bir iki cümleyle, yalnız eseri ilgilendirdiği kadar anılır ve adı Kim Kimdir yazısına bağlanır. Açılan yer esere ve ELEŞTİRMENLERE verilir: adı, yılı ve savunduğu görüşle en az 3-4 eleştirmen ya da araştırmacı, hem öven hem karşı çıkan; hepsi kaynaktan doğrulanır, cümleleri alıntılanmaz. Sürpriz bozan (spoiler) hiçbir ayrıntı verilmez; sonu ilgilendiren eleştiri, son açık edilmeden anılır. Yapı: girizgâh, eserin doğuşu ve yazılışı, tanıtımda yazan kadar konu, satış ve okur rakamları, ödüller, neden sattığı, türün insanda neye seslendiği (araştırmayla), eleştiriler, kime uygun olduğu. Örnek: 2026-12-27-kitap-suc-ve-ceza.

- Sercan 24 Aralık 2026'da elektrik haberini (sayaç, 3.000 kWh sınırı) istemedi: yeniden yazılmaz, geri getirilmez; o sormadıkça elektrik sayacı/tarifesi haberi girilmez. 27 Aralık'ta kendisi isteyince yeni haber girildi (2026-12-27-elektrik-820-lira-siniri); gelişme olursa yalnız O güncellenir, eskisi gizli kalır.
- Kavram dosyası örneği (akademik, dünya ve Türkiye verisi, eleştiriler, çözüm): 2026-12-24-dosya-prekarya.
- Konusu yakın iki haberin kapağı aynı türden olmaz (ikisi de kurye, ikisi de para gibi); yakın aralıkla giren haberlerde farklı sahne seçilir (Sercan, 24 Aralık 2026).

## Aynı görseller dönüp durmasın (Sercan, 26 Aralık 2026: "hep aynı görselleri kullanmak istemiyorum")
- Marka, şirket ya da kurum haberinde genel para fotoğrafı koymadan önce Commons'ta en az 3 ayrı arama yap: marka adı + Istanbul/Turkey, marka adı + ürün, marka adı + yıl. Bulunan şube, ürün ya da bina fotoğrafı önce gelir.
- Son 7 günde başka haberde kullanılmış görsel (pexels numarası ya da dosya) yeniden kullanılmaz; göndermeden önce haberler/ klasöründe ara. Altın haberinin sabit görseli bunun dışındadır.
- REKLAM GİBİ DURAN GÖRSEL YOK (Sercan, 27 Aralık 2026: "reklam anlaşılabilecek görseller seçmeyelim"): Birden çok banka, marka ya da şirketi anlatan veya karşılaştıran haberde tek birinin adı, logosu, şubesi, bankamatiği ya da ürünü görünen fotoğraf kapak olmaz; markasız, tarafsız görsel seçilir (banka haberinde ör. pexels 20374573). Haber doğrudan tek bir kurum ya da marka hakkındaysa o kurumun fotoğrafı kullanılabilir, ama tanıtım afişi gibi durmamalı. Bu madde, yukarıdaki marka fotoğrafı arama maddesinden önce gelir.
- Sercan 26 Aralık 2026'da Didim'deki yavru Akdeniz foku haberini istemedi (videosu konamadığı için): yeniden yazılmaz, o istemeden geri getirilmez.

## İzlenen haberler (26 Aralık 2026, okur verisi)
Okuru en çok getiren, gelişen haberler burada durur. Günlük haber çalışmalarından günün ilki ve son dakika nöbeti bunları web aramasıyla kontrol eder. Gelişme varsa AYNI dosya, aynı slug güncellenir (yeni haber açılmaz): Kısaca kutusu, giriş ve ilgili bölüm yenilenir, "Son kontrol" satırına gün ve saat yazılır. Gelişme yoksa hiçbir şey değiştirilmez, tarih de yenilenmez.
- 13. Yargı Paketi (2026-12-26-13-yargi-paketi-son-durum): teklif TBMM Başkanlığı'na verilince ya da madde metni açıklanınca hemen. Af ve infaz konusunda resmî metin olmadan umut veren cümle kurulmaz.
Okurun ilgi gösterdiği türler: cebini ve hakkını doğrudan ilgilendiren kararlar (yargı, nafaka, asgari ücret, kredi kartı, kimlik ve ehliyet, burs) ile dosyalar. Eşit değerde iki konu varsa bunlar seçilir.

- KİM KİMDİR UZUNLUĞU (Sercan, 27 Aralık 2026): çok tanınan kişilerin yazısı 800-1.400 kelime olur (künye tablosu ya da dönüm noktaları tablosu, dönem dönem hayat, eserler/işler, tartışmalar, etkisi). Az tanınanlar 450-700 kelime kalabilir; doğrulanamayan bilgiyle uzatılmaz.
- SEO: her haberde en az 1 site içi bağlantı (ilgili haber gerçekten varsa); başlıkta aranan ad başta; aynı başlık iki haberde kullanılmaz.
- KULLANILMAZ: Ogeday Girişken'in Wikimedia'daki yeşil tişörtlü fotoğrafı (televizyon yayınından alınmış kare; yükleyenin verdiği lisans geçerli sayılmaz). Televizyon görüntüsü yerine kanalın resmî YouTube videosu gömülür.

## Her sabah 09.30 piyasa haberi (Sercan'ın isteği, 28 Aralık 2026)
- Her gün tek haber: altın, gümüş, platin, paladyum, dolar, euro, sterlin, frank aynı sayfada. Örnek: haberler/2026-12-28-piyasa-sabah.json. Ayrı görev yazar; diğer görevler aynı gün genel "altın/döviz bugün kaç TL" haberi yazmaz.
- ID: YYYY-AA-GG-piyasa-sabah. Slug: altin-gumus-dolar-euro-fiyatlari-GG-ay-YYYY. Başlıkta "altın" ve tarih bulunur.
- Her tablo TEK kaynaktan alınır (alış ve satış karışmaz). Platin, paladyum ve gümüşün gramı ons fiyatından hesaplanır: ons x dolar satış / 31,1035; hesap kodla yapılır ve metinde söylenir.
- Karşılaştırma tablosu bizim önceki günkü piyasa haberimizin rakamlarıyla yapılır. Son bölüm o günün gerçek nedenini anlatır; önceki günün cümleleri tekrarlanmaz.


### Yazı içi fotoğraf
Yalnız Sercan’ın gönderdiği ve istediği fotoğraflar `gorseller/` klasöründen `<figure><img … /><figcaption>` ile konur; zamanlanmış görevler kendiliğinden eklemez.
Yabancı maç yayıncısı kanallarının (ESPN, beIN Asia vb.) videoları Türkiye'de açılmaz, KONMAZ; Türkiye'deki resmî kanal seçilir (A Spor, TRT Spor, beIN SPORTS Türkiye).

## Saat başı trend görevi (Sercan, 29 Aralık 2026)
- GÜNCEL HALİ (Sercan onayladı, 29 Aralık 2026 akşamı, kullanımı azaltmak için): görev iki saatte bir çalışır (06.57-22.57, günde 9 kez) ve son dakika taramasını da yapar; ayrı son dakika nöbeti kapatıldı. Aşağıdaki saat bilgisi eskidir, öteki kurallar geçerli.
- Her gün 07.00-23.00 arası saat başı ayrı bir görev Google Trends listesine bakar ve yükselen konudan en çok 1-2 haber girer. Bu görev https://trends.google.com/trending/rss?geo=TR adresini BİR KEZ deneyebilir ("İzin isteyen sayfalar" bölümündeki yasağın tek istisnası); açılmazsa web aramasıyla sürdürür.
- Çift haber olmasın: bütün görevler göndermeden hemen önce `git pull --rebase` yapar, aynı kişi, olay ya da karar başka slug'la yazılmışsa kendi haberini göndermez, var olanı günceller.

## Siyaset haberleri (Sercan, 29 Aralık 2026: "Politika çok takip edilen bir kategori, siyasi partilerle ilgili haberlere de öncelik ver")
- KESİN KURAL (Sercan: "Bu dediğimi unutma, her gün en az ama en az 1 tane, en çok 5 tane"): `kategori: politika` olan haber her gün en az 1, en çok 5. Bütün görevlerin toplamı sayılır; yazmadan önce bugünkü sayıya bak. 5 olduysa yenisi yazılmaz (var olan güncellenir). 13.41 çalışmasında hâlâ 0 ise iki haberden biri mutlaka politikadır; 20.41 çalışması günün son güvencesidir, 0 ise politika haberi yazılmadan bitmez.
- Konu seçerken siyaset öncelikli. Her çalışmada "siyaset son dakika", "Meclis" ve parti adlarıyla en az bir arama yapılır; bugün hiç politika haberi girilmemişse iki haberden biri politikadan seçilir. Değer testi yine geçerli, zayıf haberle sayı doldurulmaz.
- Konular: Meclis gündemi ve teklifler, parti kurulu ve grup toplantıları, liderlerin açıklamaları, kurultay, aday ve ittifak haberleri, katılım ve istifalar, seçim takvimi, anketler, yerel yönetimler.
- DENGE: Bir partiye ya da iktidar-muhalefet tarafına yığılma olmaz. Yazmadan önce son 3 günün politika haberlerine bak, az yer alan partinin gelişmesine öncelik ver. Aynı ölçü herkese: başlıkta ve metinde övme, küçümseme, alay, yorum yok. "Çöktü", "ağır tokat", "rest çekti" gibi taraflı fiil kullanılmaz.
- Bir lider başka bir partiyi eleştiriyorsa karşı tarafın yanıtı da verilir; yanıt yoksa "haberin hazırlandığı saate kadar açıklama yapılmadı" ancak gerçekten arandıysa yazılır. Söz, asıl konuşmanın metninden ya da en az iki farklı çizgideki kaynaktan doğrulanır; iktidara ve muhalefete yakın yayınlar birlikte okunur.
- Parti adları partinin kullandığı biçimde yazılır: AK Parti, CHP (genel başkanı Kemal Kılıçdaroğlu), Yeni Parti (genel başkanı Özgür Özel, 24 Temmuz 2026'dan beri), DEM Parti, MHP, İYİ Parti. Unvanı yazmadan önce güncelliğini aramayla doğrula.
- Kulis bilgisi ve isimsiz kaynağa dayanan iddia haber yapılmaz. Soruşturma ve dava haberinde masumiyet karinesi ve "Onay kuralının güncel hali" geçerli.
- Anket haberinde şirket, saha tarihi, örneklem, yöntem ve kararsızların nasıl dağıtıldığı yazılır; açıklanmayan bilgi "açıklanmadı" diye belirtilir. Ay içinde yeni anket çıkarsa yeni haber açma, 2026-12-29-secim-anketleri-aralik-2026 haberini güncelle; ocakta aynı düzende yeni bir tablo haberi aç.
- Görsel: TBMM, parti genel merkezi, kürsü ya da sandık. Tek partiyi öne çıkaran görsel, birden çok partiyi anlatan haberde kullanılmaz.

## Görsel seçimi Sercan'a sorulmaz (Sercan, 29 Aralık 2026: "Görselleri sen koy, beğenmediğimi söylerim, ben atarım sana")
- Her haber görseliyle yayınlanır; "hangisini koyayım" diye sorulmaz, seçenek gönderilip beklenmez. Lisansı serbest, konuya en uygun görsel seçilir ve konur.
- Sercan beğenmezse söyler ya da kendi fotoğrafını gönderir; gönderdiği fotoğraf kapağa hemen konur (`yenile: true`).
- TEKRAR YOK (Sercan, 29 Aralık 2026: "Altın ve zor bulunan kişi görselleri hariç, diğer görselleri her zaman değiştir"): Son 30 günde başka haberde yazılmış hiçbir görsel (dosya, pexels_id; yedek adaylar dâhil) yeni haberde kullanılmaz, ekle.py reddeder. Aynı konunun ikinci haberinde bile yeni görsel aranır: farklı açı, farklı nesne, farklı bina. Listede kullanılmamış numara kalmadıysa web aramasında pexels.com/photo sayfasının başlığını okuyup konuya uyan, insan yüzü ve marka görünmeyen yeni numarayı bu listeye tanımıyla ekle, sonra kullan (bu, KURALLAR.md'yi değiştirmeme kuralının istisnasıdır). İSTİSNALAR: `ceyrek-altin.jpg` ve Kim Kimdir'deki kişi fotoğrafları. Gerçekten başka uygun görsel bulunamazsa `"tekrar": "zorunlu"` yazılır; bu son çaredir, aynı gün iki haberde asla kullanılmaz.

## Kişi haberinde kapak (Sercan'ın onayı, 29 Aralık 2026; görev metinlerindeki "tanınmış kişilerin fotoğrafını kullanma" cümlesinin bu haberler için YERİNE GEÇER)
- Haber tek bir sporcu ya da sanatçıyı anlatıyorsa (transfer, ödül, konser, film gibi) kapakta stadyum, bina ya da manzara değil, kişinin kendi serbest lisanslı fotoğrafı olur. Yol, KONULAR.md'deki "KAPAKTA KİŞİNİN KENDİSİ" ile aynıdır: `foto-istek.json`, fotoğrafı açıp bakma, künyeyi kunye.json'dan yazma.
- KAPSAM DIŞI: suçlama, dava, soruşturma, kaza, ölüm haberleri ile özel kişiler ve çocuklar. Bunlarda kişinin fotoğrafı konmaz.
- Lisansı sistemin kabul etmediği fotoğraf Sercan'a sorulmadan kullanılmaz; kisi_foto.py içindeki ONAYLI listesine zamanlanmış görevler ekleme yapmaz.
- Serbest fotoğraf bulunamazsa ya da 5 dakikada gelmezse haber bekletilmez: kulüp ya da mesleğiyle ilgili görselle yayınlanır, son mesajda Sercan'dan fotoğraf istenir.
- Hazır: kenan-yildiz.jpg (Kenan Yıldız haberleri; künye: "Fotoğraf: mlsz.hu – Macaristan Futbol Federasyonu, düzenleyen: Danyele / Wikimedia Commons (netleştirildi, kenarlara bulanık fon eklendi)."), ahmet-hamdi-tanpinar.jpg (künye: "Fotoğraf: TBMM / Wikimedia Commons, kamu malı (kenarlara bulanık fon eklendi).").

## Şu an geçerli çalışma düzeni (Sercan onayladı, 29 Aralık 2026 akşamı; amaç haftalık kullanım hakkının yetmesi)
- Açık görevler: trend ve son dakika (iki saatte bir, 06.57-22.57), günlük haberler (06.41, 09.41, 13.41, 17.41, 20.41), sabah piyasa (09.04), kült film (10.18, günde en çok 2 kişi sayfası), kitap (14.14), dosya (salı ve cuma 16.18), hesaplama araçları (yılda dört gün).
- Kapalı görevler: ayrı son dakika nöbeti; X için günlük kart ve metin (Sercan: "Post üretimini durdur, ben hallederim"). Sercan istemeden sosyal medya görseli ya da kartı üretilmez.
- Trend ve günlük haberler daha hafif modelle (Sonnet) çalışır. Dil bozulursa Sercan'a söylenip geri alınır.
- Hedef: 5 Ocak 02.00'ye kadar günde en çok yüzde 12 haftalık kullanım. Yeni sohbette de tutumlu çalışılır: az arama, kısa yanıt, gereksiz canlı site kontrolü yok.
- Bekleyen işler: Sercan genclik-tema-1.2.9'u kurunca canlı kontrol; PHP yükseltmesi "yapıldı" denince kontrol; piyasalar sayfası önerisine yanıt; Search Console'dan Performans ve Sayfalar ekranları.
