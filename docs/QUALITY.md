# Kalite ve doğrulama ilkeleri

## Dil ve öğrenme

1. Her özgün ders verisinin kaynağı, sürümü, ilgili sayfası ve kontrol durumu kayıtlı olmalıdır. Kaynağın kullanım hakkı belirsizse yeniden dağıtım yapılmaz.
2. Arapça yazım ve harekeler, kök, çekim ve Türkçe karşılık ayrı kontrol edilir. Yalnızca otomatik metin çıkarımına güvenilmez.
3. Kaynak anlamı, bağımsız öğretim notu ve standart yazım ayrı alanlarda tutulur. Bağlama göre farklı anlamlar gösterilebilir; belirsizlik korunur.
4. Cümle çözümlemeleri dilbilgisi alıştırmasıdır. Meal, tefsir veya dinî hüküm yerine geçmez. Ayet referansı ve bağlam doğrulanmadan yorum yapılmaz.
5. İçerikler bağımsız ikinci göz tarafından Arapça bilgisi ve kaynak uyumu bakımından denetlenir. Kontrol görmeyen içerik geçici olarak işaretlenir; kusursuzluk garantisi verilmez.

## Arayüz ve erişilebilirlik

- Türkçe arayüz; Arapça satırlarda doğru RTL yönü, Unicode normalizasyonunu bozmadan harekelerin korunması.
- Arapça ve Türkçe metinlerin birlikte bulunduğu ekranlarda noktalama, sayı ve yön geçişlerinin doğru yerleşimi.
- Mobil ve masaüstü için ortak tasarım dili; açık/koyu temada okunaklı kontrast ve yeterli dokunma alanı.
- Font dosyası kullanılırsa yazı tipinin lisansı doğrulanır.
- PDF çıktısı oluşturulursa metin çıkarımı, sağdan sola yerleşim, sayfa taşması ve örnek sayfaların görsel kontrolü birlikte yapılır.

## Yayın öncesi

- Kaynak izin ve içerik listesi denetlenir; özel dosyalar ve kimlik bilgileri Git'e eklenmez.
- Her değişiklikte otomatik birim/veri şeması testleri ile gerçek ekran senaryoları çalıştırılır.
- Çevrimdışı erişim ve kayıtların korunması test edilir.
- CI başarısı tek başına gerçek cihaz ve Arapça içerik doğruluğunun kanıtı sayılmaz.
- Yeni aşama veya yayın için kullanıcı onayı alınır; yalnızca doğrulanan kapsam bildirilir.

## Kabul durumu

- Aşama 2 özel fiil aileleri ve fiil-edat birliktelikleri paketi bağımsız denetimden geçti. Aşama 2 paketine TTS eklenmedi.
- Aşama 3 Fâtiha, İhlâs ve Kevser özel öğrenme paketlerinin bağımsız denetimleri geçti. Bu kabul, uzman dil doğruluğu veya gerçek cihaz garantisi değildir.
- Aşama 4 özel dinleme ön-kabul pilotu hazır; bağımsız teknik ve dil örneği denetimleri ile taklit (mock) testleri geçti. Gerçek Android/Windows yerel Arapça ses, uçak modu ve yetkin kişi tarafından telaffuz doğrulaması henüz yapılmadı; bu denetimler gerçek cihaz ve uzman kabulünün yerine geçmez. Mevcut öğrenme dosyalarına TTS eklenmedi.
- Kamuya açık uygulama izinli kaynak bilgilerini ve özgün öğretim notlarını ayrı alanlarda içerir; özel HTML/PDF, ham görseller ve özel bilgiler yayımlanmaz.

Uzman incelemesi için ayet yazımı/harekeleri, kelime görevleri, i‘râb, bağlamsal açıklamalar ve 43 soru-cevap anahtarı kontrol edilmelidir. Ses desteği bu sürümde yoktur.

Bu belge hedefler, kabul ölçütleri ve doğrulanan ilerleme durumunu içerir. Doğrulanmamış yetenekler hayata geçirilmiş olarak kabul edilmez.

Kamuya açık uygulamada site dosyaları değiştiğinde çevrimdışı önbellek sürümü de değiştirilir. Chromium testi, üç ekran genişliğinde iki temayı, tüm cevapları ve proje alt yolunda çevrimdışı yenilemeyi kontrol eder.

## Geniş öğrenme modülü

- 340 kelime kartı ve 28 konu; 206 fiil ailesinden 205 etkin, 779 uygun biçim sorusu. Test dışı biçimler etiketlenir; 24 fiil-edat satırından 23 anlam ve 10 bağlam sorusu. 8 dilbilgisi konusu ve 40 çoktan seçmeli soru.
- Seçilmiş 20 örneğin anlamları ve iç harekeleri Arapça bilen bir kişiyle kontrol edildi; son harekeler dilbilgisi kaynaklarıyla ayrıca değerlendirildi. 6 ses karşıtlığı yalnız teknik/dil örneği ön-kabulünden geçti. Tüm veri için uzman doğruluğu veya insan ses onayı iddia edilmez. Telaffuz ve cihaz kabulü beklenir; TTS eklenmez.
- Kullanım izni 27 Aralık 2026 tarihinde verilmiştir; orijinal PDF, özel yazışma veya kişisel bilgi yayımlanmaz.

- 340 kelimenin tamamı katalogda korunur. 31 anlam/bağlam çatışmalı kart iki yönde; Türkçe karşılığı çakışan diğer 21 satır ters yönde, aynı Arapça biçime farklı anlam verilen 6 diğer satır da Arapçadan Türkçeye test dışıdır. Kalan 591 kaynak odaklı öz değerlendirme, tek geçerli çeviri veya tam uzman onayı değildir. Öğrenme/denetim notu cevapta kaynak karşılığından ayrı gösterilir.

- Bağlam incelemesinde istisna, koşul, sınırlama, benzetme, zaman ve olumsuzluk edatları için kaynak karşılıkları korunarak ayrı öğrenme notları genişletildi. İşaret ve ilgi zamirlerinin dişil tekil ve insan dışı çoğul uyumu, uygun ters yön sorularında açıkça belirtilir. Bu seçili düzeltmeler tüm sözlüğün uzman onayı anlamına gelmez.

## Öğrenme yolu pilotu: 27 Aralık 2026

- Mevcut denetimli veri ve soru motorları aynen muhafaza edildi (course-data.js, course.js, lessons.js; PDF manifestiyle eşleşir).
- 320/390/1366 px, açık/koyu tema; bütün yeni sayfalar, eski dört ana sayfa rotası, mevcut course.html, altı PDF bağlantısı ve çevrimdışı kullanım.
- Yerel Chrome: 578 kart, 1.443 uygun soru, 14 ayet, 43 sure sorusu, altı PDF/72 A4; mevcut testler başarılı. Yeni günlük ders, tekrar kaydı, aynı gün tekrar, 1/3/7 gün aralığı, yanlış yanıt ve kelime→fiil→edat→bitiş sınırları test edildi.
- Soru politikası değişmedi; uzman/telaffuz doğrulaması ve fiziksel telefon testi ayrı. Günlük dersleri tamamlayınca bir sonraki ders açılır; modüller kilitlenmez. Tekrar verisi yalnız tarayıcıda kalır.
- Sürümü yükseltilen service worker mevcut worker yaşam döngüsünü korur; eski açık sekmeler kapatıldığında güncelleme etkinleşir. Gerçek canlı yayın ayrı teyit edilir.

### Bağımsız inceleme düzeltmeleri

- Eski (v1) tam durum yazımı iki açık sekmenin birbirinin cevaplarını silebildiği için kaldırıldı. Yeni v2 olay günlüğünde her yanıt ve biten ders ayrı, benzersiz tarayıcı anahtarıyla kaydedilir; eski v1 geçerli kayıtları okunur ama değiştirilmez. Aynı gün ve ayrı gün cevapları deterministik tarihle işlenir, tamamlanan ders sayacı geriye düşmez. Başka sekmeden gelen kayıtlar görünümü günceller.
- 1.443 etkin kimlik mevcut denetlenmiş soru motorundan türetildi; test birebir eşleşmeyi kontrol eder. Eski/etkin olmayan kimlikler ve geçersiz takvim tarihleri sayaç/test dışıdır, eski kaynak ve dosya verileri silinmez.
- Dolu/engelli tarayıcı depolamasında hemen uyarı; tamamlanmış dersin kalıcı kaydedildiği söylenmez. Günlük yalnız tarayıcıda yerel saklanır; kota ve tarayıcı veri temizleme riski vardır, hesap eşitlemesi veya otomatik silme yok.
- Eski ince bağlantılar da yönlenir; yarım ders açıkça eksik gösterilir; bütün mevcut testler tekrar geçti.

- Aynı sayfa içindeki eski/yenilenen hash bağlantısı doğru modüle geçer; karta kaydırma bağlantısı modülü değiştirmez.
