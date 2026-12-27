# Iterasi ADD 3.0 — Iterasi 2: Interoperabilitas Lintas Bank (QRIS / SNAP BI)

- **Tanggal:** 27 Desember 2026 *(konsolidasi dari UTS 11 November 2026)*
- **PIC:** Aidil Luthfi (`A1` — `13020240291`)
- **Rujukan hasil sebelumnya:** Iterasi 1 (`iterasi-1.md`)

## Langkah 2. Tujuan Iterasi & Driver Terpilih
- **Tujuan iterasi:** Mengintegrasikan standar nasional QRIS Dinamis / SNAP BI pada *adapter* pembayaran dan menormalisasi format *webhook* agar biaya admin lintas bank turun menjadi target **Rp0** serta format internal seragam.
- **ID driver & alasan pemilihan:** `QA-02` (*Interoperability*, `(H, M)`), `CON-01` (SNAP BI, `RSA-SHA256`, `OAuth 2.0`), `CON-02` (*fallback* ke VA), `UC-02`, `UC-03`.

## Langkah 3. Elemen yang Disempurnakan
| Elemen | Kondisi Awal / Alasan Dipilih |
|--------|-------------------------------|
| `PaymentGatewayService` | Sudah punya kontrak *Adapter* dari Iterasi 1; kini diisi sub-komponen konkret `QRIS / SNAP BI Adapter` dan `Virtual Account Multi-Bank Adapter`. |
| `PaymentCallbackService` | Perlu menerima beragam format JSON *webhook* bank/QRIS dan memvalidasi keamanan SNAP BI. |

## Langkah 4. Konsep Desain & Alternatif (>= 2 per Driver)
| Driver | Alternatif | Kelebihan | Kekurangan | Pilihan |
|--------|------------|-----------|------------|---------|
| `QA-02` | Opsi A: Tambah integrasi VA langsung ke beberapa bank non-mitra | Tidak perlu integrasi *switching* QRIS. | Biaya admin VA (`Rp2.500–Rp3.000`) & beban antarbank tetap ada bagi bank di luar daftar; biaya pemeliharaan tinggi. | Tidak |
| `QA-02` | Opsi B: *Adhere to Standards & Orchestrate* via `QRIS / SNAP BI Adapter` + normalisasi `PaymentSuccessEvent` (Alt B UTS) | Lintas bank & *e-wallet* dengan target biaya admin **Rp0**, format internal seragam (`>= 99,9%`). | Wajib mematuhi keamanan `RSA-SHA256`, `OAuth 2.0`, pembaruan regulasi BI, dan risiko gangguan *switching* (`R-1`). | **Dipilih** |

**Rasional pilihan, asumsi, dan dampak ke driver lain:**
Opsi B satu-satunya yang secara realistis menghapus biaya admin ganda `Rp5.000–Rp9.500` bagi mahasiswa dari bank mana pun. Risiko ketergantungan pada *switching* QRIS (`R-1`) dimitigasi dengan mempertahankan `Virtual Account Multi-Bank Adapter` sebagai jalur *fallback*.

## Langkah 5. Instansiasi Elemen, Tanggung Jawab, dan Antarmuka
| Elemen | Tanggung Jawab | Antarmuka / Kontrak |
|--------|----------------|---------------------|
| `QRIS / SNAP BI Adapter` | Menerbitkan kode QRIS dinamis sesuai nominal tagihan murni. | `generateDynamicQR(billId, amount)` |
| `Virtual Account Multi-Bank Adapter` | Jalur alternatif / *fallback* jika jaringan QRIS terganggu (`R-1`). | `generateVA(billId, bankCode, amount)` |
| `PaymentCallbackService` | Verifikasi tanda tangan `RSA-SHA256`, token `OAuth 2.0`, dan normalisasi *payload* ke `PaymentSuccessEvent`. | `verifySignature()`, `normalizeToEvent()` |

## Langkah 6. Sketsa View & Keputusan Desain
- **Rujukan visual:** `diagrams/export/01-uml-4plus1/gambar-4-7-sequence.svg` dan `diagrams/export/01-uml-4plus1/gambar-4-8-activity.svg` (bagian `A3`).

| Keputusan / Lokasi | Driver | Rasional / Asumsi | ID ADR |
|--------------------|--------|-------------------|--------|
| Adopsi QRIS Dinamis & SNAP BI + normalisasi `PaymentSuccessEvent` | `QA-02`, `CON-01` | Hapus biaya admin Rp0 & seragamkan struktur data lintas bank | `ADR-001` |
| Jalur *fallback* ke `Virtual Account Multi-Bank Adapter` | `CON-02`, `R-1` | Menjaga ketersediaan pembayaran jika *switching* QRIS down | `ADR-001` |

## Langkah 7. Analisis & Tinjauan
| Driver | Status | Bukti / Alasan | Risiko / Tindak Lanjut |
|--------|--------|----------------|------------------------|
| `QA-02` | Sebagian | Desain *adapter* & normalisasi selesai sesuai `ADR-001`; belum ada uji *sandbox* Bank Indonesia. | Catat keterbatasan di BAB V & uji *mock* JSON SNAP BI bila diperlukan. |
| `CON-01` | Sebagian | Spesifikasi `RSA-SHA256` & `OAuth 2.0` telah ditetapkan. | Jadwalkan rotasi sertifikat berkala pada `CRN-02`. |

**Kesimpulan iterasi & driver/elemen untuk iterasi berikutnya:**
Aspek interoperabilitas dan target biaya admin Rp0 sudah tertangani secara struktural. Iterasi 3 (`A5`) berfokus pada ASR utama `QA-03` `(H, H)` agar lonjakan 50 TPS saat tenggat KRS tidak membebani database.
