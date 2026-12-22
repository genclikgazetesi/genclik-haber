# X (Twitter) paylaşım kuralları

Hesap: @genclikgastesi. Paylaşımlar doğrudan yayınlanır, Sercan'a sorulmaz (22 Aralık 2026).

## Saatler (Türkiye saati)
08.14 çalışması: 08.45 ve 10.30 · 12.14: 12.45 ve 14.45 · 16.14: 17.00 ve 18.45 · 19.14: 20.00 ve 21.45.
O saatin 45 dakika yakınında zaten paylaşım varsa o saati boş geç. Günde en çok 8. İyi içerik yoksa doldurma.

## Günün karışımı
- 5-6 site haberi, 1-2 alıntılı video, en çok 1 ilginç bilgi ya da soru. Art arda aynı konu ya da aynı kalıp olmasın.

## Metin
- 120-260 karakter, kısa satırlar. İlk satır haberin özünü tek başına anlatır. Tık tuzağı, "şok", "inanamayacaksınız" yok.
- Uygun olduğunda gerçek bir soruyla bitir; her paylaşımda soru sorma. Can kaybı, afet, kaza haberinde soru, espri, "etiketle" yok.
- Etiket (hashtag): 0-1, en çok 2; yalnızca insanların gerçekten aradığı konu adı. Emoji en çok 2.
- Site haberinde bağlantı ana metne değil ilk yanıta: `metadata.twitter.thread` iki öğe; ilk öğe dış metin ve görselle birebir aynı, ikinci öğe kısa çağrı + haberin tam adresi (`https://www.genclikgazetesi.com/SLUG/`).
- Metindeki her sayı haber dosyasında olmalı. Siyasette tarafsız kal. `onay: true` olan haberi paylaşma.
- Haber yayında mı? Sayfasını WebFetch ile aç; açılmıyorsa paylaşma.

## Görsel
- Haberin kendi görseli: sayfadaki `.../wp-content/uploads/YYYY/AA/SLUG-gorsel-1200x750.jpg`. `upload_asset` ile `url` vererek yükle, `altText` yaz.
- Künyede CC lisansı varsa ikinci öğenin sonuna künyeyi yaz: "(Fotoğraf: Ad / Wikimedia Commons, CC BY-SA 4.0)". Arşiv fotoğrafı ise "arşiv" de.
- Web'de ya da X'te bulunan fotoğraf indirilip yüklenmez.

## Alıntılı video
- Video indirilip yeniden yüklenmez; sahibinin paylaşımı `metadata.twitter.retweet.id` ile alıntılanır, `text` kendi yorumumuzdur.
- Yalnızca asıl kaynak: bakanlık, valilik, AFAD, TRT, AA, kulüp, federasyon, NASA, müze, film yapımcısı, sanatçının kendisi. Başkasının videosunu izinsiz yükleyen, taraflı ya da dedikodu hesabı alıntılanmaz.
- WebSearch'ü `allowed_domains: ["x.com"]` ile kullan. Kimliği (status/ sonrası sayı) yalnızca arama sonucunda gördüğün adresten al, uydurma.
- Tarihi kimlikten hesapla: `python3 -c "import datetime as d;print(d.datetime.fromtimestamp(((KIMLIK>>22)+1288834974657)/1000))"`. Haber için en çok 24 saatlik, diğerleri için en çok 7 günlük olsun.
- Paylaşımın metni ne olduğunu açıkça anlatmalı ve konu ikinci bir kaynaktan doğrulanmalı. Videoyu izleyemiyorsun: içinde ne göründüğünü iddia etme, video olduğundan emin değilsen "video" yazma. Emin değilsen alıntı yerine site haberi paylaş.
- Kaza anı, yaralı, ceset, şiddet, çocuk yüzü içeren paylaşımlar alıntılanmaz.

## Reddit ve benzeri yerlerden konu
- Yalnızca konu fikri için kullanılır. Metin, çeviri, fotoğraf, video ve kullanıcı adı kopyalanmaz; özel kişilerin anlattığı olay haber yapılmaz.
- Konu en az iki güvenilir kaynaktan doğrulanır, tamamen kendi cümlelerimizle yazılır. Doğrulanamayan paylaşılmaz.
