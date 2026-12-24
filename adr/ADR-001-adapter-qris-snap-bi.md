# ADR-001: Penerapan Taktik *Use an Intermediary* dan *Adhere to Standards* melalui Pola Adapter (QRIS / SNAP BI)

*(Pemetaan dari `ADR-01` pada dokumen UTS Kelompok 1.)*

- **Status:** Diterima (*Accepted*)
- **Tanggal:** 11 November 2026 *(keputusan awal UTS; diselaraskan untuk Final Project 24 Desember 2026)*
- **Pengambil Keputusan:** Kelompok 1 — Kelas C3 (`A1`–`A5`)
- **Driver Terkait:** `QA-01` (*Modifiability*), `QA-02` (*Interoperability*), `CON-01` (SNAP BI), `CON-02` (infrastruktur & fallback VA)
- **Iterasi ADD:** Iterasi 1 & Iterasi 2 (Langkah 4 & 6)
- **Komponen Terdampak:** `PaymentGatewayService`, `PaymentCallbackService`, `BillingInfoService`, `PaymentHistoryService`

## Konteks
Pada kondisi awal layanan pembayaran biaya pendidikan UMI, `PaymentGatewayService` terhubung secara langsung (*point-to-point / tightly coupled*) ke API Virtual Account (VA) bank mitra tertentu. Kondisi ini menimbulkan dua masalah utama:
1. Mahasiswa yang membayar dari bank non-mitra menanggung beban biaya admin ganda: biaya admin VA (Rp2.500–Rp3.000) ditambah biaya transfer antarbank (Rp2.500 via BI-FAST atau Rp6.500 via transfer *online*), sehingga total mencapai **Rp5.000–Rp9.500 per transaksi**.
2. Tim pengembang (UPT TI UMI) sulit menambahkan kanal pembayaran baru bebas biaya admin tanpa membongkar kode inti yang berisiko memengaruhi `BillingInfoService` dan `PaymentHistoryService`.

## Alternatif yang Dipertimbangkan
1. **Alternatif A — Integrasi *Host-to-Host Point-to-Point* ke Banyak Bank (Skor UTS: 2,45 / 5,00):**
   - Kelebihan: Infrastruktur server kampus lebih sederhana di awal (skor biaya 4/5, terbobot 0,40).
   - Kekurangan: *Modifiability* rendah (skor 2/5, terbobot 0,60), *Interoperability* rendah / biaya admin tetap muncul (skor 2/5, terbobot 0,70), risiko regresi tinggi saat tambah bank baru.
2. **Alternatif B — *Adapter Pattern* + Standar QRIS/SNAP BI (Skor UTS: 4,55 / 5,00 — digabung dengan ADR-002):**
   - Kelebihan: *Modifiability* tinggi (skor 5/5, terbobot 1,50), *Interoperability* / eliminasi biaya admin Rp0 (skor 5/5, terbobot 1,75), komponen inti terisolasi penuh (`NR-1`).
   - Kekurangan: Tambahan *indirection overhead* mikro ~10–25 ms dan beban kepatuhan keamanan SNAP BI (`RSA-SHA256`, `OAuth 2.0`).

## Keputusan
Menerapkan taktik **Use an Intermediary**, **Adhere to Standards**, dan **Orchestrate** melalui **Adapter / Microkernel Plug-in Pattern** pada `PaymentGatewayService` dan `PaymentCallbackService`:
1. Memasang lapisan perantara (`QRIS / SNAP BI Adapter` dan `Virtual Account Multi-Bank Adapter`) di dalam `PaymentGatewayService`, sehingga `BillingInfoService` cukup mengirim nominal tagihan murni ke satu kontrak antarmuka standar.
2. Mengadopsi standar nasional **SNAP BI** dan **QRIS Dinamis** Bank Indonesia agar mahasiswa dapat membayar dari *mobile banking* bank mana pun atau *e-wallet* dengan target biaya admin **Rp0**.
3. Menormalisasi format *webhook payload* SNAP BI di `PaymentCallbackService` menjadi struktur internal seragam (`PaymentSuccessEvent`).

## Rasional
Pilihan ini mengatasi langsung akar masalah *tight coupling* pada BAB I sekaligus memenuhi target `QA-01` (`<= 3 hari kerja`, 0 baris kode berubah di modul inti, *downtime* 0 menit) dan `QA-02` (biaya admin Rp0, kecocokan skema `>= 99,9%`). *(Catatan status: angka tersebut adalah **target rancangan** dari UTS, bukan hasil pengukuran produksi aktual.)*

## Konsekuensi
- **Positif:** Target eliminasi biaya admin lintas bank (Rp0, hemat 100% dari Rp5.000–Rp9.500), isolasi regresi pada `BillingInfoService` (`NR-1`), dan kemudahan *plug-and-play* kanal baru.
- **Negatif / Risiko:**
  - *Runtime indirection overhead* ~10–25 ms per transaksi.
  - Beban kepatuhan regulasi keamanan SNAP BI (`RSA-SHA256`, manajemen token `OAuth 2.0`, pembaruan versi spesifikasi BI).
  - **Risiko `R-1`:** Ketergantungan pada jaringan *switching* QRIS nasional pihak ketiga.
- **Mitigasi:** Menyediakan jalur *fallback routing* otomatis ke `Virtual Account Multi-Bank Adapter` apabila jaringan QRIS mengalami gangguan, serta jadwal pembaruan sertifikat `RSA-SHA256` berkala.

## Rujukan
- `add-iterations/01-driver-arsitektur.md` (`QA-01`, `QA-02`, `CON-01`)
- `add-iterations/iterasi-1.md` & `add-iterations/iterasi-2.md`
- `evaluasi/README.md` (`NR-1`, `R-1`, evaluasi berbobot 4,55 vs 2,45)
- Pustaka IEEE: Bass dkk. (2021), Richards & Ford (2020), Nygard (2011), Bank Indonesia SNAP BI & QRIS (2023).
