# Matriks Pekerjaan Kelompok (Lampiran C)

- **Tanggal Pembaruan:** 28/12/2026
- **Verifikator (Koordinator):** Aidil Luthfi (`13020240291` / A1)

**Definisi Status:**
- `Selesai` = target keluaran tercapai dan ada bukti yang dapat diperiksa (file, gambar, commit, atau hasil uji).
- `Tunda` = belum tuntas, masih dapat dilanjutkan (wajib isi alasan, tindak lanjut, dan target baru).
- `Gagal` = target tidak tercapai pada batas waktu atau tidak dapat diteruskan.

| ID | Item / Topik | PIC | Status | Bukti / Keluaran | Alasan / Tindak Lanjut |
|----|--------------|-----|--------|------------------|------------------------|
| T01 | Konteks dan stakeholder | A1 | Selesai | `README.md`, `docs/pemetaan-uts-ke-final.md` | Identitas kelompok, 4 komponen inti, konvensi ID, dan pemetaan UTS sudah ditetapkan |
| T02 | Bukti observasi / wawancara | A1 | Selesai | `bukti/README.md`, `bukti/data-observasi/` | Bukti 1 (Portal Tagihan UMI) & Bukti 2 (Struk Lintas Bank) yang disensor sudah diunggah |
| T03 | Kebutuhan fungsional (`UC-01`–`UC-04`) | A1 | Selesai | `add-iterations/01-driver-arsitektur.md` (2.1) | Selaras dengan Use Case Diagram (`T11`) |
| T04 | Skenario atribut kualitas (`QA-01`–`QA-03`) | A1 | Selesai | `add-iterations/01-driver-arsitektur.md` (2.2) | Target rancangan lengkap 6 elemen; bukti uji simulasi lokal dilacak di `T28` |
| T05 | Utility tree dan prioritas | A1 | Selesai | `add-iterations/01-driver-arsitektur.md` (2.2b), `diagrams/export/00-konteks-dan-utility/gambar-2-1-utility-tree.svg` | Sumber editable di `diagrams/src/gambar-2-1-utility-tree.drawio` |
| T06 | Kendala, concern, driver (`CON`, `CRN`) | A1 | Selesai | `add-iterations/01-driver-arsitektur.md` (2.3–2.5) | Digunakan sebagai acuan iterasi ADD 1–3 |
| T07 | Iterasi ADD 1 (`QA-01`, `CON-02`) | A1 | Selesai | `add-iterations/iterasi-1.md` | Dekomposisi 4 komponen inti & pola *Adapter* (`ADR-001`) |
| T08 | Iterasi ADD 2 (`QA-02`, `CON-01`) | A1 | Selesai | `add-iterations/iterasi-2.md` | Interoperabilitas QRIS/SNAP BI & *fallback* VA (`ADR-001`) |
| T09 | Iterasi ADD 3 (`QA-03`, `CRN-01`, `CRN-02`) | A5 | Selesai | `add-iterations/iterasi-3.md` | Iterasi ADD 3 Langkah 2–7: *Async Message Broker* (`ADR-002`) & *idempotency* |
| T10 | Diagram konteks | A4 | Selesai | `diagrams/src/gambar-4-1-konteks.drawio`, `diagrams/export/00-konteks-dan-utility/gambar-4-1-konteks.svg` | Diagram konteks selesai diunggah; catatan minor: rapikan halaman draf & typo label saat finalisasi PDF (`T30`) |
| T11 | Use case diagram | A4 | Selesai | `diagrams/src/gambar-4-3-use-case.drawio`, `diagrams/export/01-uml-4plus1/gambar-4-3-use-case.svg` | Sesuai `UC-01`–`UC-04` & notasi UML 2.5.1 |
| T12 | Class diagram | A4 | Selesai | `diagrams/src/gambar-4-4-class.drawio`, `diagrams/export/01-uml-4plus1/gambar-4-4-class.svg` | Struktur kelas & `transactionId {unique}` selesai; samakan penamaan operasi dengan Sequence (`T13`) di narasi laporan (`T30`) |
| T13 | Sequence diagram | A3 | Selesai | `diagrams/src/gambar-4-7-sequence.puml`, `diagrams/export/01-uml-4plus1/gambar-4-7-sequence.svg` | Alur QRIS bebas biaya selaras dengan 4 komponen inti, `ADR-001`, `ADR-002` (`Message Broker / Queue`), dan `idempotency` |
| T14 | Activity diagram | A3 | Selesai | `diagrams/src/gambar-4-8-activity.puml`, `diagrams/export/01-uml-4plus1/gambar-4-8-activity.svg` | Tiga swimlane (`Mahasiswa`, `Sistem UMI`, `Jaringan QRIS Nasional / SNAP BI`) mencakup cabang berhasil, gagal, dan duplikat |
| T15 | State machine diagram | A3 | Selesai | `diagrams/src/gambar-4-9-state-machine.puml`, `diagrams/export/01-uml-4plus1/gambar-4-9-state-machine.svg` | Objek tunggal `Tagihan / Transaksi Pembayaran` dengan format transisi `event [guard] / effect` sesuai UML 2.5.1 |
| T16 | Component diagram | A4 | Selesai | `diagrams/src/gambar-4-5-component.drawio`, `diagrams/export/01-uml-4plus1/gambar-4-5-component.svg` | 4 komponen inti + provided/required interface |
| T17 | Package diagram | A4 | Selesai | `diagrams/src/gambar-4-6-package.drawio`, `diagrams/export/01-uml-4plus1/gambar-4-6-package.svg` | 9 paket aplikasi terpisah dari node deployment |
| T18 | Deployment diagram | A4 | Selesai | `diagrams/src/gambar-4-10-deployment.drawio`, `diagrams/export/01-uml-4plus1/gambar-4-10-deployment.svg` | Node server, `Docker`, `RabbitMQ`, `db_akademik_billing`, & protokol keamanan |
| T19 | Blueprint arsitektur | A4 | Selesai | `diagrams/src/gambar-4-2-arsitektur.drawio`, `diagrams/export/00-konteks-dan-utility/gambar-4-2-arsitektur.svg` | Blueprint arsitektur selesai diunggah; catatan minor: perbaiki typo nama komponen saat finalisasi PDF (`T30`) |
| T20 | Gaya arsitektur terpilih | A5 | Selesai | `diagrams/src/gambar-4-11-gaya-arsitektur.puml`, `diagrams/export/02-gaya-dan-pola/gambar-4-11-gaya-arsitektur.svg` | Gaya hibrida *Service-Oriented / Modular Layanan + Event-Driven* lengkap dengan legenda (terpisah dari Gambar 4.2 & 4.10) |
| T21 | Pola arsitektur terpilih | A5 | Selesai | `diagrams/src/gambar-4-12-pola-arsitektur.puml`, `diagrams/export/02-gaya-dan-pola/gambar-4-12-pola-arsitektur.svg` | Pola *Microkernel / Plugin–Adapter* (`ADR-001`) & *Publish–Subscribe / Broker* (`ADR-002`) lengkap dengan legenda |
| T22 | Pola desain 1: Adapter Pattern | A5 | Selesai | `diagrams/src/gambar-4-13-pola-adapter.puml`, `diagrams/export/02-gaya-dan-pola/gambar-4-13-pola-adapter.svg` | Class diagram UML 2.5.1 *Object Adapter Pattern* (`QRISSnapBIAdapter` & `VirtualAccountMultiBankAdapter`) |
| T23 | Pola desain 2: Observer / Publish-Subscribe | A5 | Selesai | `diagrams/src/gambar-4-14-pola-pubsub.puml`, `diagrams/export/02-gaya-dan-pola/gambar-4-14-pola-pubsub.svg` | Class diagram UML 2.5.1 *Publisher–Broker–Subscriber* (topik `payment.success`, `ADR-002`) |
| T24 | Pola desain 3: Idempotent Receiver | A5 | Selesai | `diagrams/src/gambar-4-15-pola-idempotent.puml`, `diagrams/export/02-gaya-dan-pola/gambar-4-15-pola-idempotent.svg` | Class diagram UML 2.5.1 *Idempotent Receiver* berbasis `UNIQUE(transaction_id)` (`CRN-01`, `R-2`) |
| T25 | 4+1 view dan pemetaan cloud | A1 | Selesai | `docs/pemetaan-cloud-bab-iv.md` | Pemetaan 4+1 views, IaaS/PaaS/SaaS, biaya, keamanan, dan operasi |
| T26 | Evaluasi ATAM dan ADR | A1 | Selesai | `adr/ADR-001-*.md`, `adr/ADR-002-*.md`, `evaluasi/README.md` | Salin ke BAB V laporan PDF saat finalisasi (`T30`) |
| T27 | Matriks pelacakan driver | A1 | Selesai | `evaluasi/matriks-pelacakan.md` | Verifikasi ulang nomor gambar setelah seluruh diagram `T20`–`T24` diekspor |
| T28 | Pengujian aktual skenario QA | A3 | Selesai | `evaluasi/skenario-qa/mock_api.py`, `evaluasi/skenario-qa/load-test.js`, `evaluasi/skenario-qa/README.md`, `evaluasi/skenario-qa/hasil-qa03.txt`, `evaluasi/skenario-qa/statistik-mock-api.txt` | Uji beban `QA-03` simulasi lokal `k6` (50 TPS, 60 dtk, 3.000 req, P95 `6,33 ms`, HTTP gagal `0%`, *message loss* `0`, duplikat `0`); dicatat tegas bukan uji produksi |
| T29 | Repository dan bukti kontribusi | A1 | Tunda | Progres A1, A3, A4, A5 masuk | Tunggu unggahan `T20`–`T24` selesai, cek riwayat commit GitHub (A2 tidak aktif), lalu buat `FinalProject_C3_Kelompok1.txt` untuk LMS Kalam |
| T30 | Kesimpulan, referensi, finalisasi | A1 | Tunda | - | Finalisasi PDF maks 30 hal BAB I–VI, logo UMI resmi, perbaiki typo sampul UTS, tanpa placeholder, min 5 referensi IEEE |

## Rekap Status Pekerjaan
| Selesai | Tunda | Gagal | Total Item |
|---------|-------|-------|------------|
| 28 | 2 | 0 | 30 |
