# Matriks Pekerjaan Kelompok (Lampiran C)

- **Tanggal Pembaruan:** 26/12/2026
- **Verifikator (Koordinator):** Aidil Luthfi (`13020240291` / A1)

**Definisi Status:**
- `Selesai` = target keluaran tercapai dan ada bukti yang dapat diperiksa (file, gambar, commit, atau hasil uji).
- `Tunda` = belum tuntas, masih dapat dilanjutkan (wajib isi alasan, tindak lanjut, dan target baru).
- `Gagal` = target tidak tercapai pada batas waktu atau tidak dapat diteruskan.

| ID | Item / Topik | PIC | Status | Bukti / Keluaran | Alasan / Tindak Lanjut |
|----|--------------|-----|--------|------------------|------------------------|
| T01 | Konteks dan stakeholder | A1 | Selesai | `README.md`, `docs/pemetaan-uts-ke-final.md` | Identitas kelompok, 4 komponen inti, konvensi ID, dan pemetaan UTS sudah ditetapkan |
| T02 | Bukti observasi / wawancara | A1 | Selesai | `bukti/README.md`, `bukti/data-observasi/` | Bukti 1 (Portal Tagihan UMI) & Bukti 2 (Struk Lintas Bank) yang disensor sudah diunggah |
| T03 | Kebutuhan fungsional (`UC-01`–`UC-04`) | A1 | Selesai | `add-iterations/01-driver-arsitektur.md` (2.1) | Sinkronkan nanti dengan Use Case Diagram (`T11`) |
| T04 | Skenario atribut kualitas (`QA-01`–`QA-03`) | A1 | Selesai | `add-iterations/01-driver-arsitektur.md` (2.2) | Target rancangan lengkap 6 elemen; bukti uji aktual dilacak di `T28` |
| T05 | Utility tree dan prioritas | A1 | Selesai | `add-iterations/01-driver-arsitektur.md` (2.2b), `diagrams/export/00-konteks-dan-utility/gambar-2-1-utility-tree.svg` | Sumber editable di `diagrams/src/gambar-2-1-utility-tree.drawio` |
| T06 | Kendala, concern, driver (`CON`, `CRN`) | A1 | Selesai | `add-iterations/01-driver-arsitektur.md` (2.3–2.5) | Review kembali bersama tim saat menyusun iterasi ADD |
| T07 | Iterasi ADD 1 (`QA-01`, `CON-02`) | A1 | Selesai | `add-iterations/iterasi-1.md` | Dekomposisi 4 komponen inti & pola *Adapter* (`ADR-001`) |
| T08 | Iterasi ADD 2 (`QA-02`, `CON-01`) | A1 | Selesai | `add-iterations/iterasi-2.md` | Interoperabilitas QRIS/SNAP BI & *fallback* VA (`ADR-001`) |
| T09 | Iterasi ADD 3 (`QA-03`, `CRN-01`, `CRN-02`) | A5 | Selesai | add-iterations/iterasi-3.md | Lengkapi `add-iterations/iterasi-3.md` Langkah 2–7 |
| T10 | Diagram konteks | A4 | Selesai | diagram/src/gambar-4-1-konteks.drawio, diagram/export/00-konteks-dan-utility/gambar-4-1-konteks.svg | Buat sumber `.drawio`/`.puml` dan ekspor `.svg`/`.png` (beri legenda) |
| T11 | Use case diagram | A4 | Selesai | diagrams/src/gambar-4-3-use-case.drawio, diagrams/export/01-uml-4plus1/gambar-4-3-use-case.svg | Buat sesuai `UC-01`–`UC-04` & notasi UML 2.5.1 |
| T12 | Class diagram | A4 | Selesai | diagrams/src/gambar-4-4-class.drawio, diagrams/export/01-uml-4plus1/gambar-4-4-class.svg | Pastikan nama kelas/operasi konsisten dengan Sequence (`T13`) |
| T13 | Sequence diagram | A3 | Selesai | `diagrams/src/gambar-4-7-sequence.puml`, `diagrams/export/01-uml-4plus1/gambar-4-7-sequence.svg` | Alur QRIS bebas biaya selaras dengan 4 komponen inti, `ADR-001`, `ADR-002` (`Message Broker / Queue`), dan `idempotency` |
| T14 | Activity diagram | A3 | Selesai | `diagrams/src/gambar-4-8-activity.puml`, `diagrams/export/01-uml-4plus1/gambar-4-8-activity.svg` | Tiga swimlane (`Mahasiswa`, `Sistem UMI`, `Jaringan QRIS Nasional / SNAP BI`) mencakup cabang berhasil, gagal, dan duplikat |
| T15 | State machine diagram | A3 | Selesai | `diagrams/src/gambar-4-9-state-machine.puml`, `diagrams/export/01-uml-4plus1/gambar-4-9-state-machine.svg` | Objek tunggal `Tagihan / Transaksi Pembayaran` dengan format transisi `event [guard] / effect` sesuai UML 2.5.1 |
| T16 | Component diagram | A4 | Selesai | diagrams/src/gambar-4-5-component.drawio, diagrams/export/01-uml-4plus1/gambar-4-5-component.svg | Tampilkan 4 komponen inti + provided/required interface |
| T17 | Package diagram | A4 | Selesai | diagrams/src/gambar-4-6-package.drawio, diagrams/export/01-uml-4plus1/gambar-4-6-package.svg | Pisahkan paket dari node deployment |
| T18 | Deployment diagram | A4 | Selesai | diagrams/src/gambar-4-10-deployment.drawio, diagrams/export/01-uml-4plus1/gambar-4-10-deployment.svg | Tambahkan node server, Message Broker, DB, & protokol |
| T19 | Blueprint arsitektur | A4 | Selesai | diagram/src/gambar-4-2-arsitektur.drawio, diagram/export/00-konteks-dan-utility/gambar-4-2-arsitektur.svg | Gambarkan menyeluruh + legenda (non-UML baku) |
| T20 | Gaya arsitektur terpilih | A5 | Selesai | - | Buat diagram gaya terpisah dari blueprint & deployment |
| T21 | Pola arsitektur terpilih | A5 | Selesai | - | Buat diagram Microkernel/Adapter & Event-Driven terpisah |
| T22 | Pola desain 1: Adapter Pattern | A5 | Selesai | - | Buat class diagram pola Adapter (`QRIS/SNAP BI` & `VA`) |
| T23 | Pola desain 2: Observer / Publish-Subscribe | A5 | Selesai | - | Buat class diagram Publisher-Broker-Subscriber |
| T24 | Pola desain 3: Idempotent Receiver / Strategy | A5 | Selesai | - | Tentukan pola ke-3 (`CRN-01` / `R-2`) & buat class diagramnya |
| T25 | 4+1 view dan pemetaan cloud | A1 | Selesai | `docs/pemetaan-cloud-bab-iv.md` | Pemetaan 4+1 views, IaaS/PaaS/SaaS, biaya, keamanan, dan operasi |
| T26 | Evaluasi ATAM dan ADR | A1 | Selesai | `adr/ADR-001-*.md`, `adr/ADR-002-*.md`, `evaluasi/README.md` | Salin ke BAB V laporan PDF saat finalisasi (`T30`) |
| T27 | Matriks pelacakan driver | A1 | Selesai | `evaluasi/matriks-pelacakan.md` | Verifikasi ulang nomor gambar setelah diagram selesai diekspor |
| T28 | Pengujian aktual skenario QA | A3 | Selesai | `evaluasi/skenario-qa/mock_api.py`, `evaluasi/skenario-qa/load-test.js`, `evaluasi/skenario-qa/README.md`, `evaluasi/skenario-qa/hasil-qa03.txt`, `evaluasi/skenario-qa/statistik-mock-api.txt` | Uji beban `QA-03` simulasi lokal `k6` (50 TPS, 60 dtk, 3.000 req, P95 `6,33 ms`, HTTP gagal `0%`, *message loss* `0`, duplikat `0`); dicatat tegas bukan uji produksi |
| T29 | Repository dan bukti kontribusi | A1 | Tunda | Progres A1 sudah masuk | Menunggu commit A2–A5 & buat link LMS Kalam |
| T30 | Kesimpulan, referensi, finalisasi | A1 | Tunda | - | Finalisasi PDF maks 30 hal BAB I–VI, logo UMI, tanpa placeholder |

## Rekap Status Pekerjaan
| Selesai | Tunda | Gagal | Total Item |
|---------|-------|-------|------------|
| 22 | 8 | 0 | 30 |
