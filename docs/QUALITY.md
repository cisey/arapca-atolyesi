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

## Dijital kelime kitapçığı · 28 Aralık 2026

- Seçilen kelime mozaiği kapağı, ortak tasarım kılavuzunun renkleriyle HTML/CSS üzerinden üretildi. 31 sayfa: kapak, tıklanabilir içindekiler, 28 konu, kaynak ve teşekkür. Her konu ayrı sayfadır. 340 kart, 340 farklı kök veya kaynak başlığındaki 500 kelimenin tamamı değildir. İkonlar hatırlatma aracıdır, resimli sözlük iddiası yoktur.
- PDF'de teknik kimlikler ve test durumu etiketleri gösterilmez; kaynak verisi ve quiz politikası değişmez. Kısa öğrenme karşılıkları kaynak yazımı ve kaynak gloss'u yerine geçirilmez; üreticide ayrı olarak düzenlenir. Bağlamı değişen sözcüklere kısa ayırıcı hatırlatmalar eklenir.
- Özellikle zamirlerde eril/dişil dilbilgisel cinsiyet ve karma çoğul, olumsuzluk ve edatlarda bağlam, نِعْمَ / نَعَمْ, مِنْ / مَنْ, لَ / لِ, أَنْ / إِنْ ayrımları korunur. Örnek bağlam kaynakları: [3:185](https://corpus.quran.com/wordbyword.jsp?chapter=3&verse=185), [17:23](https://corpus.quran.com/wordbyword.jsp?chapter=17&verse=23), [18:65](https://corpus.quran.com/translation.jsp?chapter=18&verse=65), [3:173](https://corpus.quran.com/wordmorphology.jsp?location=%283%3A173%3A17%29). Bunlar anlamın bağlama göre değiştiğini gösteren dilbilgisi kanıtlarıdır; yeni meal/tefsir değildir.
- Üretim sırasında kart kimliklerinin sırası ve Arapça yazımın sürümlenmiş kaynakla birebir eşleşmesi DOM üzerinde, 29 iç bağlantının tüm hedefleri ve 4 kaynak bağlantısı PDF üzerinde sınanır. 31 sayfa görsel kontrol edilir. Diğer beş PDF'nin dosyaları ve kaynak blob kimlikleri aynı kalır. Uzman/telaffuz onayı tamamlanmamıştır.
- Ek sözcük bağlamları: [عَلِيم](https://corpus.quran.com/qurandictionary.jsp?q=Elm), [رَحِيم](https://corpus.quran.com/qurandictionary.jsp?q=rHm), [بَيِّنَة](https://corpus.quran.com/qurandictionary.jsp?q=byn), [gündüz 17:12](https://corpus.quran.com/wordbyword.jsp?chapter=17&verse=12), [süre/vade 6:2](https://corpus.quran.com/wordbyword.jsp?chapter=6&verse=2), [bahçe 2:265](https://corpus.quran.com/wordbyword.jsp?chapter=2&verse=265), [hak](https://corpus.quran.com/qurandictionary.jsp?q=Hqq), [sultan](https://corpus.quran.com/qurandictionary.jsp?q=slT), [fazl](https://corpus.quran.com/qurandictionary.jsp?q=fDl), [ayn](https://corpus.quran.com/qurandictionary.jsp?q=Eyn), [57:20](https://corpus.quran.com/wordbyword.jsp?chapter=57&verse=20).
- Sıfat bağlamlarında [azîm](https://corpus.quran.com/qurandictionary.jsp?q=EZm), [kerîm](https://corpus.quran.com/qurandictionary.jsp?q=krm) ve [latîf](https://corpus.quran.com/qurandictionary.jsp?q=lTf) ayrımları incelendi.
- Ek bağlamlar: [hamd](https://corpus.quran.com/qurandictionary.jsp?q=Hmd), [gayb](https://corpus.quran.com/qurandictionary.jsp?q=gyb), [nefis](https://corpus.quran.com/qurandictionary.jsp?q=nfs), [yerleşim](https://corpus.quran.com/qurandictionary.jsp?q=qry), [kul/köle](https://corpus.quran.com/qurandictionary.jsp?q=Ebd). Kaynakta geçen peygamber adları ve çoğul biçimlerinde ek Türkçeler öğrenme kolaylığı için ayrı değerlendirildi.
- [Ayet/işaret anlamı](https://corpus.quran.com/qurandictionary.jsp?q=Ayy) ve Beyyine 98:1’deki açık delil bağlamı ayrıldı.
- [Ashâb](https://corpus.quran.com/qurandictionary.jsp?q=SHb) ve [buluşma/kavuşma](https://corpus.quran.com/qurandictionary.jsp?q=lqy) bağlamları eklendi.
- [Ecir/ücret](https://corpus.quran.com/qurandictionary.jsp?q=Ajr), [sevap/mükâfat](https://corpus.quran.com/qurandictionary.jsp?q=vwb) ve [karşılık](https://corpus.quran.com/qurandictionary.jsp?q=jzy) bağlamları kontrol edildi.
- [Takvâ](https://corpus.quran.com/qurandictionary.jsp?q=wqy), [zekât](https://corpus.quran.com/qurandictionary.jsp?q=zkw), [şahit/şehit](https://corpus.quran.com/qurandictionary.jsp?q=%24hd), [nur](https://corpus.quran.com/qurandictionary.jsp?q=nwr) bağlamları kontrol edildi.
- [Ahit](https://corpus.quran.com/qurandictionary.jsp?q=Ehd), [kelime/söz](https://corpus.quran.com/qurandictionary.jsp?q=klm) ve şehâdetin gayba karşıt kullanımı (59:22) eklendi.
- [Hayır](https://corpus.quran.com/qurandictionary.jsp?q=xyr), [sakınca](https://corpus.quran.com/qurandictionary.jsp?q=jnH), [haram](https://corpus.quran.com/qurandictionary.jsp?q=Hrm), [hadis/söz](https://corpus.quran.com/qurandictionary.jsp?q=Hdv) bağlamları kontrol edildi.
- Basılı s. 12: [سلط](https://corpus.quran.com/qurandictionary.jsp?q=slT), [بأس](https://corpus.quran.com/qurandictionary.jsp?q=bAs), [سوي](https://corpus.quran.com/qurandictionary.jsp?q=swy) bağlama göre kısa karşılıklar; iki hâl biçimi özne/nesne ile sınırlanmaz.
- Basılı s. 13: [زوج](https://corpus.quran.com/qurandictionary.jsp?q=zwj) eş, çift ve tür bağlamları; والِدَيْن karşılığı iki ebeveyn olarak zaten ayrılmıştır.
- Basılı s. 13: [صدر](https://corpus.quran.com/qurandictionary.jsp?q=Sdr) göğüs ve gönül bağlamı; göz/pınar ve gözler/görme yetileri ayrımı mevcut düzeltmede korunmuştur.
- Basılı s. 14: [صراط](https://corpus.quran.com/qurandictionary.jsp?q=SrT) yol; Fâtiha 1:2 âlemler; Türkçe yazımda mescit. Yerleşim ve mevki biçimleri zaten ayrılmıştır.
- Basılı s. 14: [أمم](https://corpus.quran.com/qurandictionary.jsp?q=Amm), [قوم](https://corpus.quran.com/qurandictionary.jsp?q=qwm), [أنث](https://corpus.quran.com/qurandictionary.jsp?q=Anv) topluluk, halk ve dişi karşılıkları.
- Kapsam: kaynak sayfalarının 340 kartı yerel PDF görselleriyle karşılaştırıldı; 327 kaynak Türkçe karşılığı ve kaynakta Türkçesi olmayan 13 özel ad ayrı ele alındı. Ek yapay zekâ dil incelemesinde 340 kartın tamamı küçük gruplar hâlinde değerlendirildi; model 220 kartta kaynak metin/OCR erişimi bildirdi, diğer 120 kartı anlam açısından değerlendirdi. Görsel kaynak karşılaştırması modelin değil yerel incelemenin sonucudur. Bu kontroller tam insan uzmanı veya telaffuz onayı değildir.

## Ana sayfa görsel önceliği · 30 Aralık 2026

- Dört öğrenme bölümü sayfanın başında; günlük ders ayrı, kompakt ikincil işlem. Kare kartlar ve PDF notları belirgin başlıklara sahip; teşekkür ve kaynaklar footer bağlantısıdır. Footer metni ortalanır. PDF/Anki indirme bağlantıları ve içerikleri korunur.
- 320/390/1366 px açık/koyu temada mevcut öğrenme, tekrar ve çevrimdışı akış testleri; ayrıca mobil/masaüstü seçimi, dört bölümün günlük dersin üstünde kalması, footer ve PDF bağlantıları test sözleşmesine eklendi. Sürüm önbelleği v22. Fiziksel telefon kabulü ayrı.

## Ortak tema tercihi · 30 Aralık 2026

- Kare kartların eski ayrı tema anahtarı yalnız ana tercih yoksa taşınır. Tüm sayfalar mevcut arapca-theme tercihini kullanır; ilk boyamadan önce tema ayarlanır. Geri/ileri ve açık sekmeler arası tema değişimi izlenir. Çalışma verileri, ses dosyaları ve PDF/Anki içerikleri değişmez.
- Koyu sistem temasında ana sayfada açık tema seçme, kare kartlara geçme, oradan koyu seçip geri dönme ve tüm bölümlerde tutarlılık ile iki sekme arasında tema eşitlemesi test edilir. Önbellek v23.

## Kare kartların sade Anki ön/arka yüzü ve elle seslendirme (30 Aralık)

- MP3 ve cihaz sesi destekli paketler: ön yüzde yalnız Arapça kelime ve 266 sesli kartta Anki'nin yerel oynatma düğmesi; arka yüzde yalnız Türkçe karşılık. Kaynak/bağlam metni HTML ile gizlendi; tüm not metni, kaynak/konu etiketleri, Arapça biçimler ve sesler korundu. 266 MP3 baytları birebir aynıdır.
- Ayrı Arapça deste önayarı otomatik sesi ve cevapta soru sesi tekrarlamayı kapatır; diğer önayarlar (varsayılan dahil) ve diğer öğrenme parametreleri değişmez. Yeni içe aktarmada önayarlar dahil edilirse bu ayar taşınır. Mevcut desteyi zamanlama ve önayarlar hariç güncelleyip yalnız o destenin mevcut önayarını kopyalayarak ses seçeneğini ayarlamak gerekir.
- Gerçek Anki 26.11 çekirdeğinde iki paketin yeni içe aktarımında tüm 290 kartın otomatik sesi kapalı, 266 soruda yerel ses oynatma işareti, cevaplarda ses işareti yok; varsayılan önayar aynı. Önceki her iki APKG ile karşılaştırmada 290 not GUID/kimliği, 290 kart kimliği ve sıra/zamanlama alanları, not tipi kimliği ve alan şeması ile medya içeriği korundu. Her desteye 3 gerçek tekrar yapılıp yeni sürüm yeniden içe aktarıldı: 290 mevcut not güncellendi, yeni/çakışan not 0; tüm kart kimlikleri, zamanlama alanları, tekrar geçmişi ve örnek kişiselleştirilmiş günlük kart limitleri korundu. Aynı önayar ayrı bir kopyaya alındığında yalnızca ses ayarı değişti.
- Chromium 320/390/1366 pikselde her iki tema için 290 cevabın yalnız Türkçe karşılık göstermesi ve 340 web kartında gerçek indirmeler doğrulandı. Gerçek AnkiDroid cihazında oynatma düğmesine dokunma ve otomatik sesin başlamaması denetimi henüz yapılmadı.
- `python scripts/simplify_anki_back.py --out <ayrı-dizin>` var olan APKG paketlerini kimlikleri değiştirmeden dönüştürür. `python test_anki_sade.py` yapısal ve Chromium görünürlüğünü denetler; ayrıca `--baseline-dir <önceki-anki-dizini> --native` (Anki 26.11 Python paketi) gerçek çekirdek yeniden içe aktarma denetimini çalıştırır.
