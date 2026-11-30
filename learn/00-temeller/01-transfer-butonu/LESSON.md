# Ders 01 — Transfer butonuna bastığında ne oluyor?

**Hedef:** Bir para transferinin telefondan sunucuya, sunucudan geri telefona yolculuğunu
adım adım anlamak ve bu yolculukta **neyin bozulabileceğini** ilk kez kendi gözünle görmek.

**Kavramlar:** client-server · request/response · HTTP · JSON · API · status code

---

## 1. Köprü: Şubeye giden talimat

Bankacılıktan bildiğin bir sahneyle başlayalım. Müşteri şubeye gidip havale talimatı verir:

| Şubede | Yazılımda | Terim |
|---|---|---|
| Müşteri talimat formunu doldurur | Mobil uygulama transfer isteğini hazırlar | **Client** (istemci) |
| Form standart bir formattadır (alanlar belli) | İstek standart bir formatta yazılır | **JSON** |
| Form gişeye iletilir | İstek internetten sunucuya gider | **HTTP request** |
| Gişe: kimlik kontrolü | Sunucu: "bu kişi gerçekten Alice mi?" | **Authentication** |
| Gişe: bakiye yeterli mi, alıcı hesap var mı? | İş kuralları kontrol edilir | **Validation** |
| Deftere işlenir | Bakiyeler güncellenir | **Commit** |
| Müşteriye dekont verilir | Sunucu cevap döner | **HTTP response** |
| Dekonttaki "İŞLEM BAŞARILI" / "REDDEDİLDİ" | Cevaptaki sayısal kod | **Status code** |

Gişenin yaptığı işi yapan programa **server** (sunucu) denir. Şubenin dışarıya "bana şu
formatta talimat verebilirsin" diye ilan ettiği kurallar bütününe **API** denir. API,
şubenin talimat formunun tanımıdır.

## 2. Kavramlar

**Client–server:** İş ikiye bölünür. Client (telefon) ister, server (bankanın bilgisayarı)
karar verir ve yapar. Para **her zaman server'da** hareket eder; telefon sadece ister.
Bunun nedeni güven: telefon kullanıcının elindedir ve kurcalanabilir, server ise
bankanın kontrolündedir.

**HTTP:** Client ile server'ın konuşma dili. Bir HTTP isteğinin 4 parçası vardır:

```
POST /transfer                              ← method + path: "ne yapmak istiyorum, nerede"
Authorization: Bearer alice-token           ← header: zarfın üstündeki bilgiler (kimlik vb.)
Content-Type: application/json
                                            
{"from": "alice", "to": "bob", "amount": 100}   ← body: talimatın kendisi
```

- **Method:** `GET` = bilgi oku (bakiye sorgula), `POST` = bir şey yap (transfer et).
- **Path:** sunucudaki hangi "gişeye" gidiyorum (`/transfer`, `/balances`).
- **Header:** zarfın üzerindeki bilgiler. Kimlik (token) burada taşınır.
- **Body:** asıl içerik.

**JSON:** Verinin metin olarak yazılma formatı. `{"anahtar": değer}` şeklindedir. Hem
insanlar hem programlar okuyabilir.

**Status code:** Cevabın sonucunu özetleyen sayı. Fintech'te en çok göreceklerin:

| Kod | Anlamı | Demodaki örnek |
|---|---|---|
| `200` | Başarılı | Transfer tamamlandı |
| `400` | İstek bozuk | `"amount": "abc"` |
| `401` | Kim olduğunu kanıtlayamadın | Yanlış token |
| `404` | Bulunamadı | Böyle bir hesap yok |
| `422` | İstek anlaşılır ama iş kuralına aykırı | Yetersiz bakiye |
| `500` | Sunucu tarafında bir şey patladı | (henüz yok) |

Kural: **4xx = client'ın hatası, 5xx = server'ın hatası.**

## 3. Demo — Kendi gözünle gör

Demo, oyuncak bir banka sunucusu: `demo/bank_server.py`. Sunucu her adımı ekrana yazar,
böylece isteğin içeride nereden geçtiğini izleyebilirsin.

Komutları kendin çalıştırabilirsin ya da Claude'a "demoyu çalıştır" diyebilirsin.

### Bölüm A — Normal dünya

**Terminal 1** (sunucuyu başlat, açık bırak):
```bash
python3 learn/00-temeller/01-transfer-butonu/demo/bank_server.py
```

**Terminal 2** (istekleri gönder):
```bash
curl -X POST localhost:8000/transfer -H "Authorization: Bearer alice-token" -d '{"from":"alice","to":"bob","amount":100}'
```
```bash
curl localhost:8000/balances
```

Sonra bilerek hatalı istekler gönder ve hangi adımda reddedildiklerini Terminal 1'de izle:
```bash
curl -X POST localhost:8000/transfer -H "Authorization: Bearer bob-token" -d '{"from":"alice","to":"bob","amount":100}'
```
```bash
curl -X POST localhost:8000/transfer -H "Authorization: Bearer alice-token" -d '{"from":"alice","to":"bob","amount":5000}'
```

### Bölüm B — Ağ koptuğunda

Terminal 1'de sunucuyu `Ctrl+C` ile durdur ve "çökük ağ" modunda yeniden başlat:
```bash
python3 learn/00-temeller/01-transfer-butonu/demo/bank_server.py --drop-response
```

Terminal 2'de bir transfer gönder:
```bash
curl -X POST localhost:8000/transfer -H "Authorization: Bearer alice-token" -d '{"from":"alice","to":"bob","amount":100}'
```

Cevap gelmeyecek (`Empty reply from server`). Kendini kullanıcının yerine koy: ekranda
dönen bir çark var, sonra hata çıkıyor. **Para gitti mi?** Bilmiyorsun. Ne yaparsın?
Muhtemelen tekrar basarsın. Aynı komutu bir kez daha çalıştır, sonra bakiyelere bak:
```bash
curl localhost:8000/balances
```

Terminal 1'deki log'u oku. Ne oldu?

## 4. Kod okuma soruları

`demo/bank_server.py` dosyasını aç. Cevapları Claude'a sohbette ver, burada cevap yok.

1. **Satır 19–22:** Hesaplar nerede saklanıyor? Sunucuyu kapatıp açarsan bakiyelere ne olur?
   Gerçek bir bankada bu kabul edilebilir mi?
2. **Satır 45–59:** Sunucu gelen veriyi önce ham metin olarak alıyor (`raw_body`), sonra
   JSON'a çeviriyor. Satır 56'daki `except` bloğu hangi durumda çalışır? Demoda bunu hangi
   istekle tetikleyebilirsin?
3. **Satır 61–66:** Token kontrolü neden **validation'dan önce** yapılıyor? Sırası ters
   olsaydı, kötü niyetli biri hangi bilgiyi öğrenebilirdi? (İpucu: "yetersiz bakiye" cevabı.)
4. **Satır 75 ve 81:** Satır 75 bakiyeyi kontrol ediyor, satır 81 parayı düşüyor. Bu iki
   satırın arasında çok kısa bir zaman geçiyor. Aynı anda Alice'ten **iki** transfer gelse ne
   olabilir? (Bunu Ders 04'te canlı göreceğiz, şimdilik sadece tahmin et.)
5. **Satır 80–91:** Bölüm B'deki sorunun kökü burada. Para hangi satırda hareket ediyor,
   cevap hangi satırda gidiyor? Bu sıralama neden tehlikeli? Sırayı tersine çevirmek
   (önce cevap, sonra para) sorunu çözer mi, yoksa başka bir sorun mu yaratır?
6. **Satır 20 ve 52:** Para neden `Decimal` ile tutuluyor, `100.10` gibi normal bir sayıyla
   tutulsa ne olurdu? (Tahmin et; Faz 1'de canlı göreceğiz.)

## 5. Kafana takılması gereken asıl soru

Bölüm B'de yaşadığın şey, fintech'in en temel problemlerinden biri:

> **Client bir cevap alamadığında, işlemin gerçekleşip gerçekleşmediğini bilemez.**

Ağ her zaman kopabilir: tünel, asansör, zayıf Wi-Fi, sunucu yeniden başlatma. Kullanıcı
(ya da uygulamanın kendisi) tekrar dener ve para iki kez gider. Midas'ta bir emir iki kez
iletilebilir, Paribu'da bir çekim iki kez yapılabilir.

Bunun endüstrideki çözümünün adı **idempotency**. Ona kendi dersinde geleceğiz. Şimdilik
şunu düşün: Bankacılıkta aynı çekin iki kez tahsil edilmesi nasıl engelleniyor? Bu mantık
buraya nasıl uyarlanabilir?

## 6. Özet

- Para her zaman server'da hareket eder; client sadece ister.
- Bir istek sunucuda sırayla şu adımlardan geçer: al → çözümle → kimlik doğrula →
  doğrula → işle → cevap ver.
- Her adım ayrı bir şekilde başarısız olabilir ve her başarısızlığın bir status code'u vardır.
- **En sinsi hata en sonda olur:** iş yapıldı ama haber verilemedi.

## 7. Kaynaklar

Demodan **sonra** bak; gözünle gördüğün şeyi başka bir anlatımla pekiştirmek için.
Her kaynağın yanında "neye dikkat et" notu var.

| Tür | Kaynak | Neye dikkat et |
|---|---|---|
| Yazı | MDN Web Docs: *An overview of HTTP* — developer.mozilla.org/en-US/docs/Web/HTTP/Overview | Request ve response'un parçaları; bu dersteki tabloyla karşılaştır |
| Video | ByteByteGo (YouTube): "What happens when you type a URL into your browser?" araması | Bu ders sunucunun **içini** anlattı; video **yolu** (DNS, TCP, TLS) anlatıyor. Ders 02'ye ön hazırlık |
| Yazı | Stripe Blog: *Designing robust and predictable APIs with idempotency* — stripe.com/blog/idempotency | Sadece ilk bölümleri oku. Bölüm B'de yaşadığın sorunu Stripe nasıl tarif ediyor? |
