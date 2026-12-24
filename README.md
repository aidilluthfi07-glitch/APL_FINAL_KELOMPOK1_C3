# Final Project — Deskripsi Arsitektur Perangkat Lunak (ADD 3.0)

Repository ini berisi seluruh artefak perancangan arsitektur perangkat lunak menggunakan **Attribute-Driven Design (ADD) 3.0** sebagai kelanjutan dari Tugas Kelompok I (UTS).

## Informasi Kelompok
- **Judul / Layanan Inti:** [Nama Proyek / Layanan]
- **Kelompok / Kelas:** Kelompok [Nomor] | Kelas [Kelas]
- **Dosen Pengampu:** [Nama Dosen]
- **Program Studi:** Teknik Informatika, Fakultas Ilmu Komputer, Universitas Muslim Indonesia (2026)

| Kode | Nama Lengkap | Stambuk / NIM | GitHub |
|------|--------------|---------------|--------|
| A1   | [Nama]       | [NIM]         | @username |
| A2   | [Nama]       | [NIM]         | @username |
| A3   | [Nama]       | [NIM]         | @username |
| A4   | [Nama]       | [NIM]         | @username |
| A5   | [Nama]       | [NIM]         | @username |
| A6   | [Nama]       | [NIM]         | @username |

*(Hapus baris anggota yang tidak digunakan.)*

## Navigasi Cepat
- [Pembagian Tugas & Status (T01–T30)](TASKS.md)
- [Checklist Pemeriksaan Akhir & Standar Format](docs/CHECKLIST.md)
- [Pemetaan UTS ke Laporan Final](docs/pemetaan-uts-ke-final.md)
- [Catatan Driver & Iterasi ADD 3.0](add-iterations/)
- [Sumber & Ekspor Diagram (4+1 Views & UML 2.5.1)](diagrams/)
- [Architecture Decision Records (ADR)](adr/)
- [Evaluasi ATAM/SAAM & Matriks Pelacakan](evaluasi/)
- [Bukti Studi Kasus Riil](bukti/)

## Konvensi Penamaan ID
Gunakan ID yang sama di seluruh file Markdown, diagram, ADR, dan laporan PDF:
- Use Case: `UC-01`, `UC-02`, ...
- Skenario Atribut Kualitas: `QA-01`, `QA-02`, ...
- Kendala (Constraints): `CON-01`, `CON-02`, ...
- Concern Arsitektural: `CRN-01`, `CRN-02`, ...
- Architecture Decision Record: `ADR-001`, `ADR-002`, ...
- Item Pekerjaan Kelompok: `T01`–`T30` (mengikuti Lampiran C)

## Aturan Commit & Kolaborasi (Bukti Kontribusi Individu)
Dosen memeriksa riwayat kontribusi tiap anggota di repository. Pastikan setiap anggota:
1. Melakukan **commit sendiri** (bukan di-upload oleh satu orang).
2. Menulis pesan commit yang menyertakan ID tugas, misalnya:
   - `T11: tambah use case diagram (.puml dan .svg)`
   - `T07: lengkapi langkah 2-7 iterasi ADD 1`
   - `T26: tambah ADR-001 pemilihan gaya arsitektur`
3. Memperbarui status di `TASKS.md` dan melampirkan bukti (tautan file, nomor gambar, atau hash commit).
4. Memastikan data sensitif dari hasil observasi/wawancara sudah dianonimkan sebelum di-push.

## Paket Pengumpulan
1. **Laporan PDF (wajib):** `FinalProject_[Kelas]_[Kelompok]_[Layanan].pdf` (simpan juga di `docs/laporan/`).
2. **Repository (wajib):** Kirim tautan repository GitHub ke LMS Kalam dalam file teks berformat `FinalProject_[Bagian]_[Kelompok].txt`.
3. **Bukti pendukung:** Data/ringkasan observasi, sketsa iterasi, dan hasil penalaran/prototipe/pengukuran.

## Alokasi Halaman Laporan (BAB I–VI: Maksimal 30 Halaman)
| Bagian | Target | Fokus |
|--------|--------|-------|
| BAB I | 2 hal | Masalah, tujuan, ruang lingkup, stakeholder |
| BAB II | 4 hal | Driver, UC, QA (6 bagian), utility tree, kendala, concern |
| BAB III | 5 hal | Peta & catatan 3–4 iterasi ADD (Langkah 2–7) |
| BAB IV | 12 hal | 4+1 views, diagram UML 2.5.1, gaya/pola arsitektur, >=3 pola desain, cloud |
| BAB V | 5 hal | Evaluasi ATAM/SAAM, ADR, matriks pelacakan |
| BAB VI | 1 hal | Kesimpulan & rekomendasi |
| **Total** | **29 hal** | *(Cover, daftar isi/gambar/tabel, daftar pustaka IEEE >=5 sumber, & lampiran tidak dihitung)* |
