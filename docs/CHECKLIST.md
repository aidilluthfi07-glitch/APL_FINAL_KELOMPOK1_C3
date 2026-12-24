# Checklist Akhir & Standar Teknis Laporan

## A. Daftar Periksa Sebelum Pengumpulan (12 Butir)
- [ ] 1. Tujuan desain, jenis proyek (*greenfield/brownfield/perancangan ulang*), masalah terbukti, ruang lingkup, dan stakeholder.
- [ ] 2. Use case utama dan alasan arsitektural.
- [ ] 3. Skenario QA enam bagian (*sumber, stimulus, artefak, lingkungan, respons, ukuran respons*), utility tree, dan prioritas (H,H = ASR utama).
- [ ] 4. Kendala (`CON`), concern (`CRN`), dan daftar driver terpadu.
- [ ] 5. Peta 3–4 iterasi ADD dan catatan lengkap Langkah 2–7 per iterasi.
- [ ] 6. Minimal dua alternatif konsep untuk tiap driver terpilih.
- [ ] 7. Diagram konteks, utility tree, blueprint, tujuh diagram UML inti, package diagram, dan diagram kelas >=3 pola desain.
- [ ] 8. Gambar gaya arsitektur, pola arsitektur (terpisah dari blueprint & deployment), >=3 pola desain, antarmuka komponen, dan pemetaan cloud (IaaS/PaaS/SaaS).
- [ ] 9. Evaluasi ATAM/SAAM dengan bukti, sensitivitas/trade-off, risiko/non-risiko, dan mitigasi.
- [ ] 10. Minimal 1 ADR keputusan besar di laporan **dan** di folder `/adr`; semua driver prioritas tinggi terlacak.
- [ ] 11. Kesimpulan (maks 1 halaman), daftar pustaka IEEE >=5 sumber kredibel, bukti studi kasus, dan Lampiran C terisi lengkap.
- [ ] 12. PDF maksimal 30 halaman BAB I–VI; format A4 sesuai; tanpa placeholder; cover berlogo resmi UMI & maks 6 anggota.

## B. Standar Format Laporan PDF
- **Kertas & Margin:** A4 (210 × 297 mm), portrait (landscape hanya untuk diagram lebar, tetap dihitung); margin 2 cm semua sisi.
- **Tipografi:** Isi Calibri 11 pt (spasi 1,15; jarak setelah paragraf 6 pt; rata kiri); BAB 16 pt bold; Subbab 13 pt bold; Anak subbab 11 pt bold; Cover 17–26 pt.
- **Tabel & Gambar:** Tabel Calibri 10 pt spasi tunggal (judul di atas tabel); Gambar SVG/PNG tajam dengan label >= 9 pt dan caption 9 pt di bawah gambar.
- **Nomor Halaman:** Cover tanpa angka; BAB I–VI dan lampiran memakai angka Arab.

## C. Validasi Lintas Diagram (UML 2.5.1 — OMG)
- [ ] **Use Case:** Aktor eksternal memakai *stick figure* di luar boundary; `«include»` dari base ke included; `«extend»` dari extension ke base (keduanya putus-putus).
- [ ] **Class:** Kompartemen nama/atribut/operasi, visibility, tipe, kardinalitas; komposisi di sisi *whole*; nama kelas/operasi konsisten dengan Sequence.
- [ ] **Sequence:** Lifeline berlabel, waktu atas ke bawah, pesan panggilan/return konsisten, `alt/opt/loop` ber-guard.
- [ ] **Activity:** Initial/final node, action, decision/merge, guard `[kondisi]`, swimlane bila multi-penanggung jawab.
- [ ] **State Machine:** Satu objek, status & event `[guard] / effect`, dibedakan dari aktivitas.
- [ ] **Component:** `«component»`, dependensi putus-putus ke supplier, provided/required interface bernama.
- [ ] **Deployment:** Node/`«device»`, `«executionEnvironment»`, artefak ditempatkan di node, jalur komunikasi solid berlabel protokol.
- [ ] **Package & Pola:** Dependensi paket putus-putus; jangan menyamakan paket dengan node.
- [ ] **Non-UML Baku (Context, Utility Tree, Blueprint, Gaya/Pola):** Wajib sertakan legenda dan sumber acuan.
