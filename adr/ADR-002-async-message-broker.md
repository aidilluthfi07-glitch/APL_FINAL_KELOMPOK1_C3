# ADR-002: Penerapan Taktik *Manage Event Arrival* melalui *Asynchronous Message Broker*

*(Pemetaan dari `ADR-02` pada dokumen UTS Kelompok 1.)*

- **Status:** Diterima (*Accepted*)
- **Tanggal:** 11 November 2026 *(keputusan awal UTS; diselaraskan untuk Final Project 24 Desember 2026)*
- **Pengambil Keputusan:** Kelompok 1 — Kelas C3 (`A1`–`A5`)
- **Driver Terkait:** `QA-03` (*Performance* — ASR utama `(H, H)`), `CRN-01` (*Idempotency*), `CRN-02` (Audit logging & monitoring), `CON-02` (biaya infrastruktur kampus)
- **Iterasi ADD:** Iterasi 3 (Langkah 4 & 6)
- **Komponen Terdampak:** `PaymentCallbackService`, `Message Broker / Queue` (RabbitMQ/Kafka), `PaymentHistoryService`, `BillingInfoService`

## Konteks
Saat pembayaran lintas bank bebas biaya admin (QRIS) dibuka, ratusan mahasiswa diproyeksikan melakukan pembayaran secara serentak menjelang batas akhir pengisian Kartu Rencana Studi (KRS) dengan target beban puncak **50 transaksi per detik (50 TPS)**. Jika `PaymentCallbackService` memproses setiap *webhook* secara sinkron langsung ke `Database Akademik & Billing UMI`, basis data berisiko mengalami *bottleneck* koneksi, *timeout*, dan kehilangan pesan konfirmasi pembayaran.

## Alternatif yang Dipertimbangkan
1. **Alternatif A — Pemrosesan *Webhook* Sinkron Langsung ke Database:**
   - Kelebihan: Status langsung konsisten seketika (*strong consistency*), tanpa komponen server tambahan.
   - Kekurangan: Rentan *database bottleneck* & *timeout* pada lonjakan 50 TPS, risiko *message loss* jika *retry* bank gagal.
2. **Alternatif B — *Event-Driven / Publish-Subscribe* dengan `Message Broker / Queue` (RabbitMQ/Kafka):**
   - Kelebihan: Menahan lonjakan 50 TPS secara andal, respons *webhook* ke bank cepat (`< 1 detik`), target *message loss* 0%.
   - Kekurangan: Muncul jeda *eventual consistency* 1–5 detik (`TP-1`), biaya server tambahan untuk *Message Broker*, serta kewajiban logika *idempotent consumer* (`R-2`).

## Keputusan
Menerapkan taktik **Manage Event Arrival** yang diwujudkan dengan pola **Event-Driven / Publish-Subscribe** menggunakan `Message Broker / Queue` (RabbitMQ atau Kafka):
1. `PaymentCallbackService` berperan sebagai penerima ringan (*thin receiver*): memvalidasi tanda tangan `RSA-SHA256`, memasukkan `PaymentSuccessEvent` ke antrean, dan membalas `HTTP 200 OK` dalam `< 1 detik`.
2. `PaymentHistoryService` dan `BillingInfoService` berperan sebagai *asynchronous consumer* yang mengambil pesan dari antrean untuk mengubah status menjadi `"Lunas"` dan membuka akses KRS dalam target `<= 5 detik (P95)`.
3. Menambahkan pengecekan keunikan `transaction_id` (*idempotent consumer*) pada `PaymentHistoryService` untuk menolak pencatatan ganda akibat *retry* bank.

## Rasional
Keputusan ini menjawab ASR utama `QA-03` `(H, H)` agar pembukaan akses KRS tetap cepat dan bebas kehilangan data saat beban puncak tanpa membebani `Database Akademik & Billing UMI`. *(Catatan status: angka 50 TPS, `< 1 detik`, `<= 5 detik (P95)`, dan 0% loss merupakan **target rancangan**, yang perlu diverifikasi lewat pengujian prototipe pada `T28`.)*

## Konsekuensi
- **Positif:** Target ketahanan lonjakan 50 TPS, konfirmasi `<= 5 detik (P95)`, dan *message loss* 0% dapat dicapai dengan pemrosesan asinkron.
- **Negatif / Risiko:**
  - **Trade-off `TP-1`:** Kompromi antara respons *webhook* cepat (`< 1 detik`) dan *eventual consistency* (jeda 1–5 detik sebelum status `"Lunas"` tampil di layar mahasiswa).
  - **Sensitivitas `SP-1`:** Latensi `<= 5 detik` sangat sensitif terhadap jumlah pekerja paralel (*worker concurrency*) dan kapasitas *buffer* `Message Broker / Queue`.
  - **Risiko `R-2`:** Pengiriman *webhook* ganda (*retry* dari server bank) dapat menyebabkan pencatatan lunas ganda jika pengecekan `transaction_id` gagal/absen.
  - Biaya operasional tambahan untuk menjalankan layanan *Message Broker*.
- **Mitigasi:** Aktifkan *auto-scaling* pada pekerja konsumen `PaymentHistoryService` menjelang tenggat KRS (`SP-1`), terapkan *unique constraint* pada `transaction_id` di database (`R-2`), dan siapkan pemantauan antrean (`CRN-02`).

## Rujukan
- `add-iterations/01-driver-arsitektur.md` (`QA-03`, `CRN-01`, `CRN-02`)
- `add-iterations/iterasi-3.md`
- `evaluasi/README.md` (`SP-1`, `TP-1`, `R-2`)
- Pustaka IEEE: Bass dkk. (2021), Richards & Ford (2020), Kazman dkk. ATAM (2000), Nygard (2011).
