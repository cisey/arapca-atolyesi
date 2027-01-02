# Kerem’in İyilik Günü — çalışma pilotu

**Durum:** İnceleme dalı, canlıya alınmadı. İlk geliştirme Gemini tarafından, gerçek kaynak yapısı ve bağımsız inceleme bulguları verilerek üretildi. Dot kaynak ve güvenlik denetimi, entegrasyon ve testleri yürüttü.

- Mevcut 12 özgün kart, ID, ses, görsel, anlam ve hikâye değişmedi.
- Hatırla ve aç: açık ilk yanıt / bilmiyorum, isteğe bağlı görsel ipucu, cevap ve öz değerlendirme.
- Dinle ve anla: uzman onayı olmayan mevcut kelime sesleri isteğe bağlı; puanlama yok.
- Resimsiz yoklama: açık anlam, görsel, ses veya seçimli ipucu yok.
- Yerel bağımsız pilot olayları `arapca-comic-pilot-v1:event:` önekiyle deneme ve mod bazında tutulur. Ana 1/3/7 tekrar geçmişine veya Anki’ye yazılmaz; şimdilik ayrı bir pilot.
- İlk cevap değiştirilemez; görünür ve erişilebilir cevap sızıntısı engellenir. Kaydetme hatasında oturum çalışabilir.
- Mevcut tema ve servis çalışanı kullanılır. Yeni medya, hesap veya ücretli servis yok.

## Doğrulama

`node --check kerem-calis-pilot.js`; `python test_comic.py --static`; GitHub Actions üzerinde `python test_comic.py` 320/390/1366 px, çevrimdışı, açık/koyu temalar, ilk yanıt kapısı ve mod ayrımı, mevcut hikâye regresyonu.

Gerçek cihaz kabulü ve kullanıcı onayı olmadan ana dala birleştirme yapılmamalı. Öğrenme etkisi henüz ölçülmedi, sesler bağımsız uzman onaylı değildir.
