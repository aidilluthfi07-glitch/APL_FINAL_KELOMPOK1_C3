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
| T07 | Iterasi ADD 1 (`QA-01`, `CON-02`) | A2 | Tunda | - | Lengkapi `add-iterations/iterasi-1.md` Langkah 2–7 |
| T08 | Iterasi ADD 2 (`QA-02`, `CON-01`) | A2 | Tunda | - | Lengkapi `add-iterations/iterasi-2.md` Langkah 2–7 |
| T09 | Iterasi ADD 3 (`QA-03`, `CRN-01`, `CRN-02`) | A5 | Tunda | - | Lengkapi `add-iterations/iterasi-3.md` Langkah 2–7 |
| T10 | Diagram konteks | A4 | Tunda | - | Buat sumber `.drawio`/`.puml` dan ekspor `.svg`/`.png` (beri legenda) |
| T11 | Use case diagram | A4 | Tunda | - | Buat sesuai `UC-01`–`UC-04` & notasi UML 2.5.1 |
| T12 | Class diagram | A4 | Tunda | - | Pastikan nama kelas/operasi konsisten dengan Sequence (`T13`) |
| T13 | Sequence diagram | A3 | Selesai |diagrams/src/gambar-4-7-sequence.puml, diagrams/export/gambar-4-7-sequence.svg| Diagram Sequence telah dibuat menggunakan PlantUML dan hasil ekspor SVG sudah diunggah ke folder diagrams/export. |
| T14 | Activity diagram | A3 | Selesai |diagrams/src/gambar-4-8-activity.puml, diagrams/export/gambar-4-8-activity.svg| Activity Diagram telah dibuat menggunakan PlantUML dengan tiga swimlane, yaitu Mahasiswa, Sistem UMI, dan Bank/QRIS. Diagram menggambarkan alur pembayaran QRIS hingga pembukaan akses KRS, termasuk kondisi pembayaran berhasil dan gagal.iew) |
| T15 | State machine diagram | A3 | Selesai | diagrams/src/gambar-4-9-state-machine.puml, diagrams/export/gambar-4-9-state-machine.svg| State Machine Diagram telah dibuat menggunakan PlantUML. Diagram menggambarkan perubahan status tagihan mulai dari tagihan dibuat, menunggu pembayaran, verifikasi pembayaran, lunas, hingga akses KRS terbuka.w) |
| T16 | Component diagram | A4 | Tunda | - | Tampilkan 4 komponen inti + provided/required interface |
| T17 | Package diagram | A4 | Tunda | - | Pisahkan paket dari node deployment |
| T18 | Deployment diagram | A4 | Tunda | - | Tambahkan node server, Message Broker, DB, & protokol |
| T19 | Blueprint arsitektur | A4 | Tunda | - | Gambarkan menyeluruh + legenda (non-UML baku) |
| T20 | Gaya arsitektur terpilih | A5 | Tunda | - | Buat diagram gaya terpisah dari blueprint & deployment |
| T21 | Pola arsitektur terpilih | A5 | Tunda | - | Buat diagram Microkernel/Adapter & Event-Driven terpisah |
| T22 | Pola desain 1: Adapter Pattern | A5 | Tunda | - | Buat class diagram pola Adapter (`QRIS/SNAP BI` & `VA`) |
| T23 | Pola desain 2: Observer / Publish-Subscribe | A5 | Tunda | - | Buat class diagram Publisher-Broker-Subscriber |
| T24 | Pola desain 3: Idempotent Receiver / Strategy | A5 | Tunda | - | Tentukan pola ke-3 (`CRN-01` / `R-2`) & buat class diagramnya |
| T25 | 4+1 view dan pemetaan cloud | A2 | Tunda | - | Susun narasi BAB IV (IaaS/PaaS/SaaS, biaya, keamanan) |
| T26 | Evaluasi ATAM dan ADR | A1 | Selesai | `adr/ADR-001-*.md`, `adr/ADR-002-*.md`, `evaluasi/README.md` | Salin ke BAB V laporan PDF saat finalisasi (`T30`) |
| T27 | Matriks pelacakan driver | A1 | Selesai | `evaluasi/matriks-pelacakan.md` | Verifikasi ulang nomor gambar setelah diagram selesai diekspor |
| T28 | Pengujian aktual skenario QA | A3 | Selesai | evaluasi/skenario-qa/mock_api.py, evaluasi/skenario-qa/load-test.js,evaluasi/skenario-qa/README.md, evaluasi/skenario-qa/hasil-qa03.txt | Pengujian beban QA-03 telah dilakukan menggunakan k6 pada mock API dengan target 50 TPS selama 60 detik. Hasil menunjukkan 3.000 request berhasil diproses, P95 sebesar 6,33 ms, HTTP gagal 0%, dan tidak ada dropped iterations maupun message loss.` |
| T29 | Repository dan bukti kontribusi | A1 | Tunda | Progres A1 sudah masuk | Menunggu commit A2–A5 & buat link LMS Kalam |
| T30 | Kesimpulan, referensi, finalisasi | A1 | Tunda | - | Finalisasi PDF maks 30 hal BAB I–VI, logo UMI, tanpa placeholder |

## Rekap Status Pekerjaan
| Selesai | Tunda | Gagal | Total Item |
|---------|-------|-------|------------|
| 12 | 18 | 0 | 30 |
