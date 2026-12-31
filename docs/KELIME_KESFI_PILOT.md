# Kelime Keşfi pilotu

Bingelang/Murmur Falls ([resmî site](https://bingelang.com/)) bağlam ve nesne keşfi açısından incelendi; çevrimiçi 3B ortam, hesap, sohbet, kaynak kodu veya varlıkları kullanılmıyor. Arapça Atölyesi'ne uyarlanan özgün 2B mini sahne, mevcut **course-data.js** içindeki sekiz kaynakla eşleşen kart ve onların mevcut simgelerini (emoji) kullanıyor. Sesler **kare-kartlar-ses.js** içindeki aynı kart kimliğinden gelir; yeni ses veya çeviri oluşturulmaz. Ses otomatik başlamaz. Ses kayıtlarının telaffuzu bu pilot için bağımsız bir uzmana doğrulatılmamıştır.

- Doğa: güneş, dağ, deniz, ev.
- Ev: kitap, saat, su, ateş.
- Keşif: nesneye dokununca Arapça ve Türkçe anlam görünür.
- Görev: dört nesne, sırayla Arapça kelime gösterilir; doğru nesneye dokunulur; yanlış cevap görev ilerletmez, deneme sınırı yoktur. Sonuçta yanlış yapılan kelimeler tekrar gösterilir.
- Türkçe anlamlar ve kaynak verileri değiştirilmedi; hesap, ağ servisi, analitik, yerel ilerleme kaydı yok.
- Mevcut servis çalışanı pilot dosyalarını önceden önbelleğe alır. İlk başarılı yükleme sonrasında çevrimdışı kullanım hedeflenir.
- Eski test, günlük tekrar ve Anki dosyaları değişmedi. Başlangıç sayfasına bağlantı eklenmedi. Pilot dalı dışında yayın/birleştirme yapılmaz.

Model testi: `node --test tests/oyun.test.cjs`. Fiziksel telefon testi ve işitsel dil uzmanı kontrolü yayın öncesinde gerekir.
