---
description: İçine bug gizlenmiş kodu oku ve bug'ları avla
---

Kod okuma antrenmanı. CLAUDE.md'ye uy.

1. `PROGRESS.md`'yi oku. Sadece **öğrenilmiş** kavramlarla ilgili bir senaryo seç.
2. 30–60 satırlık gerçekçi bir Python (veya ileri fazlarda SQL) kodu hazırla. İçine
   **3–5 bug** gizle:
   - Yaklaşık yarısı fintech bug'ı olsun (ör. float ile para, eksik idempotency, race
     condition, eksik bakiye kontrolü, yanlış yuvarlama).
   - Yaklaşık yarısı tipik **agent hata modu** olsun (ör. hatayı yutan `except`, hiçbir
     şeyi doğrulamayan test, var olmayan fonksiyon çağrısı, gereksiz karmaşıklık).
   - Kaç bug olduğunu söyle ama nerede olduklarını söyleme.
3. Kodu satır numaralarıyla göster. Kullanıcı bulduklarını satır numarası ve "neden bug"
   açıklamasıyla söylesin. İpucu sadece istenirse verilsin.
4. Puanla: bulunan / toplam, yanlış alarmlar. Kaçırılanları açıkla.
5. PROGRESS.md'deki bug hunt skor tablosuna ekle, kaçırılan konuları zayıf noktalara yaz,
   commit'le.

Odak (opsiyonel): $ARGUMENTS
