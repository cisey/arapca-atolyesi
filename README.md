# Arapça Atölyesi

**Dil / Language:** [Türkçe](#tr) | [English](#en)

---

<a id="tr"></a>

## Türkçe

Kur’an Arapçasını öğrenmek için kelime çalışmasını temel dilbilgisi, fiil biçimleri ve kısa ayet çözümlemeleriyle birleştiren, Türkçe odaklı kişisel öğrenme araçları projesi.

[**Canlı uygulamayı aç →**](https://cisey.github.io/arapca-atolyesi/) · [Kelime kartları](https://cisey.github.io/arapca-atolyesi/kelimeler.html#vocab) · [Kare kelime kartları](https://cisey.github.io/arapca-atolyesi/kare-kartlar.html) · [Kaynak ve teşekkür](SOURCES.md)

Bu çalışma öğrenenler için ücretsizdir; üyelik, ücretli API veya reklam gerektirmez. Öğrenme hedefi, Arapça biçimleri Türkçe açıklamalarla fark etmek ve bildiğimiz kelimeleri ayetlerde tanımaktır.

### Öğrenme yolumuz

Arayüz, [ortak tasarım standardı v1.0](https://github.com/cisey/cisey/blob/main/DESIGN_SYSTEM.md) ilkelerini izler; öğrenmeye özgü Arapça yazım, yeşil palet ve okunaklı kartlar korunur.

Ana sayfa yol haritasını gösterir. Dört ayrı bölüm (Kelimeler, Dilbilgisi, Tekrar ve Sure çalışmaları), günlük kısa ders ve PDF kütüphanesi birbirine bağlanır. Çalışılan soruların tekrar durumu yalnız ilgili tarayıcıda, projeye özel yerel anahtar ile tutulur. Kurallar ve kaynak kartları değişmeden, cevaplar mevcut denetlenmiş soru üreticisini kullanır. Eski course.html ve PDF bağlantıları korunur; eski ana sayfa bağlantıları ilgili yeni sayfaya yönlenir. Ana ders ekranları değişmedi; Kare Kelime Kartları sayfasında yalnız cihazın yerel Arapça metin okuması deneysel olarak kullanılabilir.

| Bölüm | Kamuya açık durum | Hedef |
|---|---|---|
| Kelime kartları | 340 kart, 28 konu, 591 kaynak odaklı öz değerlendirme (31 kart iki yönde, 21 diğer satır TR→AR, 6 diğer satır AR→TR test dışı) | Geniş kelime seti, görsel çağrışım ve tekrar |
| Fiil ve dilbilgisi | 206 kaynak aile (205 etkin), 779 biçim sorusu, 24 fiil-edat satırı (33 soru), 8 dilbilgisi konusu (40 soru) | Fiil biçimleri, kökler, zamirler ve edatlar |
| Kısa sureler | Fâtiha, İhlâs, Kevser; 14 ayet, 54 kelime kullanımı, 43 soru | Bağlam içinde öğrenme |
| Dinleme | Kare kartlarda deneysel yerel TTS | Uzman ve gerçek telefon telaffuz doğrulaması bekliyor |

**Durum:** Aşama 1, 2 ve 3 kişisel öğrenme paketleri hazır. Aşama 4 dinleme ön-kabul pilotu hazır; gerçek Android/Windows yerel Arapça ses, uçak modu ve yetkin kişi tarafından telaffuz doğrulaması henüz yapılmadı. Kamuya açık uygulama izinli kelime ve fiil kartlarını, özgün temel dilbilgisi derslerini ve Fâtiha, İhlâs, Kevser için 43 alıştırmayı içerir. Özel çalışma dosyaları ve kaynak PDF dağıtılmaz. Kare kartlar yalnız yerel cihaz sesini çağırır; ses kaydı dağıtılmaz.

### 28–29 Aralık çalışma notları

- Kelime kartlarındaki mobil çalışma kontrolleri kompaktlaştırıldı; 340 kartlık Anki destesi yayımlandı (yukarıdaki kaynak ve doğrulama sınırları aynıdır).
- 206/206 farklı fiil ailesi kaynak karşılaştırmasından geçirildi: 67 aile bağımsız Gemini karşılaştırması, 139 aile NotebookLM ile kaynak PDF görseli karşılaştırması. Dil uzmanı veya telaffuz onayı değildir; yeni ses veya kaynak içeriği yayımlanmadı.
- [Görsel hikâyeler ve dinleme yol haritası](docs/ROADMAP.md): ilk 32 kelime için birbirinden bağımsız dört panelli hikâyeler, farklı görsel stiller, doğruluk kontrolü ve sonradan düzenlenebilir HTML etiketleri. Hikâye pilotu ayrı kalır; 30 Aralık kare kartlarda cihazın yerel sesini çağıran deneysel dinleme eklendi.

### Kare kelime kartları (30 Aralık)

[340 kayıtlı kare kartlar](https://cisey.github.io/arapca-atolyesi/kare-kartlar.html) — 28 konu, görselli/yalın görünüm, arama, gizli anlam ve karıştırma. 313 kart için önceden üretilmiş MP3 yerel ses motoru olmadan çalar; 27 ek/kalıp bağımsız seslendirilmez. [290 kartlık MP3 sesli Anki dosyası](https://cisey.github.io/arapca-atolyesi/anki/arapca-anki-mp3-290.apkg) 266 gömülü MP3 içerir. Otomatik telaffuz henüz uzman onayı almadı; ilk biçim ve kaynak metin korunur. Önceki desteler için yedek alıp Anki’nin not türlerini birleştirme seçeneğini kullanın.

### Neyi hedefliyoruz?

- Kelimeleri ezberlemekle kalmayıp bir cümledeki işlevlerini anlayabilmek.
- Kök, fiil biçimi, şahıs ve edat ilişkilerini örnekler üzerinden öğrenmek.
- Kısa, tanıdık metinlerden daha uzun metinlere adım adım ilerlemek.
- Türkçe açıklamalar, sağdan sola düzgün Arapça gösterim, sade arayüz ve çevrimdışı kullanım.

### Kaynağımıza teşekkür

Bu öğrenme fikrine temel olan **İlim Talibi** ekibinin *Kur’an-ı Kerim’de En Sık Geçen 500 Kelime (Dilimizde olmayan 275 kelime)* başlıklı çalışmasını saygıyla anıyor, Kur’an Arapçasını öğrenmek isteyenlere sundukları emek ve katkıları için içtenlikle teşekkür ediyoruz.

Özgün kitapçığı [İlim Talibi’nin resmî dosya sayfasından](https://www.ilimtalibi.com/?Id=76296&Syf=5) edinebilir veya [resmî PDF bağlantısından doğrudan açabilirsiniz](https://www.ilimtalibi.com/FileUpload/ks438996/File/kuran_500_kelime_v3_p.pdf). Kaynak, ücretsiz erişimi ve çalışmanın yayılmasını teşvik eder; açık bir yeniden dağıtım veya değiştirme lisansı belirtmez. Kaynağın özgün PDF dosyası ve taranmış sayfaları burada dağıtılmaz; kaynak bilgileri ayrı etiketlenmiş eğitim kartlarına uyarlanmıştır. Bu proje, kaynak sahibinin resmî ürünü değildir.

**İzin durumu (27 Aralık 2026):** İlim Talibi sitesindeki bilgilerin kullanımı için izin verildi. İlim Talibi ekibine öğrenme çalışmaları ve 27 Aralık 2026 tarihinde verilen kullanım izni için teşekkür ederiz. Orijinal PDF, özel yazışmalar ve özel dosyalar dağıtılmaz. Kaynak içeriğinin hakları yazılım lisansından ayrıdır; bu izin üçüncü taraf içeriğini genel bir açık kaynak lisansına dönüştürmez.

### Belgeler

- [Kaynak ve kullanım sınırları](SOURCES.md)
- [Geliştirme ve çalışma planı](docs/ROADMAP.md)
- [Doğruluk, erişilebilirlik ve yayın kontrolleri](docs/QUALITY.md)

İçerik, dil öğrenimini destekler; meal veya tefsirin yerine geçmez. Kaynak metindeki sıklık oranları, her okuyucunun aynı oranda anlama başarısı göstereceği anlamına gelmez.

### License / Lisans

Depo, proje belgeleri ve bağımsız hazırlanmış kamuya açık öğrenme uygulamasını içerir. Bir yazılım lisansı henüz belirlenmemiştir. İleride kod için seçilecek lisans, üçüncü taraf kitapçığını, özgün tabloları, görselleri veya başka kaynaklara ait içerikleri kapsamayacaktır.


### PDF ve Anki çalışma dosyaları

Üst menüdeki PDF düğmesinden veya PDF kütüphanesinden 6 özgün, güncel A4 çalışma notu indirilebilir. Bunlar izinli eğitim uyarlamalarıdır; kaynak kitabın orijinali/taraması değildir. İndirme çevrimiçi yapılır, indirilen dosyalar çevrimdışı kullanılabilir.

**[Anki destesini indir](https://cisey.github.io/arapca-atolyesi/anki/kuranda-en-sik-gecen-kelimeler.apkg):** 340 kelime kartı, 28 konu; Arapça → Türkçe, kendini değerlendirme. Anki veya AnkiDroid uygulamasında içe aktarılır; web ilerlemesiyle eşitlenmez. Ses yoktur. İzinli çalışma uyarlaması, İlim Talibi kaynak atfı deste içinde de yer alır.

#### PDF üretimi

Yerel Python 3.11 + Playwright/Chromium ve pypdf gerektirir. `python scripts/generate_print_pdfs.py --ref HEAD --out <ayrı-çalışma-dizini>` komutu kamusal ders verisinden 6 PDF ve bütünlük manifestini üretir. HTML ara dosyaları yalnız görsel denetim içindir; özgün kaynak kitabı okumaz veya kopyalamaz. Her sayfayı gerçek PDF görüntüsünde denetleyin; yalnız 6 PDF ve manifest.json dosyasını `pdf/` dizinine aktarın. `python test_pdf.py` içerik kaynağı/blob doğrulaması, dosya boyutu/karma, sayfa sayısı, tüm kayıt kimlikleri, cevap anahtarları, klavye/menü ve tarayıcı indirmelerini kontrol eder. Ders verisi değiştiğinde PDF'leri yeniden üretmeden doğrulama başarılı olmaz.

---

<a id="en"></a>

## English

A Turkish-first personal learning-tool project that combines vocabulary practice with basic grammar, verb forms and short verse analysis to learn Qur’anic Arabic.

[**Open the live application →**](https://cisey.github.io/arapca-atolyesi/) · [Vocabulary cards](https://cisey.github.io/arapca-atolyesi/kelimeler.html#vocab) · [Square vocabulary cards](https://cisey.github.io/arapca-atolyesi/kare-kartlar.html) · [Sources and acknowledgements](SOURCES.md)

This work is free for learners; it requires no membership, paid API or advertising. The learning objective is to recognize Arabic forms through Turkish explanations and identify familiar words in verses.

### Our learning path

The interface follows the [shared design standard v1.0](https://github.com/cisey/cisey/blob/main/DESIGN_SYSTEM.md); learning-specific Arabic typography, the green palette and readable cards are preserved.

The home page shows the roadmap. Four separate sections (Vocabulary, Grammar, Review and Surah studies), the short daily lesson and the PDF library are interconnected. The review status of practiced questions is stored only in the relevant browser, using a project-specific local key. The rules and source cards remain unchanged, and answers use the existing reviewed question generator. Older course.html and PDF links are maintained; old homepage links redirect to the corresponding new page. The primary lesson screens are unchanged; on the Square Vocabulary Cards page only, local Arabic text-to-speech on the device is available experimentally.

| Section | Public status | Goal |
|---|---|---|
| Vocabulary cards | 340 cards, 28 topics, 591 source-oriented self-assessments (31 cards in both directions; 21 other TR→AR rows and 6 other AR→TR rows excluded from testing) | A broad vocabulary set, visual associations and review |
| Verbs and grammar | 206 source families (205 active), 779 form questions, 24 verb-preposition rows (33 questions), 8 grammar topics (40 questions) | Verb forms, roots, pronouns and prepositions |
| Short surahs | Al-Fātiḥah, Al-Ikhlāṣ, Al-Kawthar; 14 verses, 54 word occurrences, 43 questions | Learning in context |
| Listening | Experimental local TTS in the square cards | Awaiting specialist and physical-phone pronunciation verification |

**Status:** Personal learning packages for phases 1, 2 and 3 are ready. The listening pre-acceptance pilot for phase 4 is ready; actual Android/Windows local Arabic voice, airplane-mode operation and pronunciation verification by a qualified person have not yet been performed. The public application includes permission-based vocabulary and verb cards, original basic grammar lessons and 43 exercises for Al-Fātiḥah, Al-Ikhlāṣ and Al-Kawthar. Private study files and the source PDF are not distributed. Square cards call only the device’s local voice; audio recordings are not distributed.

### 28–29 December work notes

- Mobile study controls on vocabulary cards were made more compact; the 340-card Anki deck was published (the source and verification limitations above remain the same).
- 206/206 distinct verb families were checked against the source: 67 families through an independent Gemini comparison, 139 through comparison of the source PDF visual with NotebookLM. This was not language-specialist or pronunciation approval; no new audio or source content was published.
- [Visual stories and listening roadmap](docs/ROADMAP.md): independent four-panel stories for the first 32 words, different visual styles, accuracy checks and editable HTML labels. The story pilot remains separate; experimental listening using the device’s local voice was added to square cards on 30 December.

### Square vocabulary cards (30 December)

[340 square cards](https://cisey.github.io/arapca-atolyesi/kare-kartlar.html) — 28 topics, visual/plain views, search, hidden meaning and shuffle. Pre-generated MP3 for 313 cards plays without the local voice engine; 27 affixes/patterns are not voiced independently. The [290-card MP3-audio Anki file](https://cisey.github.io/arapca-atolyesi/anki/arapca-anki-mp3-290.apkg) includes 266 embedded MP3s. Automatic pronunciation has not yet received specialist approval; the initial form and source text are preserved. Back up previous decks and use Anki’s note-type merging option.

### What are our goals?

- Understand words' functions in sentences, rather than simply memorizing them.
- Learn relationships between roots, verb forms, person and prepositions through examples.
- Progress step by step from short, familiar texts to longer ones.
- Turkish explanations, correct right-to-left Arabic rendering, a simple interface and offline use.

### Acknowledgement of our source

We respectfully acknowledge **İlim Talibi** and their work entitled *Kur’an-ı Kerim’de En Sık Geçen 500 Kelime (Dilimizde olmayan 275 kelime)* (*The 500 Most Frequent Words in the Qur’an, including 275 that are not in our language*), which inspired this learning project. We sincerely thank the team for their effort and contributions to learners of Qur’anic Arabic.

The original booklet can be obtained from [İlim Talibi’s official file page](https://www.ilimtalibi.com/?Id=76296&Syf=5), or opened directly via its [official PDF link](https://www.ilimtalibi.com/FileUpload/ks438996/File/kuran_500_kelime_v3_p.pdf). The source encourages free access and dissemination but does not specify an open redistribution or modification license. The original source PDF and scanned pages are not distributed here; source information has been adapted into separately labeled educational cards. This project is not the source owner’s official product.

**Permission status (27 December 2026):** Permission was granted to use information on the İlim Talibi website. We thank the İlim Talibi team for their learning materials and for the permission granted on 27 December 2026. The original PDF, private correspondence and private files are not distributed. Rights to the source content are separate from the software license; this permission does not convert third-party content into a general open-source license.

### Documentation

- [Sources and usage boundaries](SOURCES.md)
- [Development and study plan](docs/ROADMAP.md)
- [Accuracy, accessibility and publication checks](docs/QUALITY.md)

The content supports language learning; it does not replace a translation or commentary on the Qur’an. Frequency rates in the source text do not imply that every reader will achieve the same level of comprehension.

### License

The repository contains project documentation and an independently prepared public learning application. A software license has not yet been selected. Any future license chosen for the code will not cover the third-party booklet, original tables, images or other sourced material.

### PDF and Anki study files

Six original, up-to-date A4 study notes can be downloaded from the PDF button in the top menu or from the PDF library. They are permission-based educational adaptations, not the original source book or a scan of it. Downloads are performed online; downloaded files can be used offline.

**[Download the Anki deck](https://cisey.github.io/arapca-atolyesi/anki/kuranda-en-sik-gecen-kelimeler.apkg):** 340 vocabulary cards, 28 topics; Arabic → Turkish, self-assessment. Import into Anki or AnkiDroid; it does not synchronize with web progress. There is no audio. The permission-based study adaptation includes attribution to İlim Talibi within the deck.

#### PDF generation

Requires local Python 3.11 + Playwright/Chromium and pypdf. The command `python scripts/generate_print_pdfs.py --ref HEAD --out <separate-working-directory>` produces 6 PDFs and an integrity manifest from public lesson data. Intermediate HTML files are for visual review only; they do not read or copy the original source book. Check every page in its actual PDF rendering; transfer only the 6 PDFs and manifest.json to the `pdf/` directory. `python test_pdf.py` checks the content source/blob, file size/hash, page count, every record ID, answer keys, keyboard/menu operation and browser downloads. When lesson data changes, verification fails until the PDFs are regenerated.
