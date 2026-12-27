# Çalışma planı

## Başlangıç

Yerelde kullanılan V5 kişisel kelime çalışma aracından edinilen deneyim, bağımsız bir öğrenme uygulaması tasarlarken yol göstericidir. Önceki özel araç, kaynak görselleri ve PDF bu kamusal deponun parçası değildir. İzinli kaynak bilgileri ayrı eğitim modülünde sunulur.

## Güncel durum

- **Aşama 1 — özel öğrenme paketi hazır:** 8 konu, harekeli 28 bağımsız örnek, 40 üç seçenekli alıştırma ve 8 A4 sayfası. Bağımsız kontrolde 40 cevap anahtarı, çevrimdışı çalışma, mobil/masaüstü tarayıcı yerleşimi ve Arapça sağdan sola gösterim doğrulandı. Bu, gerçek telefon veya kusursuz dil doğruluğu garantisi değildir.
- **Aşama 2 — özel öğrenme paketi hazır:** Envanterde 206 kaynak fiil ailesi, çalışma kapsamında 205 etkin aile, 1.030 biçim alanı ve 779 soru bulunur. PDF çıktı 19 sayfadır. Ayrıca fiil-edat birliktelikleri için 24 satır ve 33 soru hazırlandı. Bağımsız denetim geçti. Dinleme desteği Aşama 4 için planlandı.
- **Aşama 3 — özel öğrenme paketleri hazır:** Fâtiha için 7 ayet, 29 kelime, 22 soru ve 7 A4 sayfası; İhlâs ve Kevser için toplam 7 ayet, 25 kelime, 21 soru ve 7 A4 sayfası hazırlandı. İki paketin bağımsız denetimleri geçti.
- **Aşama 4 — özel dinleme ön-kabul pilotu hazır:** 6 karşıtlık ve 12 kelime içeren pilot, bağımsız teknik ve dil örneği denetimlerinden ve taklit (mock) testlerinden geçti. Gerçek Android/Windows yerel Arapça ses, uçak modu ve yetkin kişi tarafından telaffuz doğrulaması henüz yapılmadı. Pilot kişisel kullanım için iletildi; mevcut öğrenme dosyalarına TTS eklenmedi.

Kamuya açık uygulama izinli kaynak bilgileriyle 340 kelime kartı (28 konu), 206 fiil ailesi (205 etkin), 24 fiil-edat satırı, 8 temel dilbilgisi konusu ve üç sure alıştırmalarını sunar. Özel HTML/PDF dosyaları, kaynak taramaları, özel bilgiler ve ses pilotu dağıtılmaz.

## Aşama 1 – Temel dilbilgisi

- Zamirler ve bitişik ekler; kimin, kime veya neye ilişkin olduğunun tanınması.
- İsim ve sıfat tamlamaları; tekil/çoğul ve isim cümlesi/fiil cümlesi ayrımı.
- Sık kullanılan şahıs çekimleri, olumsuzluk ve soru yapıları.
- Bağımsız, kısa anlatım ve cevapları açılıp kapanabilen alıştırmalar.

## Aşama 2 – Fiiller ve edatlar

- Fiilin kökü ile geçmiş zaman, muzari, emir, mastar ve yapanı belirten biçimlerin ilişkisi.
- Düzensiz harf veya biçim değişimlerinin başlangıç seviyesinde açıklanması.
- Fiil ve edat birlikteliklerinin bağlama göre anlamı.
- Kullanıcı seviyesine göre tekrar planı, öğrenilen/tanınan/karıştırılan biçim işaretleme.

## Aşama 3 – Kısa metin çözümleme

- Kısa ve tanıdık surelerden başlayarak cümle yapısını parça parça inceleme.
- Sözcük, kök, işlev ve bağlama uygun anlamı ayrı gösterme.
- Bağımsız hazırlanmış alıştırma, cevap açma ve açıklama; uzun bölümlere kademeli geçiş.
- Çıktıların PDF ve ekran gösterimini aynı kaynak veriye bağlama.

## Aşama 4 – Arapça dinleme ve telaffuz desteği (ön-kabul pilotu)

- Arapça kelime ve biçimleri doğrulanmış sesli örneklerle dinlemeye dayalı öğrenme; Türkçe okunuş/transliterasyon kullanılmaz.
- Uygun olduğunda cihazın yerleşik, çevrimdışı kullanılabilen Arapça metin okuma özelliğini (TTS) değerlendirme. Destek cihazdan cihaza değişir; bu sesin doğru mahreç, tecvid veya Kur’an tilaveti sağladığı iddia edilmez.
- Arapça sesli örneklerin Arapça telaffuzu bilen bağımsız, yetkin bir kişi tarafından doğrulanması; doğrulanmayan sesler için açık uyarı.
- Ücretli API veya lisans izni bulunmayan ses kayıtları kullanılmaz; kişisel veri dışarı gönderilmez.

## Aşamalı kabul

Her aşama ayrı bir değişiklik paketi olarak hazırlanır; önce kaynak ve Arapça uzmanlık kontrolü, ardından otomatik testler, mobil/masaüstü ve çift yönlü yazım doğrulaması yapılır. Kullanıcı onayı verilmeden yayına geçilmez. Hedef ücretsiz, çevrimdışı ve hesap gerektirmeyen öğrenme aracıdır; zorunlu ücretli API, takip veya dışarıya kişisel veri gönderimi planlanmamaktadır.

27 Aralık 2026 tarihinde alınan kaynak kullanım izni ile öğrenme yolu genişletilmiştir. Kaynak anlamları, inceleme notları ve test dışı biçimler ayrı gösterilir. Seçilmiş uzman örnekleri dışında tüm içerik uzman doğrulamasından geçmiş sayılmaz.

Sonraki adım: Aşama 4 ön-kabul pilotunu gerçek Android/Windows cihazlarda yerel Arapça ses ve uçak modu açısından, telaffuzu ise yetkin bir kişiyle doğrulamak. Bu kontroller tamamlanmadan mevcut öğrenme dosyalarına TTS eklenmez.

## Öğrenme yolu yenilemesi (pilot)

[Ortak tasarım standardı](https://github.com/cisey/cisey/blob/main/DESIGN_SYSTEM.md) esas alınır. Arapça yazı ve kartların okunabilirliği için ürünün kendi rol renkleri ve aralıkları korunur.

- Ana sayfada tek öğrenme başlangıcı; bağımsız dört bölüm ve PDF/kaynak sayfaları.
- Kaynak sırasındaki test için güvenli beş kart (önce kelimeler, sonra fiiller ve fiil-edat), bir mevcut doğrulanmış kural/örnek ve aynı kartlara ait mevcut sorularla kısa ders; tüm kaynak kartları katalogda kalır.
- Tekrar: yalnız önceki yanıtlar, soru kimlikleriyle tarayıcıya yerel kayıt; ayrı günlerde doğru hatırlamada 1/3/7 gün. Yanlışlar bugün tekrar edilir. Bu bir deneysel öğrenme planıdır, ezber garantisi değildir.
- Eski course.html ve PDF yolları korunur; ana sayfa bağlantı köprüsü ve sürümlü çevrimdışı önbellek; mevcut tema/görünüm anahtarları değişmez.
- Canlı yayın öncesi tüm mevcut testler, yeni rota/döngü/tekrar ve offline geçiş testleri ile bağımsız denetim.
