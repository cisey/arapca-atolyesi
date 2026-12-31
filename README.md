# Arapça Atölyesi

Kur’an Arapçasını öğrenmek için kelime çalışmasını temel dilbilgisi, fiil biçimleri ve kısa ayet çözümlemeleriyle birleştiren, Türkçe odaklı kişisel öğrenme araçları projesi.

[**Canlı uygulamayı aç →**](https://cisey.github.io/arapca-atolyesi/) · [Kelime kartları](https://cisey.github.io/arapca-atolyesi/kelimeler.html#vocab) · [Kare kelime kartları](https://cisey.github.io/arapca-atolyesi/kare-kartlar.html) · [Kaynak ve teşekkür](SOURCES.md)

Bu çalışma öğrenenler için ücretsizdir; üyelik, ücretli API veya reklam gerektirmez. Öğrenme hedefi, Arapça biçimleri Türkçe açıklamalarla fark etmek ve bildiğimiz kelimeleri ayetlerde tanımaktır.

## Öğrenme yolumuz

Arayüz, [ortak tasarım standardı v1.0](https://github.com/cisey/cisey/blob/main/DESIGN_SYSTEM.md) ilkelerini izler; öğrenmeye özgü Arapça yazım, yeşil palet ve okunaklı kartlar korunur.

Ana sayfa yol haritasını gösterir. Dört ayrı bölüm (Kelimeler, Dilbilgisi, Tekrar ve Sure çalışmaları), günlük kısa ders ve PDF kütüphanesi birbirine bağlanır. Çalışılan soruların tekrar durumu yalnız ilgili tarayıcıda, projeye özel yerel anahtar ile tutulur. Kurallar ve kaynak kartları değişmeden, cevaplar mevcut denetlenmiş soru üreticisini kullanır. Eski course.html ve PDF bağlantıları korunur; eski ana sayfa bağlantıları ilgili yeni sayfaya yönlenir. Ana ders ekranları değişmedi; Kare Kelime Kartları sayfasında yalnız cihazın yerel Arapça metin okuması deneysel olarak kullanılabilir.

| Bölüm | Kamuya açık durum | Hedef |
|---|---|---|
| Kelime kartları | 340 kart, 28 konu, 591 kaynak odaklı öz değerlendirme (31 kart iki yönde, 21 diğer satır TR→AR, 6 diğer satır AR→TR test dışı) | Geniş kelime seti, görsel çağrışım ve tekrar |
| Fiil ve dilbilgisi | 206 kaynak aile (205 etkin), 779 biçim sorusu, 24 fiil-edat satırı (33 soru), 8 dilbilgisi konusu (40 soru) | Fiil biçimleri, kökler, zamirler ve edatlar |
| Kısa sureler | Fâtiha, İhlâs, Kevser; 14 ayet, 54 kelime kullanımı, 43 soru | Bağlam içinde öğrenme |
| Dinleme | Kare kartlarda deneysel yerel TTS | Uzman ve gerçek telefon telaffuz doğrulaması bekliyor |

**Durum:** Aşama 1, 2 ve 3 kişisel öğrenme paketleri hazır. Aşama 4 dinleme ön-kabul pilotu hazır; gerçek Android/Windows yerel Arapça ses, uçak modu ve yetkin kişi tarafından telaffuz doğrulaması henüz yapılmadı. Kamuya açık uygulama izinli kelime ve fiil kartlarını, özgün temel dilbilgisi derslerini ve Fâtiha, İhlâs, Kevser için 43 alıştırmayı içerir. Özel çalışma dosyaları ve kaynak PDF dağıtılmaz. Kare kartlar yalnız yerel cihaz sesini çağırır; ses kaydı dağıtılmaz.

## 28–29 Aralık çalışma notları

- Kelime kartlarındaki mobil çalışma kontrolleri kompaktlaştırıldı; 340 kartlık Anki destesi yayımlandı (yukarıdaki kaynak ve doğrulama sınırları aynıdır).
- 206/206 farklı fiil ailesi kaynak karşılaştırmasından geçirildi: 67 aile bağımsız Gemini karşılaştırması, 139 aile NotebookLM ile kaynak PDF görseli karşılaştırması. Dil uzmanı veya telaffuz onayı değildir; yeni ses veya kaynak içeriği yayımlanmadı.
- [Görsel hikâyeler ve dinleme yol haritası](docs/ROADMAP.md): ilk 32 kelime için birbirinden bağımsız dört panelli hikâyeler, farklı görsel stiller, doğruluk kontrolü ve sonradan düzenlenebilir HTML etiketleri. Hikâye pilotu ayrı kalır; 30 Aralık kare kartlarda cihazın yerel sesini çağıran deneysel dinleme eklendi.

## Kare kelime kartları (30 Aralık)

[340 kayıtlı kare kartlar](https://cisey.github.io/arapca-atolyesi/kare-kartlar.html) — 28 konu, görselli/yalın görünüm, arama, gizli anlam ve karıştırma. 313 kart için önceden üretilmiş MP3 yerel ses motoru olmadan çalar; 27 ek/kalıp bağımsız seslendirilmez. [290 kartlık MP3 sesli Anki dosyası](https://cisey.github.io/arapca-atolyesi/anki/arapca-anki-mp3-290.apkg) 266 gömülü MP3 içerir. Otomatik telaffuz henüz uzman onayı almadı; ilk biçim ve kaynak metin korunur. Önceki desteler için yedek alıp Anki’nin not türlerini birleştirme seçeneğini kullanın. Kare kartın ön yüzünde Arapça kelime ve varsa Anki'nin oynatma düğmesi, cevap yüzünde yalnız Türkçe karşılık görünür; kaynak sayfası, kayıt kimliği ve öğrenme notları gizli olarak korunur. Ses, ayrı **Arapça Atölyesi - Elle dinle** önayarıyla otomatik başlamaz; oynatma düğmesine dokunarak dinlenir. 24 ek/kalıp için bağımsız ses yoktur. Yeni kurulumda Anki içe aktarma ekranından deste önayarlarını dahil edin; zamanlamayı dahil etmeyin. Önceden kullanılan desteyi güncellerken önce yedek alın, mevcut notları/not tipini güncelleyin ve zamanlama/deste ayarlarını içe aktarmayın. Yalnız bu Arapça deste için mevcut önayarınızı kopyalayıp ses seçeneklerinden otomatik ses oynatmayı devre dışı bırakın (Don't play audio automatically seçeneğini etkinleştirin); ortak varsayılan önayarınızı değiştirmeyin. Oynatma düğmeleri uygulamanın ses oynatma düğmesi gösterme tercihi etkin olduğunda görünür.

## Neyi hedefliyoruz?

- Kelimeleri ezberlemekle kalmayıp bir cümledeki işlevlerini anlayabilmek.
- Kök, fiil biçimi, şahıs ve edat ilişkilerini örnekler üzerinden öğrenmek.
- Kısa, tanıdık metinlerden daha uzun metinlere adım adım ilerlemek.
- Türkçe açıklamalar, sağdan sola düzgün Arapça gösterim, sade arayüz ve çevrimdışı kullanım.

## Kaynağımıza teşekkür

Bu öğrenme fikrine temel olan **İlim Talibi** ekibinin *Kur’an-ı Kerim’de En Sık Geçen 500 Kelime (Dilimizde olmayan 275 kelime)* başlıklı çalışmasını saygıyla anıyor, Kur’an Arapçasını öğrenmek isteyenlere sundukları emek ve katkıları için içtenlikle teşekkür ediyoruz.

Özgün kitapçığı [İlim Talibi’nin resmî dosya sayfasından](https://www.ilimtalibi.com/?Id=76296&Syf=5) edinebilir veya [resmî PDF bağlantısından doğrudan açabilirsiniz](https://www.ilimtalibi.com/FileUpload/ks438996/File/kuran_500_kelime_v3_p.pdf). Kaynak, ücretsiz erişimi ve çalışmanın yayılmasını teşvik eder; açık bir yeniden dağıtım veya değiştirme lisansı belirtmez. Kaynağın özgün PDF dosyası ve taranmış sayfaları burada dağıtılmaz; kaynak bilgileri ayrı etiketlenmiş eğitim kartlarına uyarlanmıştır. Bu proje, kaynak sahibinin resmî ürünü değildir.

**İzin durumu (27 Aralık 2026):** İlim Talibi sitesindeki bilgilerin kullanımı için izin verildi. İlim Talibi ekibine öğrenme çalışmaları ve 27 Aralık 2026 tarihinde verilen kullanım izni için teşekkür ederiz. Orijinal PDF, özel yazışmalar ve özel dosyalar dağıtılmaz. Kaynak içeriğinin hakları yazılım lisansından ayrıdır; bu izin üçüncü taraf içeriğini genel bir açık kaynak lisansına dönüştürmez.

## Belgeler

- [Kaynak ve kullanım sınırları](SOURCES.md)
- [Geliştirme ve çalışma planı](docs/ROADMAP.md)
- [Doğruluk, erişilebilirlik ve yayın kontrolleri](docs/QUALITY.md)

İçerik, dil öğrenimini destekler; meal veya tefsirin yerine geçmez. Kaynak metindeki sıklık oranları, her okuyucunun aynı oranda anlama başarısı göstereceği anlamına gelmez.

## License / Lisans

Depo, proje belgeleri ve bağımsız hazırlanmış kamuya açık öğrenme uygulamasını içerir. Bir yazılım lisansı henüz belirlenmemiştir. İleride kod için seçilecek lisans, üçüncü taraf kitapçığını, özgün tabloları, görselleri veya başka kaynaklara ait içerikleri kapsamayacaktır.

---

**Arabic Workshop:** A Turkish-first learning-tool project for Qur’anic Arabic, moving from vocabulary practice to grammar, verb families and guided passage analysis. The public learning app contains permission-based vocabulary and verb study cards, original grammar exercises, and selected passage analysis; original source PDFs and private files are not redistributed.

## PDF ve Anki çalışma dosyaları

Üst menüdeki PDF düğmesinden veya PDF kütüphanesinden 6 özgün, güncel A4 çalışma notu indirilebilir. Bunlar izinli eğitim uyarlamalarıdır; kaynak kitabın orijinali/taraması değildir. İndirme çevrimiçi yapılır, indirilen dosyalar çevrimdışı kullanılabilir.

**[Anki destesini indir](https://cisey.github.io/arapca-atolyesi/anki/kuranda-en-sik-gecen-kelimeler.apkg):** 340 kelime kartı, 28 konu; Arapça → Türkçe, kendini değerlendirme. Anki veya AnkiDroid uygulamasında içe aktarılır; web ilerlemesiyle eşitlenmez. Ses yoktur. İzinli çalışma uyarlaması, İlim Talibi kaynak atfı deste içinde de yer alır.

### PDF üretimi

Yerel Python 3.11 + Playwright/Chromium ve pypdf gerektirir. `python scripts/generate_print_pdfs.py --ref HEAD --out <ayrı-çalışma-dizini>` komutu kamusal ders verisinden 6 PDF ve bütünlük manifestini üretir. HTML ara dosyaları yalnız görsel denetim içindir; özgün kaynak kitabı okumaz veya kopyalamaz. Her sayfayı gerçek PDF görüntüsünde denetleyin; yalnız 6 PDF ve manifest.json dosyasını `pdf/` dizinine aktarın. `python test_pdf.py` içerik kaynağı/blob doğrulaması, dosya boyutu/karma, sayfa sayısı, tüm kayıt kimlikleri, cevap anahtarları, klavye/menü ve tarayıcı indirmelerini kontrol eder. Ders verisi değiştiğinde PDF'leri yeniden üretmeden doğrulama başarılı olmaz.
