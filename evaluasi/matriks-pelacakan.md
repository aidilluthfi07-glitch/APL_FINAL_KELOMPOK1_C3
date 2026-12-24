# Matriks Pelacakan Driver ke Keputusan, Diagram & Evaluasi

Dokumen ini menghubungkan setiap driver prioritas tinggi dari `add-iterations/01-driver-arsitektur.md` dengan iterasi ADD, ADR/keputusan, nomor gambar target (lihat `diagrams/README.md`), dan status evaluasinya.

| Driver (ID) | Prioritas | Iterasi ADD | Keputusan / ADR | Diagram Target | Evaluasi / Status | Tindak Lanjut |
|-------------|-----------|-------------|-----------------|----------------|-------------------|---------------|
| `QA-01` (*Modifiability*) | Tinggi `(H, M)` | Iterasi 1 | `ADR-001` | Gambar 4.5, 4.11, 4.12, 4.13 | `NR-1` (target rancangan) | Uji *stub adapter* (`T28`) & ekspor diagram (`T16`, `T20`–`T22`) |
| `QA-02` (*Interoperability*) | Tinggi `(H, M)` | Iterasi 2 | `ADR-001` | Gambar 4.2, 4.5, 4.7, 4.13 | `R-1` (mitigasi *fallback* VA) | Validasi *mock* JSON SNAP BI (`T28`) & ekspor diagram (`T13`, `T19`) |
| `QA-03` (*Performance*) | Sangat Tinggi `(H, H)` | Iterasi 3 | `ADR-002` | Gambar 4.5, 4.7, 4.10, 4.12, 4.14 | `SP-1`, `TP-1` (target rancangan) | *Load test* 50 TPS & *auto-scaling* (`T28`) |
| `CON-01` (SNAP BI) | Tinggi | Iterasi 2 | `ADR-001` | Gambar 4.7, 4.10 | Kepatuhan `RSA-SHA256` / `OAuth 2.0` | Jadwal rotasi sertifikat |
| `CON-02` (Biaya & VA) | Sedang | Iterasi 1–2 | `ADR-001` | Gambar 4.10 | Skor biaya 3/5; *fallback* VA tersedia | Lengkapi analisis cloud BAB IV (`T25`) |
| `CRN-01` (*Idempotency*) | Tinggi | Iterasi 3 | `ADR-002` | Gambar 4.4, 4.7, 4.15 | `R-2` (mitigasi `transaction_id` unik) | Buat *class diagram* pola 3 (`T24`) |
| `CRN-02` (Logging/Monitoring) | Sedang | Iterasi 3 | `ADR-002` | Gambar 4.6, 4.10 | Belum diuji | Masukkan ke bagian operasi cloud BAB IV (`T25`) |

*(Catatan: Nomor gambar di atas mengikuti rencana pada `diagrams/README.md` dan wajib diverifikasi ulang setelah seluruh file diagram selesai diekspor oleh `A4` & `A5`.)*
