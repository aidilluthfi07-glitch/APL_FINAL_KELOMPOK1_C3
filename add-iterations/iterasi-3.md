# Iterasi ADD 3.0 — Iterasi 3

- **Tanggal:** [2026-12-27]
- **PIC:** [13020220017/Muhammad Zulfikri Renhoran]
- **Rujukan hasil sebelumnya:** Iterasi 2 (`iterasi-2.md`)

## Langkah 2. Tujuan Iterasi & Driver Terpilih
- **Tujuan iterasi:** [Merancang mekanisme antrean asinkron (asynchronous processing) dan buffering agar lonjakan beban hingga 50 TPS (transactions per second) saat tenggat KRS tidak membebani database utama, sehingga transaksi tetap diproses dengan andal tanpa timeout atau deadlock]
- **ID driver & alasan pemilihan:** [`QA-03` (*Performance / Scalability*, `(H, H)` — ASR utama), dipilih berdasarkan kesimpulan Iterasi 2 untuk melindungi database dari lonjakan lalu lintas pembayaran dan *webhook callback* saat tenggat KRS.]

## Langkah 3. Elemen yang Disempurnakan
| Elemen | Kondisi Awal / Alasan Dipilih |
|--------|-------------------------------|
| PaymentCallbackService | ada Iterasi 2 sudah dapat memvalidasi dan menormalisasi *webhook* menjadi `PaymentSuccessEvent`, namun pemrosesan lanjutan ke database masih berpotensi *blocking* / sinkron saat lonjakan 50 TPS. |
| `BillingService` / Database Tagihan | Perlu dilindungi dari lonjakan operasi *write* langsung secara bersamaan dengan menerapkan pola konsumsi antrean terkontrol (*throttled consumer*). |
| *Message Broker* (Elemen Baru) | Belum ada di Iterasi 2; diperlukan sebagai *buffer* antara `PaymentCallbackService` dan layanan pembaruan status tagihan. |

## Langkah 4. Konsep Desain & Alternatif (>= 2 per Driver)
| Driver | Alternatif | Kelebihan | Kekurangan | Pilihan |
|--------|------------|-----------|------------|---------|
| QA-03 | Opsi A: Vertical Scaling Database & Pemrosesan Sinkron | Arsitektur lebih sederhana tanpa komponen baru (*message broker*); perubahan kode minimal. | Biaya infrastruktur tinggi; tetap berisiko *connection pool exhaustion*, *row locking*, dan *timeout* saat *spike* 50 TPS. | Tidak |
| QA-03 | Opsi B: Introduce Concurrency / Async Queue (`Message Broker` + `PaymentEventConsumer`) | Meratakan beban *write* ke database (*load leveling*), waktu respons *webhook* ke bank cepat (`< 200 ms`), dan lebih tahan terhadap lonjakan trafik. | Menambah kompleksitas operasional (pemantauan antrean, *retry*, dan *Dead Letter Queue*) serta konsistensi menjadi *eventual consistency*. | Dipilih |

**Rasional pilihan, asumsi, dan dampak ke driver lain:**
[Opsi B dipilih karena paling efektif menjaga stabilitas database utama saat terjadi lonjakan 50 TPS di masa tenggat KRS tanpa membebani biaya *scaling* database secara permanen. Dampak ke `QA-02` bersifat positif karena `PaymentCallbackService` dapat segera mengembalikan respons `200 OK` ke *switching* QRIS/bank setelah event masuk antrean, mengurangi risiko *retry* berulang dari penyedia pembayaran.]

## Langkah 5. Instansiasi Elemen, Tanggung Jawab, dan Antarmuka
| Elemen | Tanggung Jawab | Antarmuka / Kontrak |
|--------|----------------|---------------------|
| PaymentCallbackService | Setelah verifikasi & normalisasi, mempublikasikan `PaymentSuccessEvent` ke antrean alih-alih menulis langsung ke DB tagihan. | publishEvent(PaymentSuccessEvent) |
| Message Broker` (`PaymentQueue` & `DLQ`) |  Menampung lonjakan *event* secara persisten, mendistribusikan ke *consumer*, dan menampung pesan gagal di *Dead Letter Queue* (`DLQ`). | enqueue(topic, payload)`, `dequeue(topic) |
| PaymentEventConsumer | Mengonsumsi *event* dengan *rate* terkendali, memastikan sifat *idempotent*, dan memperbarui status tagihan serta notifikasi mahasiswa. | consume(PaymentSuccessEvent)`, `handleRetry() |

## Langkah 6. Sketsa View & Keputusan Desain
- **File sketsa:** [diagrams/export/01-uml-4plus1/gambar-4-7-sequence.svg]

| Keputusan / Lokasi | Driver | Rasional / Asumsi | ID ADR |
|--------------------|--------|-------------------|--------|
| Adopsi *Message Broker* & `PaymentEventConsumer` untuk pemrosesan asinkron | QA-03 | Meratakan beban *write* database saat lonjakan 50 TPS pada tenggat KRS | ADR-002 |
| Penerapan *idempotency key* & `DLQ` pada *consumer | QA-03`, `QA-02 | Mencegah duplikasi pelunasan akibat *retry* dan menjamin tidak ada transaksi hilang | ADR-002 |

## Langkah 7. Analisis & Tinjauan
| Driver | Status | Bukti / Alasan | Risiko / Tindak Lanjut |
|--------|--------|----------------|------------------------|
| QA-03 | Sebagian | Desain antrean asinkron (`ADR-002`) sudah menangani pemisahan beban antara *webhook* dan database; belum dilakukan *load testing* aktual. | Lakukan uji beban (*stress test* dengan k6 / JMeter) pada skenario 50 TPS dan verifikasi latensi *eventual consistency*. |

**Kesimpulan iterasi & driver/elemen untuk iterasi berikutnya:**
[Tuliskan ringkasan.]
