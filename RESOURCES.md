# RESOURCES — Kaynak Kütüphanesi

Her kaynak bir derse ya da faza bağlı. Kaynağı ders sırası gelince aç; hepsini baştan
tüketmeye çalışma. Pasif izlemek "anladım" hissi verir ama anlamayı sağlamaz. Her
kaynaktan sonra benimle konuş ve anlat.

**Türler:** 📖 okuma · 🎥 video · 🧪 elle kurcalanabilen demo / açık kaynak sistem

---

## Ana kitap (tüm program boyunca)

| | Kaynak | Not |
|---|---|---|
| 📖 | **Designing Data-Intensive Applications, 2. baskı** — Martin Kleppmann & Chris Riccomini (O'Reilly, 2026) — [O'Reilly](https://www.oreilly.com/library/view/designing-data-intensive/9781098119058/) · [yazarın duyurusu](https://martin.kleppmann.com/2026/03/24/designing-data-intensive-applications-2e.html) | Fintech backend'inin "incil"i. Baştan sona okunmaz: her fazda ilgili bölümünü vereceğim. Riccomini'nin PayPal ve WePay geçmişi var, yani ödeme dünyasından geliyor. |

## Video kanalları (genel temel)

| | Kaynak | Ne için |
|---|---|---|
| 🎥 | **ByteByteGo** (YouTube, Alex Xu) — [kanalın GitHub özeti: system-design-101](https://github.com/ByteByteGoHq/system-design-101) | Kısa, görsel sistem tasarımı anlatımları. Temeller ve mülakat hazırlığı için. |
| 🎥 | **Hussein Nasser** (YouTube: "Backend Engineering Show" ve "Backend Engineering – Beginner/Intermediate/Advanced" playlist'leri) | Backend'in derinliği: HTTP, TCP, thread, veritabanı. Daha uzun ve teknik. Udemy'deki ücretli *Fundamentals of Backend Engineering* kursu opsiyonel. |

## Temeller

| | Kaynak | Ders |
|---|---|---|
| 📖 | [MDN: An overview of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Overview) | 01 — HTTP |
| 🎥 | Hussein Nasser: *The Journey of an HTTP Request to the Backend* ("Backend Engineering Show" serisinde) | 01–03 |
| 📖 | [Julia Evans — DNS çizgi romanları (wizardzines)](https://wizardzines.com/comics/life-of-a-dns-query/) | 02 — DNS |
| 🧪 | [Mess With DNS](https://jvns.ca/blog/2021/12/15/mess-with-dns/) — gerçek DNS kayıtlarını kendin oluşturup bozabildiğin oyun alanı | 02 — DNS |
| 🧪 | [The Secret Lives of Data — Raft](https://thesecretlivesofdata.com/raft/) — animasyonlu, adım adım ilerleyen demo | Faz 2–3'e hazırlık: birden çok sunucunun nasıl anlaştığı |
| 📖 | Use The Index, Luke — use-the-index-luke.com (Markus Winand) | 07 — Index |

## Ledger ve muhasebe (Faz 1)

Senin finans geçmişinin en çok işe yarayacağı yer burası.

| | Kaynak | Not |
|---|---|---|
| 📖 | **Modern Treasury — Accounting for Developers**, 3 bölüm: [I](https://moderntreasury.com/journal/accounting-for-developers-part-i) · [II](https://moderntreasury.com/journal/accounting-for-developers-part-ii) · [III](https://moderntreasury.com/journal/accounting-for-developers-part-iii) | Muhasebeyi mühendislere anlatıyor. Sen tersini yapacaksın: kendi bildiğin muhasebenin koda nasıl çevrildiğini göreceksin. Bölüm II Venmo benzeri bir uygulama için ledger kuruyor. |
| 📖 | [Modern Treasury — How to Scale a Ledger](https://www.moderntreasury.com/journal/how-to-scale-a-ledger-part-i) | Ledger büyüyünce neler zorlaşıyor? |
| 🧪 | [TigerBeetle](https://github.com/tigerbeetle/tigerbeetle) — sadece finansal işlemler için tasarlanmış bir veritabanı · [dokümanlar](https://docs.tigerbeetle.com/start/) | README'deki demoda 1. hesaptan 2. hesaba transfer yapılıyor. Veri modeli iki şeyden ibaret: hesap ve transfer, tek kuralı da "her borcun eşit bir alacağı vardır". |
| 🧪 | [Blnk](https://github.com/blnkfinance/blnk) — açık kaynak double-entry ledger (Docker ile kurulur) | Cüzdan, ödeme ve kredi ürünleri için gerçek bir ledger'ın nasıl göründüğü. |

## Idempotency ve ödemeler (Faz 1–3)

| | Kaynak | Not |
|---|---|---|
| 📖 | [Stripe — Designing robust and predictable APIs with idempotency](https://stripe.com/blog/idempotency) | Ders 01'deki "cevap gelmedi, para gitti mi?" sorununun endüstrideki çözümü. |
| 📖 | [Stripe Docs — Idempotent requests](https://docs.stripe.com/api/idempotent_requests) | Gerçek bir ödeme API'sinin bu konudaki sözleşmesi. |
| 📖 | [Brandur Leach — Implementing Stripe-like Idempotency Keys in Postgres](https://brandur.org/idempotency-keys) · [Atomic transactions](https://brandur.org/http-transactions) | Derinlemesine anlatım. |
| 🧪 | [rocket-rides-atomic](https://github.com/brandur/rocket-rides-atomic) | Yukarıdaki makalenin çalışan kodu. Agent'a kurdurup birlikte okuyacağız. |

## Exchange ve trading (Faz 4–5)

| | Kaynak | Not |
|---|---|---|
| 📖 | [Martin Fowler — The LMAX Architecture](https://www.martinfowler.com/articles/lmax.html) | Düşük gecikmeli bir finansal trading platformunun mimarisi. Matching engine dersinin ana okuması. |
| 🧪 | **exchange-core** (Java matching engine; GitHub'da `exchange-core` araması) | LMAX fikrinin açık kaynak uygulaması: order book, risk kontrolü, float kullanılmaması. GitHub'da çok sayıda kopyası var; doğru olanı fazı gelince birlikte seçeceğiz. |
| 🧪 | [intrepidkarthi/orderbook](https://pkg.go.dev/github.com/intrepidkarthi/orderbook) (Go) | Daha küçük, okunması kolay bir order book ve matching engine. |
| 📖 | [Coinbase Engineering Blog](https://www.coinbase.com/en-au/blog/landing/engineering) | Kripto borsasının gerçek dünyası: payout altyapısı, fraud, outage postmortem'leri. |

## Agentic engineering

| | Kaynak | Not |
|---|---|---|
| 📖 | Anthropic — *Building effective agents* (anthropic.com/engineering) | Agent sistemlerinin temel kalıpları. |
| 📖 | Claude Code dokümantasyonu — code.claude.com/docs | Subagent'lar, hook'lar, skill'ler, MCP, GitHub Actions. Her fazda ilgili sayfayı vereceğim. |
