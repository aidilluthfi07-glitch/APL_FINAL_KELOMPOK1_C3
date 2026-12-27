# Iterasi ADD 3.0 — Iterasi 1: Dekomposisi Sistem & Pemutusan *Tight Coupling*

- **Tanggal:** 27 Desember 2026 *(konsolidasi dari UTS 11 November 2026)*
- **PIC:** Aidil Luthfi (`A1` — `13020240291`)
- **Rujukan hasil sebelumnya:** Langkah 1 (`01-driver-arsitektur.md`)

## Langkah 2. Tujuan Iterasi & Driver Terpilih
- **Tujuan iterasi:** Menetapkan struktur keseluruhan sistem ke dalam 4 komponen inti dan memutus ketergantungan kaku (*tight coupling*) pada satu bank VA agar kanal baru mudah dipasang.
- **ID driver & alasan pemilihan:** `UC-01`, `UC-02`, `QA-01` (*Modifiability*, `(H, M)`), `CON-02` (kompatibilitas VA eksisting). Dipilih pertama karena menentukan batas modul utama sebelum integrasi protokol eksternal dan optimasi beban puncak.

## Langkah 3. Elemen yang Disempurnakan
| Elemen | Kondisi Awal / Alasan Dipilih |
|--------|-------------------------------|
| Sistem Layanan Pembayaran UMI (keseluruhan) | Awalnya *tightly coupled* ke API VA satu bank mitra; perlu dipisah menjadi 4 layanan dengan batas tanggung jawab jelas. |
| `PaymentGatewayService` | Titik utama penyebab masalah *tight coupling* yang menghambat penambahan kanal bebas biaya. |

## Langkah 4. Konsep Desain & Alternatif (>= 2 per Driver)
| Driver | Alternatif | Kelebihan | Kekurangan | Pilihan |
|--------|------------|-----------|------------|---------|
| `QA-01` | Opsi A: *Host-to-Host Point-to-Point* langsung ke masing-masing bank (Alt A UTS) | Sederhana di awal, tanpa lapisan perantara (skor biaya `4/5`). | Sulit dimodifikasi (skor `2/5`), berisiko merusak modul tagihan/riwayat saat tambah bank baru. | Tidak |
| `QA-01` | Opsi B: *Use an Intermediary* via *Adapter / Microkernel Plug-in Pattern* (Alt B UTS) | Modul inti terisolasi (`0` baris ubah), tambah kanal baru *plug-and-play* `<= 3 hari kerja` (skor *Modifiability* `5/5`). | Tambahan *indirection overhead* mikro `~10–25 ms` & upaya desain kontrak antarmuka awal. | **Dipilih** |

**Rasional pilihan, asumsi, dan dampak ke driver lain:**
Opsi B dipilih karena skor evaluasi berbobot UTS menunjukkan keunggulan mutlak (`4,55` vs `2,45`) dan menyelesaikan akar masalah `QA-01` serta menjaga non-risiko `NR-1` pada `BillingInfoService`. Dampak positif ke `QA-02`: membuka ruang terpisah untuk memasang `QRIS / SNAP BI Adapter` pada Iterasi 2.

## Langkah 5. Instansiasi Elemen, Tanggung Jawab, dan Antarmuka
| Elemen | Tanggung Jawab | Antarmuka / Kontrak |
|--------|----------------|---------------------|
| `BillingInfoService` | Menampilkan rincian tagihan murni dari `Database Akademik & Billing UMI`. | `getActiveBill(nim)` -> rincian nominal murni |
| `PaymentGatewayService` | Mengorkestrasi penerbitan instrumen bayar melalui kontrak *Adapter*. | `createPaymentInstrument(billId, channel)` |
| `PaymentCallbackService` | Menerima *webhook* pembayaran dan memvalidasi pelunasan. | `handleCallback(payload, signature)` |
| `PaymentHistoryService` | Menyimpan riwayat transaksi lunas & membuka akses KRS. | `recordPaidAndUnlockKRS(event)` |

## Langkah 6. Sketsa View & Keputusan Desain
- **Rujukan visual:** `[Akan ditautkan ke Gambar 4.2 Blueprint / Gambar 4.5 Component Diagram dari A4]`

| Keputusan / Lokasi | Driver | Rasional / Asumsi | ID ADR |
|--------------------|--------|-------------------|--------|
| Pemisahan 4 komponen inti + kontrak *Adapter* di `PaymentGatewayService` | `QA-01`, `UC-01`, `UC-02` | Menjaga *low coupling* & *plug-and-play* kanal bayar | `ADR-001` |

## Langkah 7. Analisis & Tinjauan
| Driver | Status | Bukti / Alasan | Risiko / Tindak Lanjut |
|--------|--------|----------------|------------------------|
| `QA-01` | Sebagian | Kontrak antarmuka & pemisahan modul selesai; target `<= 3 hari kerja` masih berupa target rancangan. | Lanjutkan isi konkret adapter SNAP BI di **Iterasi 2** & buat *class diagram* Pola Adapter (`T22`). |
| `UC-01`, `UC-02` | Sebagian | Batas tanggung jawab sudah terdefinisi. | Lengkapi alur *webhook* & *idempotency* di Iterasi 2–3. |

**Kesimpulan iterasi & driver/elemen untuk iterasi berikutnya:**
Kerangka 4 komponen dan pola *Adapter* sudah terbentuk. Iterasi 2 menyempurnakan isi `QRIS / SNAP BI Adapter`, `Virtual Account Multi-Bank Adapter`, dan translasi *webhook* di `PaymentCallbackService`.
