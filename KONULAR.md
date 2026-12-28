# Kalıcı yazı sırası

Google Türkiye 2026 listesinden. Yazılmış olanı (haberler/ klasöründe) atla, yukarıdan aşağı ilerle.

## Kim kimdir: FİLMLE AYNI ANDA (Sercan, 27 Aralık 2026: "Yeni filmle birlikte aynı anda başrolü, yönetmeni, senaristi, senin belirlediğin kişilerin de sayfalarını oluştur ki incelemeye bakanlar gezerken kim kimdir sayfasına da geçsin")
- Her yeni kült filmle birlikte o filmin KİŞİLERİ de yazılır: önce yönetmen ve başrol, sonra senarist ya da uyarlanan eserin yazarı, varsa filmi film yapan başka biri (görüntü yönetmeni, besteci). Film başına 2-4 kişi. BAŞROLLER ATLANMAZ: filmin iki (ya da daha çok) başrolü varsa HEPSİNİN sayfası filmle aynı anda açılır, 4 sınırı başroller için aşılabilir (Sercan, 27 Aralık 2026: "ikisi de başrol, aksatma başrolleri"). Bilgi yetersizliği yüzünden yazılamayan başrol raporda söylenir. Yönetmen ile senarist aynı kişiyse tek yazı.
- Hakkında en az 600 kelimelik, iki kaynaktan doğrulanmış bilgi bulunmayan kişi YAZILMAZ, sayı doldurulmaz. Yazılar aynı kalıptan çıkmış gibi olmaz: girizgâh, ara başlıklar ve sıra kişiye göre değişir; film yazısındaki cümleler tekrarlanmaz.
- `tarih`: kişiler 12.50, film 13.00. Böylece film açıldığında bağlantıların hepsi çalışır. Hepsi aynı commit'te gönderilir.
- Film yazısında her kişinin adının geçtiği İLK yer ve künye tablosundaki adı kendi yazısına bağlanır; kişi yazısından da filme ve filmin öbür kişilerinden en az birine bağlantı verilir. Daha önce yazılmış kişi yeniden yazılmaz, eski yazısına bağlanır.
- ESKİ FİLMLERDEN KALANLAR: aşağıdaki sıradan günde 1 kişi, 17.00'de; o gün filmin kişileri 4 ise atlanır. Yalnız 10.18 film görevi yazar, 16.18 dosya görevi bu listeden isim YAZMAZ.
Sıradaki isimler: Metin Erksan (Susuz Yaz); Henry Fonda (12 Kızgın Adam); Sidney Lumet (12 Kızgın Adam); Vittorio De Sica (Bisiklet Hırsızları); Abbas Kiyarüstemi (Kirazın Tadı); Yasujiro Ozu (Tokyo Hikâyesi); Setsuko Hara (Tokyo Hikâyesi)
YAZILANLAR: Turabi Çamkıran (turabi-camkiran-kimdir-survivor-sampiyonluklari-kariyeri), Ogeday Girişken (ogeday-girisken-kimdir-kurek-survivor-dizileri), Acun Ilıcalı (acun-ilicali-kimdir-hayati-kariyeri-hull-city), Celâl Şengör (celal-sengor-kimdir-hayati-calismalari-kitaplari), Dostoyevski (dostoyevski-kimdir-hayati-romanlari), Erol Taş (erol-tas-kimdir-hayati-filmleri-odulleri), Emily Brontë (emily-bronte-kimdir-hayati-ugultulu-tepeler), Orhan Pamuk (orhan-pamuk-kimdir-hayati-romanlari-nobel), Magnus Carlsen (magnus-carlsen-kimdir-sampiyonluklari-rekorlari), Ferhan Şensoy (ferhan-sensoy-kimdir-oyunlari-ferhangi-seyler-kavuk), Sabahattin Ali (sabahattin-ali-kimdir-hayati-eserleri-olumu), Türkan Şoray (turkan-soray-kimdir-hayati-filmleri-kanunlari), Albert Einstein, Elon Musk, Michael Jordan, Spinoza (27 Aralık taşındı), Hülya Koçyiğit (hulya-kocyigit-kimdir-hayati-filmleri-odulleri), Şevket Çoruh (sevket-coruh-kimdir-kavuk-asgari-ucret-sozleri), Kadir İnanır, İlber Ortaylı, Cahit Arf, Ingmar Bergman (ingmar-bergman-kimdir-hayati-filmleri-tiyatrosu), Max von Sydow (max-von-sydow-kimdir-hayati-filmleri-rolleri), Gunnar Björnstrand (gunnar-bjornstrand-kimdir-hayati-bergman-filmleri), Bibi Andersson (bibi-andersson-kimdir-hayati-filmleri-odulleri), Albert Camus (albert-camus-kimdir-hayati-eserleri-nobel)
- Yazılan kişi, YAZILANLAR satırına slug'ıyla eklenir (sıradaysa oradan silinir). Kült film kişileri dışındaki ünlülerde ismi Sercan seçer. Futbolcu, teknik direktör, kulüp yöneticisi yazılmaz.
- Biçim: `kategori` "kultur-sanat", etiketlerin İLKİ "Kimdir" (site yazıyı Kim Kimdir bölümüne kendisi koyar). Başlık "Ad Soyad kimdir? ..." Örnek: 2026-12-27-hulya-kocyigit-kimdir.
- Eski filmin kişisi yazılınca, o film yazısı aynı ID ile güncellenip adın geçtiği ilk yere bağlantı konur. Yazısı olmayan isme bağlantı konmaz.
- HABER AYRI, TANITIM AYRI (Sercan, 27 Aralık 2026): ünlünün bir sözü ya da gelişmesi kendi haberidir, başlığı "kimdir" kalıbıyla kurulmaz; haberde adı geçen yer, varsa kim kimdir yazısına bağlanır. Örnek: 2026-12-27-sevket-coruh-asgari-ucret.

## Kült sinema (dizi rehberinin YERİNE; Sercan, 23 Aralık 2026: "Dizi önerisi sitenin klaslığını bozuyor, dünya sinemasının kült filmlerine yer verelim")
Dizi rehberi, bölüm özeti, fragman ve yeni bölüm haberi YAZILMAZ. Sırayla her ülkeden bir film; aynı ülke üst üste gelmez:
- YAZILANLAR (yazılan film buraya taşınır, ikinci kez yazılmaz): Kirazın Tadı (İran, 24 Aralık), Bisiklet Hırsızları (İtalya, 25 Aralık), Tokyo Hikâyesi (Japonya, 26 Aralık), 12 Kızgın Adam (ABD, 26 Aralık; Sercan'ın ek isteği), Susuz Yaz (Türkiye, 27 Aralık), Yedinci Mühür (İsveç, 28 Aralık)
- İran: Yakın Plan; Cennetin Çocukları; Arkadaşımın Evi Nerede; Bir Ayrılık
- Japonya: Yedi Samuray; Raşomon; Harakiri; Yaşamak (1952)
- Türkiye: Sevmek Zamanı; Umut; Selvi Boylum Al Yazmalım; Yol; Anayurt Oteli; Muhsin Bey; Masumiyet (1997)
- Güney Kore: Cinayet Günlüğü; İlkbahar, Yaz, Sonbahar, Kış... ve İlkbahar; Hizmetçi (1960); İhtiyar Delikanlı; Parazit
- Afganistan: Osama (2003); Sabır Taşı (2012)
- Hollywood: Yurttaş Kane; Taksi Şoförü; Baba; Bıçak Sırtı (1982)
- Sercan 25 Aralık 2026'da her gün bir film isteyince eklenen ülkeler: İtalya: Sonsuz Sokaklar; Cinema Paradiso. Fransa: 400 Darbe; Bir İdam Mahkûmu Kaçtı. İsveç: Yaban Çilekleri. Rusya/SSCB: Leylekler Uçarken; Ayna. Hindistan: Pather Panchali. Almanya: M (1931); Metropolis. İspanya: Arı Kovanının Ruhu. Polonya: Küller ve Elmaslar. Brezilya: Merkez İstasyonu. Senegal: Touki Bouki. Liste biterse aynı ölçüde yenisi seçilir.

## Dosya (düşündüren, tartışma açan, iki tarafı da anlatan yazılar)
Yapay zekâ işimizi elimizden alacak mı; Üniversite diploması hâlâ değerli mi; Gençler neden evlenmiyor; Sosyal medya yaş sınırı doğru mu; Ev almak neden hayal oldu; Beyin göçü: gidenler ve kalanlar; Dört günlük çalışma haftası; Nükleer enerji: gerekli mi, riskli mi; Vatandaşlık maaşı işe yarar mı; Tüketim çılgınlığı: ihtiyaç mı, alışkanlık mı

## Niş işler (hesap ve karşılaştırma; günlük haber çalışmaları yazar, yazılanı bu listeden siler)
Her birinde rakamlar en az iki kaynaktan doğrulanır, hesap kodla yapılır, yöntem yazının sonunda açıklanır, telefona sığan tablo konur. Siyasi dönem karşılaştırmasında taraf tutulmaz. Güvenilir veri yoksa konu atlanır.
Bir depo benzin asgari ücretin kaçta kaçıydı, 2002'den bugüne; Düğün 2027'de kaça mal olur, kalem kalem; Üniversiteyi başka şehirde okumanın aylık maliyeti; Kaç asgari ücretle sıfır otomobil alınıyordu; Asgari ücretle kaç simit, kaç ekmek alınıyordu; KYK bursuyla bir ay geçer mi; İlk eve çıkmanın maliyeti: depozito, eşya, abonelik; Ehliyet almak 2027'de toplam kaç lira; Askerliği bedelli yapmak kaç maaş; Bir bebeğin ilk yılı kaça mal olur; Hangi meslek kaç asgari ücret kazanıyor; Yılbaşı sofrası geçen yıla göre ne kadar zamlandı

## Kim kimdir kuralları
- Doğrulanmış kamusal bilgi: doğum, eğitim, kariyer, eserler, ödüller, güncel durum. Kısa bilgi tablosu ve kariyer çizelgesi olsun.
- Söylenti, aşk hayatı dedikodusu, servet tahmini, sağlık bilgisi, ev adresi, çocukların adı yazılmaz. Ölüm nedeni yalnızca aile ya da resmî açıklama varsa bir cümleyle; intihar ya da şüpheli ölümde neden yazılmaz.
- Hakkında dava, suçlama ya da soruşturma bulunan kişide bu konuya girilecekse `onay: true`. Siyasetçilerde övgü ve yergi yok; tarafsız biyografi doğrudan yayınlanır.
- KAPAKTA İLK ÖNCELİK KİŞİNİN KENDİ TELİFSİZ FOTOĞRAFI (Sercan, 28 Aralık 2026): Her kişi için Commons'ta adıyla en az 2 arama yapılır (ad + File, ad + yıl/Anefo/festival), lisansı sayfasından okunur. Çalışma fotoğrafı kendisi koymaz: Commons bağlantısını, lisansını ve boyutunu son mesajda "Kapak adayı" diye verir, Sercan gönderince `yerel` ile konur; o zamana kadar mesleği anlatan görsel durur. Bulunamayan kişi son mesajda açıkça söylenir.
- Okur kişiyi VİDEODA da görür: her kişi yazısında ilk paragraftan sonra resmî kanaldan bir video zorunlu olarak aranır (KURALLAR.md, Haberde video). Öncelik: kulübü, plak şirketi, dizi ya da film yapımcısı, TRT Arşiv, TRT 2, 32.Gün, AA. Başlığı kişinin adıyla başlasın.
- Kapak görseli ilk bakışta mesleğini anlatmalı: tarihçi için eski kitaplar, futbolcu için kulübünün stadyumu ya da sahası, müzisyen için sahne ve enstrüman, oyuncu için film seti ya da kamera, siyasetçi için görev yaptığı bina. Açıklaması uzun uzun anlatılmadan bağı anlaşılmayan yer fotoğrafı (saray, şehir manzarası) seçme.

## Kült sinema kuralları
- HER GÜN 1 film, saat 13.00'te yayında (Sercan, 25 Aralık 2026: "O format çok iyi, her gün saat 13.00'te bir tane gir"). 10.18 çalışması hazırlar, `tarih` alanına o günün 13.00'ünü yazar. Dosya günleri de dahil, atlanmaz. 900-1.300 kelime, web çağrısı 15. Biçim örneği: 2026-12-24-kirazin-tadi-kult-sinema.
- YÖNETMENİN VE OYUNCUNUN HAYATI film yazısında anlatılmaz, kendi Kim Kimdir yazısına bırakılır; filmde en çok bir iki cümle ve bağlantı olur. Yerine eleştirmenlerin görüşü genişletilir: adı ve yılıyla en az 3-4 eleştirmen, öven de karşı çıkan da (Sercan, 27 Aralık 2026).
- Tanıtım değil, deneme: film neyi anlatıyor, neden kült oldu, çekildiği ülke ve dönem filme nasıl sızdı, yönetmen neyi farklı yaptı, bugün neden izlenmeli. Tek bir sahne ya da tercih üzerinden derine in; "başyapıt", "mutlaka izleyin" gibi boş övgü yok.
- Künye tablosu: yönetmen, yıl, ülke, süre, oyuncular, ödüller. Yıl, ödül ve süre en az iki kaynaktan doğrulanır. Yapım öyküsü ve sansür bilgisi kaynakta yoksa yazılmaz.
- Finali açık eden bölümün önünde uyarı olur. Diyalogdan alıntı yapılmaz, kendi cümlenle anlatılır. Yasa dışı izleme sitesi anılmaz; hangi platformda olduğu yalnızca doğrulanırsa yazılır.
- FİLM VE KİTAP GÖRSELİ (Sercan, 25 Aralık 2026: "Koyabileceklerimizi koyalım, telifsiz olanları"): Her yazıda iki şey aranır. (1) Resmî fragman ya da klip: yapımcının, dağıtımcının, yayınevinin, festivalin ya da film arşivinin kendi YouTube kanalı; ilk iki paragraftan sonra konur, sonu açık ediyorsa konmaz, bulunamazsa zorlanmaz. (2) KAPAKTA ÖNCELİK BUDUR (Sercan: "Kullanabileceklerimizi, hukuki sıkıntı yaratmayacak olanları iyi araştır, önceliğimiz onlar olsun"): Yer ya da eşya fotoğrafına geçmeden önce filmin ve kitabın kendi görseli en az 2 ayrı aramayla (özgün adı + yıl, yönetmen/yazar adı, "poster", "cover", "first edition"; commons.wikimedia.org) aranır. Telif süresi dolmuş sahne fotoğrafı, afiş ya da kitap kapağı: Commons sayfasında kamu malı (public domain) ibaresi arama sonucunda açıkça görülmeli. İnsansız olan (mekân, eşya, yalnız yazı) kapağa doğrudan konur. Oyuncu ya da tanınmış kişi görünen fotoğraf KENDİLİĞİNDEN KONMAZ: Commons bağlantısı çalışmanın son mesajında "Kapak adayı" diye Sercan'a verilir, o gönderince `yerel` ile konur. Lisansı belirsiz görsel, adil kullanım (fair use) görseli ve izinsiz afiş/kitap kapağı konmaz. Yayınevine ya da dağıtımcıya izin e-postası yazılması önerilmez, Sercan istemiyor.
- Yukarıdaki koşullara uymayan afiş, film karesi ve oyuncu fotoğrafı KONMAZ (telif). Kapak: filmin geçtiği yer, eski sinema salonu, film makinesi ya da kamera (Commons, lisansı uygun). Video yalnızca yapımcının, dağıtımcının, festivalin ya da TRT 2'nin resmî kanalından.
- Etiket: `Kült sinema` + film + yönetmen + ülke. Kategori `kultur-sanat`. Başlık filmin adıyla başlar ("Kirazın Tadı: Kiyarüstemi'nin yolda kurduğu soru" gibi).

## Dosya kuralları (22 Aralık 2026, Sercan'ın isteği: akademik düzey)
Okur akademisyen, araştırmacı ve üniversite öğrencisidir. Yazı gazetenin prestijini taşımalı, karşı yazı yazdıracak kadar iddialı olmalı. Örnek: 2026-12-22-dosya-kapitalizm-tartismasi. Ortaokul-lise düzeyinde tanım, madde madde "savunanlar/karşı çıkanlar" özeti yazma.
- Uzunluk: kaynakça hariç 1.800-2.800 kelime. Dosya günü yalnızca dosya yazılır, ikinci yazı yazılmaz; web çağrısı sınırı 60'tır.
- Açık ve tartışılabilir bir tez kur. Literatürü kronoloji olarak değil, birbirine verdiği yanıtlarla anlat. Karşıt görüşleri en güçlü biçimleriyle ver. Güncel Türkiye verisini kendin yorumla (basit hesap yap, hesabı kontrol et), ölçüm sorunlarını söyle. Sonda "Bu tez nasıl çürütülür?" bölümü ve karşı yazı çağrısı olsun.
- Parti, siyasetçi ya da güncel siyasi kampanya lehine ya da aleyhine tez kurulmaz.
- En az 8 akademik kaynak: sayfası açılıp doğrulanmış makale, rapor ya da herkesçe bilinen temel eser. Rakam, bulgu, yıl ve dergi yalnızca açılan sayfadan alınır. Hakemsiz çalışmanın hakemsiz olduğu, bulgunun nedensel olup olmadığı yazılır. Uydurma kaynak, sayfa numarası ya da alıntı kesinlikle yasak. Doğrudan alıntı yerine kendi cümlenle aktar.
- Sonda bağlantısız `<h2>Kaynakça</h2>` listesi. Metin içinde (Yazar, yıl).
- Dil: berrak ve ölçülü akademik Türkçe. Terim ilk geçtiği yerde tek cümleyle açıklanır.
- Başlık "Dosya:" ile başlar, `Dosya` etiketi konur, onaysız yayınlanır.

- Dinçer Azaphan haberi Sercan’ın isteğiyle 22 Aralık’ta kaldırıldı; yeniden yazılmasın.

## Engelsiz köşesi (etiket: Engelsiz; kurallar KURALLAR.md sonunda)
- YAYINDA: engelli aylığı ve evde bakım yardımı (2026-12-23-engelli-ayligi-evde-bakim). OCAK BAŞINDA yeni memur katsayısı açıklanınca tutarları AYNI dosyada güncelle.
- Sırada: EKPSS 2027 takvimi ve başvuru; engelliler için ÖTV'siz araç ve 2027 üst sınırı; ücretsiz ve indirimli ulaşım (şehir içi, TCDD, uçak); engelli sağlık kurulu raporu ve ÇÖZGER nasıl alınır, itiraz; engelliler için erken emeklilik ve gelir vergisi indirimi; engelli öğrenciye taşıma, burs ve sınav hakları.

## Her gün bir kitap (Sercan, 25 Aralık 2026: "14.45'te her gün kitap gir")
- Her gün 1 kitap yazısı, saat 14.45'te yayında. 14.14 çalışması hazırlar. 1.000-1.400 kelime. Örnek: 2026-12-27-kitap-suc-ve-ceza. YAZARIN HAYATI kitap yazısında anlatılmaz; yazarın kendi Kim Kimdir yazısı KİTAPLA AYNI ANDA açılır (`tarih` 14.35; 550-900 kelime, ilk etiket "Kimdir"; örnek: 2026-12-27-dostoyevski-kimdir) ve iki yazı birbirine bağlanır. Yazar daha önce yazılmışsa eski yazıya bağlanır. KURALLAR.md'deki "Kitap dosyası" ve yukarıdaki "FİLM VE KİTAP GÖRSELİ" kuralları geçerlidir; son açıklanmaz, kitaptan alıntı yapılmaz.
- Sercan'ın istediği kitaplar (önce bunlar): (şu an yok)
- YAZILANLAR (ikinci kez yazılmaz): Project Hail Mary (24 Aralık), Uğultulu Tepeler (İngiltere, 25 Aralık), Kürk Mantolu Madonna (Türkiye, 26 Aralık), Suç ve Ceza (Rusya, 27 Aralık), Yabancı (Fransa, 28 Aralık)
- Sıra (aynı ülke üst üste gelmez): Saatleri Ayarlama Enstitüsü; Dönüşüm; Yüzyıllık Yalnızlık; İnce Memed; 1984; Körlük; Tutunamayanlar; Satranç; Fareler ve İnsanlar; Aylak Adam; Don Kişot; Madame Bovary; Huzur; Bülbülü Öldürmek; Anna Karenina; Çalıkuşu; Gurur ve Önyargı. Liste biterse aynı ölçüde yenisi seçilir.
