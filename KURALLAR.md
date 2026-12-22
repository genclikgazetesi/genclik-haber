# Yayın kuralları

## Haber nasıl eklenir
1. `haberler/ID.json` dosyasını yaz. ID: `YYYY-AA-GG-kisa-ad` (küçük harf, rakam, tire).
2. `python3 ekle.py ID` çalıştır. Dosyayı denetler ve `liste.json` sonuna ekler. Aynı ID ile yeniden çalıştırmak sürümü artırır, yani sitedeki haberi günceller.
3. `git pull --rebase` sonrası `main` dalına gönder. Site 10 dakikada bir bakar.

## Alanlar
`baslik` (en çok 70 karakter), `slug`, `ozet` (100-155 karakter), `kategori` (gundem, politika, ekonomi, dunya, spor, magazin, teknoloji, saglik, yasam, egitim, kultur-sanat, otomotiv, yerel), `etiketler` (2-4; son dakika haberinde "Son dakika"), `icerik` (HTML: p, h2, ul, ol, table, strong), isteğe bağlı `tarih` ("YYYY-AA-GGTSS:DD", Türkiye saati, ileri saatte yayın), isteğe bağlı `onay: true` (sahibin onayını bekler), `gorsel` {`dosya`: Wikimedia Commons'taki tam dosya adlarından 3-6 aday (liste), `alt`, `aciklama`}. Site lisansı açık, yatay ve en az 1000 piksel olan ilk adayı kullanır; künye ve lisansı kendisi yazar. Hiçbiri uymazsa haber yayınlanmaz, onay bekler. Dosya adlarını yalnızca arama sonuçlarından (commons.wikimedia.org) aynen al, uydurma. Bütün adaylar aynı konuyu göstermeli.
Fragman: `[gg_video id="YOUTUBE_ID" baslik="Başlık"]` (yalnızca yapımcının resmî kanalı).

## Yazım
- Her olgu, sayfası açılmış en az iki kaynaktan ya da resmî açıklamadan doğrulanır. Çelişen bilgi kesinmiş gibi yazılmaz.
- Metin tamamen özgün, 350-600 kelime, 3-6 ara başlıklı; okura iş gören bilgi (tablo, tarih, adım) içerir. Dolgu cümle yok.
- Dış haber sitesine bağlantı verilmez; bilginin asıl sahibi metinde anılır ("AFAD'a göre").
- Aynı konu ikinci kez yazılmaz; gelişme varsa mevcut haber güncellenir.
- Görsel: konuyla ilgili yer, nesne, bina fotoğrafı. Tanınmış ya da özel kişilerin fotoğrafı kullanılmaz. Arşiv ya da temsilî ise açıklamada yazılır. Yazılı kart yapılmaz.
- Görsel güncel görünmeli: son 5-6 yılda çekilmiş, net, renkli, yüksek çözünürlüklü fotoğraf seç. Aramaya yıl ekle (2022, 2023, 2024, 2025, 2026) ve adında yeni tarih geçen dosyaları adayların başına koy. Adından ya da açıklamasından eski olduğu anlaşılan (siyah beyaz, 2015 öncesi, taranmış, kartpostal) dosyaları kullanma; istisna yalnızca tarih konulu haberlerdir. Tarihi belirsiz dosyayı ancak daha iyisi yoksa en sona yaz.

## `onay: true` zorunlu olanlar
Bir kişiyi ya da kurumu suçlayan veya suçla ilişkilendiren haber, siyasi tartışma, can kaybı sayısı çelişen olay, çocukların mağdur olduğu olay, tek kaynaklı iddia. İntihar haberi yazılmaz.

## Gelişen olaylar (her çalışmada ilk iş)
Son 48 saatin "Son dakika" haberlerini yeniden ara. Sitedeki sayı ya da bilgi eskidiyse önce onu güncelle: haber depodaysa aynı ID ile, ESKI-HABERLER.md'deyse yeni ID ile son durum haberi yaz. Yeni haber yazmak bundan sonra gelir.
