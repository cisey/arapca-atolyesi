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

## Aşama 5 – Görsel hikâyelerle kelime öğrenme (plan, 29 Aralık 2026)

**Amaç:** Kaynaktaki 340 kelime kartından mümkün olduğunca çoğunu, anlamı doğru ve hatırlanabilir olduğu sürece görsel mini hikâyelerle öğrenmek. Kaynak sırası bir takip referansıdır, zorunlu ders sırası değildir. Her hikâye bağımsızdır; tek bir uzun seri, değişmeyen karakter veya devam mecburiyeti yoktur. Fiil aileleri ayrı çalışma alanında kalır; ilk öncelik kelimelerdir.

İki özel NotebookLM örneği (dört fiilli kitap hediyesi ve dağ–deniz–güneş–ay gezisi) üretildi. İkinci örnekte dört kelime ve resimleri kaynakla karşılaştırıldı; basılı sayfa 9 olduğu hâlde görselde 8 yazıldığı tespit edildi. Bu nedenle örnekler deneme olarak değerlendirilir; herhangi bir uzman onayı veya kamuya açık yayın iddiası yoktur. Claude ve Gemini'nin bağımsız pedagojik/UX görüşlerinden alınan ortak öneriler: anlam doğruluğunu sayının önüne koymak, somuttan ilişkilere ilerlemek ve görselleri mevcut kart/tekrar sistemine bağlamak.

### 5.1 — Gruplama ve pilot kapsamı

- **A / somut isimler:** Doğa, beden, aile, yer, nesneler; tek belirgin görsel ve kısa bağlam.
- **B / ilişki ve nitelik:** Yer, zaman, miktar, sıfat, zamir ve edatlar; aynı nesne/kişiler üzerinden belirgin ilişki, yön veya karşıtlık. Yakın anlamlı yeni kelimeleri belirsiz sahnelerde yan yana kullanma; gerektiğinde öğretimi ayır.
- **C / soyut ve dinî:** Görsel yalnız anlamı tartışmasız destekliyorsa kullanılır. Allah, peygamberler, melekler ve ahiret sahnelerini tasvir etme; uygunsuz kişileştirme veya yanıltıcı metafor kullanma. Gerektiğinde yalnız doğru anlam kartı ve denetlenmiş bağlam bırak; %100 çizim zorunluluğu yoktur.
- Benzer kelimelerin açıkça farklı roller üstlendiği bağımsız hikâyeler seçilir; mevcut kaynak kataloğu ve kimlikler değişmez. Pilot sonrasında sıklık ve öğrenme zorluğu gözetilerek kalan uygun kartlar işlenir.

İlk hedef **32 ayrı kaynak kartı / 8 sayfa** (bir örnek mevcut, yayın onayı bekliyor). Aşağıdaki adaylar mevcut course-data.js kimliklerine dayanır; her biri üretim öncesi kaynak ve güncel öğrenme notuyla yeniden kontrol edilir.

| Paket | Öğrenme sahnesi | Kaynak kart kimlikleri |
|---|---|---|
| 01 | Doğa gezisi: dağ, deniz, güneş, ay | p14-213–216 (özel örnek hazır; sayfa dipnotu düzeltilecek) |
| 02 | Gün ve gece: gece, gündüz, yer, gök | p14-217–220 |
| 03 | Aile: anne, baba, çocuk, kardeş | p18-293, p18-294, p18-298, p18-303 |
| 04 | Beden: yüz, göz, el, ayak | p18-305, p18-306, p18-312, p18-313 |
| 05 | Kasaba gezisi: ev, yol, kasaba, mescit | p19-317, p19-320, p19-324, p19-327 |
| 06 | Nesnenin konumu: üstünde, altında, önünde, arkasında | p8-047, p8-048, p8-051, p8-052 |
| 07 | Kim konuşuyor? Ben, biz, sen (eril), o (eril) | p7-040, p7-041, p7-038, p7-036 |
| 08 | Zaman: önce, sonra, ilk, son | p9-082, p9-083, p12-153, p12-154 |

İlk beş paket ağırlıklı somut, son üç paket ilişkisel pilot; 4–8 denetlenmiş kartlık partiler. Soyut örneklerde ayrı metin kartı ve doğrulanmış bağlam seçeneği değerlendirilir. Bu 32 kart hedefi öğrenmenin garanti edildiği anlamına gelmez. Pilot sonrası hatırlama ve kullanıcı görüşlerine göre 32 → 64 → 100+ uygun karta kademeli geçiş; tüm 340 kartın durumu envanterden takip edilir.

### 5.2 — Ortak görsel üretim şablonu

- Telefon öncelikli, dikey, 4 panel, 4 yeni hedef kelime; panel başına tek kelime, anlamı çağrıştıran açık görsel, kısa Türkçe anlatım. Okunabilirliği düşürmeyen durumlarda daha az panel kullanılabilir.
- Bağımsız hikâye, sade/yetişkinlere uygun çizim, yüksek kontrast. Zamirlerde konuşan/işaret edilen kişi; edatlarda ok/konum; sıfatlarda açık karşıtlık. Arapça yazının tüm harf ve harekeleri doğru gösterilir; Latin harfli okunuş eklenmez.
- **Öncelikli web yaklaşımı:** Görseller metinsiz üretilir veya yazısız bölgeler hazırlanır; harekeli Arapça ve Türkçe metin güvenilir, mevcut kart verisinden HTML olarak yerleştirilir. Böylece metin seçilebilir, erişilebilir, düzeltilebilir ve dokunarak ses desteğine bağlanabilir. NotebookLM'nin tek sayfalık gömülü yazılı PDF'si özel önizleme/alternatif çıktı olabilir; hata veya değişiklik varsa düzeltmeden yayınlanmaz.
- Küçük kaynak dipnotu: basılı sayfa numarası fiziksel PDF sayfasından görsel olarak doğrulanır; kaynak adı ve kart IDs kayıtlı tutulur. Sayfa numarası yapay zekâya tahmin ettirilmez. Özgün kaynak kitabı, taranmış sayfalar ve özel yazışmalar depoya yüklenmez; İlim Talibi ekibinin mevcut atfı korunur.
- Web'de mobil genişliğe göre WebP veya uygun hafif format, önizleme ve isteğe bağlı/gecikmeli yükleme; görsel başına 100–200 KB başlangıç hedefi, okunabilirlik zarar görürse ayarlanır. Dört megabaytlık PDF'ler ana ekran açılışında yüklenmez; PDF isteğe bağlıdır.

### 5.3 — Üretim ve doğruluk kapısı

Tek bir sürümlü envanter: kart ID, kaynak fiziksel ve doğrulanmış basılı sayfa, güncel harekeli Arapça ve Türkçe karşılık, anlam/bağlam notu, görsel karar (çizgi roman / basit ikon veya şema / yalnız kart), paket ID, görsel dosyası, üretim sürümü, kontrol tarihi ve durum. Durumlar: planlandı → kaynak doğrulandı → üretildi → dil/görsel/dinî uygunluk denetlendi → küçük ekran test edildi → kullanıcı onayı → yayında. Okunamayan veya tartışmalı kayıt ayrı tutulur.

Her sayfada dört kontrol zorunlu:
1. Harf, nokta, hemze, şedde, sükûn, diğer harekeler ve bağlama uygun anlam; gerçek PDF ve mevcut denetlenmiş kart ile karşılaştırma. Kaynağa uygunluk uzman doğrulamasının yerine geçmez.
2. Türkçe anlam kapalıyken görselin yanlış bir hedefi çağrıştırmadığı, çok anlamlı veya eş sesli kelimelerin doğru bağlamda kullanıldığı kontrol edilir.
3. Dini/kültürel duyarlılık, gereksiz figür/sembol, yanlış aktarım ve görselde kaynak dışı ek kelime kontrolü.
4. 320/390/1366 px, açık/koyu tema, RTL, yakınlaştırmasız okunabilirlik, klavye/erişilebilirlik, çevrimdışı ve yükleme performansı. Mevcut testler ve cache davranışı korunur.

Küçük partiler; kota ve zaman sınırlıysa kaldığımız yer envanterden devam eder. Ücretli API yok. Tekrar üretilen veya düzeltilemeyen paket bekletilir, hatalı görsel kullanıma sunulmaz. Kapsama sayısı benzersiz kart ID'leri üzerinden raporlanır; aynı kartın tekrar görünmesi yeni kelime sayılmaz. Yayın öncesi türetilmiş görsellerin ve seslerin kullanım hakkı ayrıca kontrol edilir.

## Aşama 6 – Dokunarak dinleme ve aktif hatırlama (plan)

- Aşama 4 ön-kabul pilotunun gerçek cihaz, çevrimdışı kullanım ve yetkin kişi telaffuz denetimi tamamlanınca, hikâye üzerindeki Arapça kelimeye dokunulduğunda sadece o kelimenin doğru telaffuzu çalınır. Gerçek HTML kelime ve erişilebilir küçük ses kontrolü kullanılır; görselden OCR ile çıkarılan yazı kullanılmaz.
- Önce yerleşik çevrimdışı Arapça ses ve/veya kullanım izni olan, doğrulanmış yerel ses klipleri değerlendirilir. Her kelimeye ayrı doğru ses eşleştirilir; otomatik telaffuz, kıraat veya tecvid garantisi sayılmaz. Uygun ses yoksa yanlış ses oynatmak yerine özellik o kartta kapalı tutulur. Uçak modu Android/Windows testi; otomatik oynatma, gizli veri aktarımı veya ücretli servis yok.
- Mevcut Kelimeler ve Tekrar bölümlerinde üç küçük çalışma: (1) resimden hedef Arapça kelimeyi hatırlama, cevap gizli; (2) doğrulanmış sesi dinleyip doğru kelimeyi seçme; (3) kelimeyi resim olmadan okuma ve anlamını hatırlama. Aynı kart ID'si, mevcut güvenli soru kuralları ve 1/3/7 günlük tekrar sistemi kullanılır. Yanlışlar bugün tekrar edilebilir. Yeni bağımsız ilerleme sistemi açılmaz; gerekli ses yoksa dinleme sorusu üretilmez.
- Pilotun öğrenme kabulü: kullanıcı, ilk oturum ve yaklaşık 7 gün sonra kendini test eder; görselli ve yalnız kartla çalışılan küçük örnekler karşılaştırılabilir. Bu kişisel pilot bir bilimsel etkililik kanıtı değildir; sonraki parti seçimlerini yönlendirir.
- Menüleri çoğaltmadan mevcut Kelimeler/Tekrar akışına isteğe bağlı erişim. Üyelik, reklam, rozet, puan, sesli asistan, çizgi roman editörü veya animasyon planlanmaz. Her aşama ayrı test paketi ve kullanıcı onayıyla ilerler.
