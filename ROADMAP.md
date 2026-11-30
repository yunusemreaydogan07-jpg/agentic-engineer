# ROADMAP

Hedef: Midas / Paribu / Papara tarzı bir fintech'te junior engineer seviyesinde kavram ve
mimari hakimiyeti + güçlü agentic engineering becerisi. Kod yazmadan; inşa ettirerek,
okuyarak, bozarak ve anlatarak.

Tahmini süre (tam zamanlı): **6–7 ay.**

```
                 ┌─────────────── ORTAK ÇEKİRDEK ───────────────┐
                 │ Ledger · Kimlik/KYC · Event bus · Audit · Infra │
                 └──────────────────────────────────────────────┘
                   │                  │                     │
            PAYMENTS             BROKERAGE            CRYPTO EXCHANGE
          (Papara/iyzico)         (Midas)                (Paribu)
```

Her fazın sonunda **4 kontrol**: anlatma testi · bug hunt skoru · mock interview ·
incident teşhisi. Geçilmeden sonraki faza geçilmez.

---

## Temeller (3–4 hafta)

| # | Ders | Ana kavramlar |
|---|---|---|
| 01 | Transfer butonuna bastığında ne oluyor? | client-server, request/response, HTTP, JSON, API, status code |
| 02 | İnternet yolculuğu | DNS, TCP, TLS/HTTPS, latency, timeout |
| 03 | Sunucunun içi | process, thread, concurrency, eş zamanlı istekler |
| 04 | Race condition ile tanışma | paylaşılan durum, double-spend, lock |
| 05 | Veritabanı neden var? | tablo, satır, SQL okuma (SELECT/INSERT/UPDATE), primary key |
| 06 | Transaction ve ACID | atomicity, isolation level'lar, commit/rollback |
| 07 | Index ve performans | index, sorgu planı, N+1 |
| 08 | Bir Python servisinin anatomisi | proje yapısı, bağımlılık, config, FastAPI |
| 09 | Test kavramı | unit/integration test, assertion, "testler sözleşmedir" |
| 10 | Mühendislik ekibi nasıl çalışır? | Git, branch, PR, code review, CI |
| 11 | Docker | container, image, docker compose |
| 12 | Agent hata modları | sahte testler, yutulmuş hatalar, uydurulmuş API'ler, aşırı mühendislik |

**Bitiş kriteri:** Bir transfer isteğinin telefondan veritabanına kadar yolculuğunu,
her adımda neyin bozulabileceğiyle birlikte anlatabilmek.

## Faz 0 — Kurulum
Platform reposu, Postgres, Docker Compose, CI iskeleti.
**Agentic:** CLAUDE.md tasarımı, spec yazımı, proje hafızası.

## Faz 1 — Çekirdek: Ledger
Double-entry, decimal/minor units, yuvarlama, çoklu para birimi, ACID, race condition,
locking, idempotency.
**Agentic:** test-first (testler sözleşme), hook'lar.

## Faz 2 — Çekirdek: Kimlik ve Event'ler
AuthN/AuthZ, JWT, 2FA, KYC durumları, Kafka, outbox pattern, audit log.
**Agentic:** review subagent'ları, kendi review ekibini kurmak.

## Faz 3 — Payments
Cüzdan, P2P transfer, mock EFT/FAST, kart ve PSP akışı, 3DS, webhook, state machine,
retry, saga.
**Agentic:** paralel agent'lar, worktree'ler, orchestration.

## Faz 4 — Crypto Exchange (Paribu modeli)
Order book, matching engine, maker/taker, WebSocket market data, hot/cold wallet,
mock blockchain, deposit confirmation, reorg.
**Agentic:** performans testleri, agent ile benchmark.

## Faz 5 — Brokerage (Midas modeli)
Mock broker entegrasyonu (FIX kavramı), emir yaşam döngüsü, bakiye bloke, T+1 settlement,
custody, kesirli hisse, corporate actions, USD/TRY FX.
**Agentic:** GitHub Actions ile otomatik PR review.

## Faz 6 — Risk ve Uyum
İşlem izleme (MASAK tarzı kurallar), fraud, mutabakat (reconciliation), KVKK.
**Agentic:** MCP, custom skill'ler.

## Faz 7 — Production
Kubernetes, observability (log/metric/trace), yük testi, chaos, incident simülasyonu.
**Agentic:** kendi agent ekibini paketlemek.

## Sonrası (opsiyonel modüller)
Kart issuing/processing derinliği, kredi/skorlama, ML fraud, open banking, data pipeline.
