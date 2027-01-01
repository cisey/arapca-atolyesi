# Çizgiroman yayınlama
- Onaylı, kaynakla eşleşen sözcükler ve anlamları; aynı görsel anlatımın tutarlılığı; yalnız tıklayınca oynayan doğrulanmış ses. Byte TTS v1 sesleri yalnız ticari olmayan eğitimde, lisans ve atıf ile kullanılabilir.
- Her konu için kelimeler.html içinde `data-comic-group` ile ilgili konuya tek bağlantı koy. PDF üreticisindeki `comic_topics` sözlüğüne konu kimliği ve kesin HTTPS bağlantısını ekle.
- Mevcut PDF'nin yalnız ilgili sayfasındaki boş alt bilgi alanına tıklanabilir bağlantı ekle; diğer sayfaları değiştirme. Gelecek tam üretimlerde üretici aynı bağlantıyı oluşturur. Manifest boyut/özetini ve indirme sürümünü güncelle.
- İlgili PDF sayfasını görüntüle, gerçek URI anotasyonunu ve kalan sayfaların değişmediğini kontrol et. HTML'de 320/390/1366, çevrimdışı ses, otomatik ses olmaması ve bağlantı filtrelerini test et. Önce PR/CI, sonra onaylı canlı yayın.
- İlk örnek: g5 (Nerede? / Yön Ve Konum), kelime-kartlari.pdf s.7, kayip-anahtarin-pesinde.html. İki çapraz edat örneği hikâyededir; ikinci konu sayfasına otomatik bağlanmaz.

- Çizgi Hikâyeler dizini: kullanıcının yayın onayı verdiği 12 hikâye, 143 kart ve mevcut 143 MP3. Kayıp Anahtar eski URL ve mevcut PDF s.7 bağlantısı korunur. Diğer 11 hikâyenin PDF alt bilgi bağlantıları da kaynak grup eşleştirmesiyle eklenmiştir; yalnız bu 11 alt bilgi alanı değişir. Kayıp Anahtar p.7 bağlantısı aynıdır.
- Ses/görsel bütünlüğü `media/cizgi-hikayeler-manifest.json`, kaynaklar `cizgi-hikayeler-kaynak.html` ve ByteAI tam lisans dosyası ile korunur. Yayında olmayan değerlendirme ve özel geri bildirimler kamusal pakete girmez.

- PDF bağlantıları: 31 sayfa 144 dpi raster karşılaştırması, 20 sayfa piksel/metin birebir; 11 sayfa yalnız alt bilgi bağlantı alanında değişti. 12 doğru URI ve 29 iç hedef korundu. Diğer PDF/Anki dosyaları değişmedi.
