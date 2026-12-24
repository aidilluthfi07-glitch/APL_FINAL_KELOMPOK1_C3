# Langkah 1 ADD 3.0 — Driver Arsitektur (BAB II)

Acuan tunggal ini disusun dari `UTS_II_Kelompok01 (1).pdf` (**Kelas C3, Kelompok 1**) dan dilengkapi agar memenuhi seluruh struktur BAB II Final Project.

## 2.1 Kebutuhan Fungsional Utama (`UC-01`–`UC-04`)
| ID | Use Case | Komponen Utama | Deskripsi | Alasan Arsitektural |
|----|----------|----------------|-----------|---------------------|
| UC-01 | Lihat Tagihan Aktif | `BillingInfoService` | Mahasiswa melihat rincian nominal tagihan murni per semester dari `Database Akademik & Billing UMI`. | Harus tetap terisolasi penuh dari perubahan protokol bank mitra. |
| UC-02 | Buat Kode Bayar (QRIS / VA) | `PaymentGatewayService` | Membangkitkan instrumen bayar dinamis melalui `QRIS / SNAP BI Adapter` (Rp0) atau `Virtual Account Multi-Bank Adapter`. | Memicu kebutuhan pola *Adapter* untuk memutus *tight coupling* bank tunggal. |
| UC-03 | Terima & Validasi Webhook Pelunasan | `PaymentCallbackService` | Menerima *webhook* bank/QRIS, verifikasi `RSA-SHA256`, normalisasi ke `PaymentSuccessEvent`, kirim ke `Message Broker / Queue`. | Menentukan kebutuhan *interoperability* (SNAP BI) dan antrean asinkron 50 TPS. |
| UC-04 | Catat Riwayat & Buka Akses KRS | `PaymentHistoryService` | Mengonsumsi *event* secara idempoten (`transaction_id`), menyimpan log lunas, memperbarui status `"Lunas"`, dan membuka akses KRS. | Kritis bagi performa tenggat KRS dan keandalan anti-duplikasi transaksi. |

## 2.2 Skenario Atribut Kualitas (`QA-01`–`QA-03`) — Acuan ISO/IEC 25010

> **Catatan Kejujuran Status:** Seluruh ukuran respons di bawah adalah **target rancangan** dari dokumen UTS, bukan hasil pengukuran produksi aktual. Pengujian/simulasi aktual dilacak pada `T28`.

### QA-01 — Kemudahan Penambahan Kanal Pembayaran Baru (*Modifiability*)
*(Pemetaan dari `ASR-1` / `SK-1` UTS.)*
- **Sumber target/asumsi:** Target rancangan kelompok (UTS U2).
- **Sumber:** Tim Pengembang / UPT TI UMI (atas permintaan Bagian Keuangan UMI).
- **Stimulus:** Permintaan integrasi kanal pembayaran baru bebas biaya admin (standar QRIS atau bank mitra baru).
- **Artefak:** `PaymentGatewayService` dan `PaymentCallbackService`.
- **Lingkungan:** Tahap pengembangan dan pemeliharaan (*development time*) saat layanan semester aktif berjalan.
- **Respons:** Pengembang cukup memasang modul konektor (*adapter*) baru pada `PaymentGatewayService` dan `PaymentCallbackService` tanpa memodifikasi kode `BillingInfoService` maupun `PaymentHistoryService`.
- **Ukuran respons:** Integrasi selesai maksimal **3 hari kerja (`<= 24 jam kerja`)**, perubahan kode pada `BillingInfoService` dan `PaymentHistoryService` **0 baris kode** (risiko regresi 0%), dan *downtime* **0 menit**.
- **Metode pengukuran / uji:** Penalaran desain + simulasi penambahan *stub adapter* baru (uji `git diff`).

### QA-02 — Interoperabilitas Transaksi Lintas Bank Tanpa Biaya Admin (*Interoperability*)
*(Pemetaan dari `ASR-2` / `SK-2` UTS.)*
- **Sumber target/asumsi:** Target rancangan berbasis standar nasional Bank Indonesia (SNAP BI / QRIS) dan analisis masalah UTS (biaya admin sebelumnya Rp5.000–Rp9.500).
- **Sumber:** Mahasiswa UMI (via *mobile banking* bank non-mitra / *e-wallet*) dan `Jaringan QRIS Nasional / SNAP BI`.
- **Stimulus:** Mahasiswa meminta kode bayar lintas kanal dan melunasi tagihan kuliah dari rekening bank berbeda.
- **Artefak:** `PaymentGatewayService`, `PaymentCallbackService`, dan `BillingInfoService`.
- **Lingkungan:** Operasional normal (*normal operation*) pada periode pembayaran biaya pendidikan.
- **Respons:** `PaymentGatewayService` menerbitkan kode QRIS dinamis sesuai nominal `BillingInfoService`, lalu `PaymentCallbackService` menerima dan menerjemahkan pesan notifikasi lunas dari bank eksternal secara otomatis menjadi `PaymentSuccessEvent`.
- **Ukuran respons:** Biaya admin tambahan dan biaya transfer lintas bank mahasiswa **Rp0** (penghematan 100% dari Rp5.000–Rp9.500), serta kecocokan/keberhasilan pembacaan struktur data transaksi **`>= 99,9%`**.
- **Metode pengukuran / uji:** Validasi skema JSON/*payload* SNAP BI & uji *mock webhook* lintas bank.

### QA-03 — Kinerja Konfirmasi Status Lunas Saat Beban Puncak (*Performance*)
*(Pemetaan dari `ASR-3` / `SK-3` UTS.)*
- **Sumber target/asumsi:** Asumsi target beban puncak kelompok pada hari terakhir pembayaran KRS (UTS U2).
- **Sumber:** Server `Mitra Perbankan / Payment Aggregator` eksternal.
- **Stimulus:** Pengiriman ratusan pesan konfirmasi pelunasan (*webhook callback*) secara serentak menjelang batas akhir KRS.
- **Artefak:** `PaymentCallbackService`, `PaymentHistoryService`, dan `BillingInfoService`.
- **Lingkungan:** Beban puncak (*peak load*) hari terakhir pembayaran kuliah dengan trafik **50 transaksi per detik (50 TPS)**.
- **Respons:** `PaymentCallbackService` memvalidasi pesan lunas, membalas `HTTP 200 OK`, mempublikasikan ke `Message Broker / Queue`, lalu memperbarui status `"Lunas"` di `BillingInfoService` dan mencatat bukti di `PaymentHistoryService` untuk membuka akses KRS otomatis.
- **Ukuran respons:** Latensi pembaruan status lunas hingga KRS terbuka maksimal **5 detik untuk 95% transaksi (P95)**, dengan tingkat kehilangan pesan (*message loss rate*) **0%**.
- **Metode pengukuran / uji:** Simulasi *load test* prototipe (50 TPS) pada `T28`.

## 2.2b Prioritas Utility Tree
Skala: *(Kepentingan Bisnis, Kesulitan Arsitektural)* — `H` = High, `M` = Medium, `L` = Low. **`(H, H)` adalah ASR utama.**

| Atribut | Penyempurnaan | ID QA | Bisnis / Teknis | Alasan |
|---------|---------------|-------|-----------------|--------|
| Modifiability | Kemudahan tambah kanal baru tanpa ubah modul inti | `QA-01` | **(H, M)** | Langsung memutus *tight coupling* penyebab biaya admin ganda. |
| Interoperability | Transaksi lintas bank bebas biaya via QRIS/SNAP BI | `QA-02` | **(H, M)** | Menghapus biaya Rp5.000–Rp9.500 & menstandardisasi data bank. |
| Performance | Kecepatan konfirmasi & buka KRS saat beban puncak 50 TPS | `QA-03` | **(H, H)** | Paling berisiko memicu *bottleneck* DB & komplain saat tenggat KRS. |

## 2.3 Kendala (`CON-01`–`CON-02`)
| ID | Kendala | Sumber | Dampak Desain |
|----|---------|--------|---------------|
| CON-01 | Kepatuhan regulasi & standar keamanan nasional Bank Indonesia (SNAP BI, tanda tangan digital `RSA-SHA256`, autentikasi `OAuth 2.0`). | Regulasi eksternal Bank Indonesia | Wajib mengimplementasikan verifikasi *signature* & manajemen token di `QRIS / SNAP BI Adapter` serta `PaymentCallbackService`. |
| CON-02 | Keterbatasan efisiensi biaya infrastruktur server kampus & kebutuhan menjaga kanal VA mitra yang sudah berjalan. | Konteks operasional UPT TI UMI (`R-1`) | Harus menghindari penambahan layanan berlebihan & menyediakan *fallback* ke `Virtual Account Multi-Bank Adapter`. |

## 2.4 Concern Arsitektural (`CRN-01`–`CRN-02`)
| ID | Concern | Jenis | Catatan |
|----|---------|-------|---------|
| CRN-01 | *Idempotency* anti-duplikasi transaksi akibat *retry webhook* bank. | Internal / Reliabilitas | Ditangani dengan pengecekan `transaction_id` unik di `PaymentHistoryService` (terkait risiko `R-2`). |
| CRN-02 | *Audit logging*, pemantauan antrean pesan, dan jadwal rotasi sertifikat `RSA-SHA256`. | Umum / Operasional | Mendukung rekonsiliasi Bagian Keuangan UMI & mitigasi `SP-1` / `CON-01`. |

## 2.5 Daftar Driver Terpadu
| ID | Jenis | Ringkasan | Prioritas | Status Awal |
|----|-------|-----------|-----------|-------------|
| QA-03 | QA (ASR Utama) | Beban puncak 50 TPS, konfirmasi & KRS <= 5 dtk (P95), *loss* 0% | Sangat Tinggi `(H, H)` | Belum |
| QA-01 | QA | Tambah kanal baru <= 3 hari kerja, 0 baris ubah modul inti | Tinggi `(H, M)` | Belum |
| QA-02 | QA | Transaksi lintas bank QRIS/SNAP BI Rp0, skema >= 99,9% | Tinggi `(H, M)` | Belum |
| UC-01–UC-04 | Fungsional | Siklus tagihan -> bayar -> callback -> riwayat & buka KRS | Tinggi | Belum |
| CON-01 | Kendala | Kepatuhan SNAP BI (`RSA-SHA256`, `OAuth 2.0`) | Tinggi | Belum |
| CON-02 | Kendala | Efisiensi infrastruktur kampus & kompatibilitas VA eksisting | Sedang | Belum |
| CRN-01 | Concern | *Idempotency webhook* (`transaction_id` unik) | Tinggi | Belum |
| CRN-02 | Concern | Audit logging, monitoring antrean & sertifikat | Sedang | Belum |
