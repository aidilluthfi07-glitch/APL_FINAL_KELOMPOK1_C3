# Pemetaan Hasil UTS Kelompok 1 ke Laporan Final Project

Dokumen ini menjadi jembatan konsistensi antara `UTS_II_Kelompok01 (1).pdf` (**Kelas C3, Kelompok 1**) dan struktur laporan Final Project ADD 3.0.

| Bagian UTS | Isi di UTS Kelompok 1 | Bagian Laporan Final | Pemetaan ID & Tindak Lanjut |
|------------|------------------------|----------------------|-----------------------------|
| Cover & 1.1–1.4 (`U1`) | Layanan pembayaran biaya pendidikan UMI, 4 komponen inti (`BillingInfoService`, `PaymentGatewayService`, `PaymentCallbackService`, `PaymentHistoryService`), masalah biaya admin ganda Rp5.000–Rp9.500, 4 stakeholder | BAB I (1.1–1.3) | Perbaiki typo cover *"UNIVERSITAS ILMU KOMPUTER"* menjadi **Universitas Muslim Indonesia**; lampirkan gambar asli Bukti 1 & 2 (disensor) di `bukti/data-observasi/` (`T02`) |
| 1.5 & BAB II (`U2`) | `ASR-1`–`ASR-3` & `SK-1`–`SK-3` (6 elemen) | BAB II (2.1–2.5, khusus `U2` di 2.2) | `SK-1`/`ASR-1` → `QA-01`, `SK-2`/`ASR-2` → `QA-02`, `SK-3`/`ASR-3` → `QA-03`; lengkapi `UC-01`–`UC-04`, `CON-01`–`CON-02`, `CRN-01`–`CRN-02` (`T03`–`T06`) |
| BAB III (`U3`) | *Use an Intermediary*, *Adhere to Standards & Orchestrate*, *Manage Event Arrival* | BAB III Langkah 4 | Bandingkan ≥ 2 alternatif konsep per driver pada `iterasi-1.md`–`iterasi-3.md` (`T07`–`T09`) |
| BAB III (`U4`) | *Adapter/Microkernel Plug-in* & *Event-Driven / Publish-Subscribe* | BAB III Langkah 4–6 & BAB IV (4.2) | Lengkapi diagram gaya/pola arsitektur terpisah & **minimal 3 pola desain** beserta *class diagram*-nya (`T20`–`T24`) |
| BAB IV (`U5`) | Tanggung jawab 4 komponen & alur transaksi QRIS 5 langkah *(diagram masih placeholder)* | BAB IV (4.1–4.3) | Buat seluruh diagram 4+1 views (UML 2.5.1), *Context Diagram*, *Utility Tree*, *Blueprint*, serta narasi cloud (`T10`–`T19`, `T25`) |
| BAB V (`U6`) | Utility tree, skor berbobot Alt A (`2,45/5,00`) vs Alt B (`4,55/5,00`), `SP-1`, `TP-1`, `R-1`, `R-2`, `NR-1` | BAB V (5.1) | Bedakan tegas antara **target rancangan** dan **hasil pengukuran aktual**; tambahkan bukti uji/simulasi (`T28`) |
| BAB V & Lampiran (`U7`) | `ADR-01` (Adapter QRIS/SNAP BI) & `ADR-02` (Async Message Broker) | BAB V (5.2–5.3) & folder `/adr` | `ADR-01` → `ADR-001`, `ADR-02` → `ADR-002`; lengkapi `evaluasi/matriks-pelacakan.md` (`T26`, `T27`) |
