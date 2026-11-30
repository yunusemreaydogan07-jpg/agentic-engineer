# Ders 01 — Quiz

Cevapları Claude'a sohbette ver. Claude puanlar ve zayıf noktaları PROGRESS.md'ye yazar.

1. Para neden telefonda (client) değil de sunucuda (server) hareket eder?
2. Bir HTTP isteğinin 4 parçası nedir? Kimlik bilgisi hangisinde taşınır?
3. `401`, `404` ve `422` arasındaki fark nedir? Her biri için bir transfer örneği ver.
4. Kullanıcı bakiyesi yetersizken transfer denedi. Sunucu `500` döndü. Bu doğru mu? Neden?
5. **Senaryo:** Midas uygulamasında hisse alım emri verdin, ekran 30 saniye döndü ve "Bağlantı
   hatası" yazdı. Emrin borsaya gitmiş olabilir mi? Kullanıcı olarak ne yaparsın? Peki
   mühendis olarak sistemin nasıl davranmasını isterdin?
6. **Kod okuma:** Bir sunucu kodunda önce `send_json(200, ...)` sonra `ACCOUNTS[sender] -= amount`
   yazıyor. Bu sıralama hangi yeni sorunu yaratır?
7. **Finans köprüsü:** Bu dersteki 6 adımı (al → çözümle → kimlik → doğrula → işle → cevap)
   bir şubedeki havale işlemine kendi kelimelerinle eşle.
