# Evaluasi Arsitektur (ATAM — Ringkasan dari UTS U6)

- **Metode & Alasan:** ATAM (disederhanakan untuk ruang lingkup proyek mata kuliah; keterbatasan: belum melibatkan *stakeholder* eksternal langsung dari Bank Indonesia/UPT TI UMI dan belum ada pengukuran beban produksi nyata).
- **Ruang Lingkup:** `QA-01` `(H, M)`, `QA-02` `(H, M)`, dan ASR utama `QA-03` `(H, H)`.
- **Peserta & Tanggal:** Kelompok 1 Kelas C3 (`A1`–`A5`), 11 November 2026 *(diselaraskan 24 Desember 2026)*.
- **Artefak yang Dinilai:** `ADR-001`, `ADR-002`, `add-iterations/01-driver-arsitektur.md`, dan desain 4 komponen inti.

## Perbandingan Berbobot Dua Alternatif (UTS 5.2)
Skala penilaian 1–5.

| Kriteria | Bobot | Alternatif A (*Point-to-Point*) | Alternatif B (*Adapter* QRIS + *Async Broker*) |
|----------|-------|---------------------------------|------------------------------------------------|
| Modifiability / kemudahan tambah kanal | 30% | 2 (`0,60`) | 5 (`1,50`) |
| Interoperability / eliminasi biaya admin | 35% | 2 (`0,70`) | 5 (`1,75`) |
| Performance / beban puncak 50 TPS | 25% | 3 (`0,75`) | 4 (`1,00`) |
| Efisiensi biaya infrastruktur kampus | 10% | 4 (`0,40`) | 3 (`0,30`) |
| **Total Skor Terbobot** | **100%** | **2,45 / 5,00** | **4,55 / 5,00** |

## Analisis Skenario (SP, TP, Risiko, Non-Risiko)
| Skenario | Pendekatan / Solusi | Sensitivitas & Trade-off | Risiko & Non-Risiko |
|----------|---------------------|--------------------------|---------------------|
| `QA-01` | *Adapter Pattern* di `PaymentGatewayService` (`ADR-001`) | Tambahan *indirection overhead* ~10–25 ms | **Non-Risiko `NR-1`:** `BillingInfoService` terisolasi penuh dari perubahan kanal baru. |
| `QA-02` | `QRIS / SNAP BI Adapter` + normalisasi `PaymentSuccessEvent` (`ADR-001`) | Wajib enkripsi `RSA-SHA256`, `OAuth 2.0`, & ikuti regulasi BI | **Risiko `R-1`:** Ketergantungan *switching* QRIS (mitigasi: *fallback* otomatis ke `Virtual Account Multi-Bank Adapter`). |
| `QA-03` | `Message Broker / Queue` asinkron + *idempotent consumer* (`ADR-002`) | **`SP-1`:** latensi sensitif thd *worker concurrency* & buffer. **`TP-1`:** *webhook* `< 1 dtk` vs *eventual consistency* 1–5 dtk. | **Risiko `R-2`:** *Webhook* ganda/*retry* bank (mitigasi: pengecekan `transaction_id` unik). |

## Bukti dan Hasil per Skenario
*(Bedakan tegas antara penalaran desain, prototipe, pengukuran aktual, dan rencana uji.)*

| ID | Target Rancangan | Metode & Bukti (`skenario-qa/`) | Status Saat Ini | Tindak Lanjut |
|----|------------------|----------------------------------|-----------------|---------------|
| `QA-01` | `<= 3 hari kerja`, 0 baris ubah inti, *downtime* 0 mnt | Penalaran desain (`ADR-001`) | Target rancangan | Uji simulasi `git diff` *stub adapter* (`T28`) |
| `QA-02` | Biaya admin **Rp0**, skema `>= 99,9%` | Penalaran desain (`ADR-001`, standar SNAP BI) | Target rancangan | Validasi *mock* JSON *payload* SNAP BI (`T28`) |
| `QA-03` | 50 TPS, `<= 5 dtk (P95)`, *loss* 0% | Penalaran desain (`ADR-002`) | Target rancangan | *Load test* prototipe sederhana (`T28`) |
