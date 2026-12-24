# Final Project — Deskripsi Arsitektur Perangkat Lunak (ADD 3.0)

Repository ini berisi artefak perancangan arsitektur perangkat lunak menggunakan **Attribute-Driven Design (ADD) 3.0** sebagai kelanjutan dari Tugas Kelompok I (UTS) **Kelas C3, Kelompok 1**.

## Informasi Kelompok
- **Judul / Layanan Inti:** Layanan pembayaran biaya pendidikan: informasi tagihan, pembayaran, konfirmasi, dan riwayat pembayaran
- **Institusi:** Program Studi Teknik Informatika, Fakultas Ilmu Komputer, **Universitas Muslim Indonesia** (2026)
- **Kelas / Kelompok:** Kelas C3 | Kelompok 1
- **Jenis Proyek:** Perancangan ulang (*re-architecture / brownfield*)
- **Dosen Pengampu:** [Isi Nama Dosen]

| Kode | Nama Lengkap | Stambuk / NIM | GitHub | Kontribusi UTS |
|------|--------------|---------------|--------|----------------|
| A1 | Aidil Luthfi | 13020240291 | `@aidilluthfi07` | U1, U6, U7 |
| A2 | Putra Satria Pratama | 13020240298 | `@raputsatria` | U3 |
| A3 | Samsudin Idris Renleew | 13020220153 | `@samsudinrenleeuw-dotcom` | U2 |
| A4 | Andi Muhammad Fadel | 13020240002 | `@andifadel26` | U5 |
| A5 | Muhammad Zulfikri Renhoran | 13020220017 | `@muhzulfikrirenhoran` | U4 |

## 4 Komponen Inti (Konsisten Lintas Dokumen & Diagram)
1. `BillingInfoService` — Menampilkan rincian tagihan murni dari `Database Akademik & Billing UMI` & menerima pembaruan status `"Lunas"` asinkron.
2. `PaymentGatewayService` — Mengorkestrasi penerbitan instrumen bayar melalui sub-komponen `QRIS / SNAP BI Adapter` dan `Virtual Account Multi-Bank Adapter`.
3. `PaymentCallbackService` — Menerima *webhook* pelunasan, memverifikasi `RSA-SHA256`, menormalisasi format ke `PaymentSuccessEvent`, dan mempublikasikan ke `Message Broker / Queue`.
4. `PaymentHistoryService` — *Idempotent consumer* (cek `transaction_id` unik), menyimpan log riwayat pembayaran, dan membuka kunci akses KRS.

**Komponen Pendukung & Eksternal:** `Database Akademik & Billing UMI`, `Message Broker / Queue` (RabbitMQ/Kafka), `Jaringan QRIS Nasional / SNAP BI`, `Mitra Perbankan / Payment Aggregator`.

## Konvensi Penamaan ID (`UTS -> Final Project`)
- Use Case: `UC-01` s.d. `UC-04`
- Skenario Kualitas: `QA-01` (ex `SK-1`/`ASR-1`), `QA-02` (ex `SK-2`/`ASR-2`), `QA-03` (ex `SK-3`/`ASR-3`)
- Kendala: `CON-01`, `CON-02`
- Concern: `CRN-01`, `CRN-02`
- ADR: `ADR-001` (ex `ADR-01`), `ADR-002` (ex `ADR-02`)
- Item Pekerjaan Lampiran C: `T01`–`T30`

## Navigasi Cepat
- [Pembagian Tugas & Status (`T01`–`T30`)](TASKS.md)
- [Checklist Pemeriksaan Akhir & Standar Format](docs/CHECKLIST.md)
- [Pemetaan UTS ke Laporan Final](docs/pemetaan-uts-ke-final.md)
- [Catatan Driver & Iterasi ADD 3.0](add-iterations/)
- [Sumber & Ekspor Diagram (4+1 Views & UML 2.5.1)](diagrams/)
- [Architecture Decision Records (ADR)](adr/)
- [Evaluasi ATAM & Matriks Pelacakan](evaluasi/)
- [Bukti Studi Kasus Riil](bukti/)

## Aturan Commit (Bukti Kontribusi Individu)
Setiap anggota wajib melakukan **commit sendiri** dengan menyertakan ID tugas di pesan commit, misalnya:
- `T01: isi README identitas kelompok dan konvensi ID`
- `T11: tambah use case diagram (.puml dan .svg)`
- `T07: lengkapi langkah 2-7 iterasi ADD 1`

## Paket Pengumpulan
1. **Laporan PDF (wajib):** `FinalProject_C3_Kelompok1_PembayaranUMI.pdf` (simpan juga di `docs/laporan/`).
2. **Tautan Repository (wajib ke LMS Kalam):** `FinalProject_C3_Kelompok1.txt`.
3. **Bukti pendukung:** Screenshot Bukti 1 & 2 (data pribadi disensor) di `bukti/data-observasi/`, sketsa iterasi, dan hasil uji QA.
