# Langkah 1 ADD 3.0 — Driver Arsitektur (BAB II)

## 2.1 Kebutuhan Fungsional Utama (`UC-XX`)
| ID | Use Case | Deskripsi Singkat | Alasan Arsitektural |
|----|----------|-------------------|---------------------|
| UC-01 | [Nama] | [Deskripsi] | [Dampak ke struktur/integrasi] |
| UC-02 | [Nama] | [Deskripsi] | [Dampak ke struktur/integrasi] |

## 2.2 Skenario Atribut Kualitas (`QA-XX`) — Acuan ISO/IEC 25010
Salin blok di bawah untuk setiap skenario QA.

### QA-01 — [Atribut Kualitas, mis. Kinerja]
- **Sumber target/asumsi:** [mis. Asumsi / Hasil observasi]
- **Sumber:** [Siapa/apa yang memicu stimulus]
- **Stimulus:** [Aksi/kejadian yang masuk]
- **Artefak:** [Komponen/layanan yang terkena]
- **Lingkungan:** [Kondisi normal/puncak/degradasi]
- **Respons:** [Bagaimana sistem merespons]
- **Ukuran respons:** [Target terukur, mis. latensi p95 <= 2 detik]
- **Metode pengukuran / uji:** [Prototipe / load test / penalaran]

## 2.2b Prioritas Utility Tree
*(H,H = ASR utama; sertakan file gambar utility tree di `diagrams/export/00-konteks-dan-utility/`.)*

| Atribut | Penyempurnaan | ID QA | Bisnis / Teknis (H/M/L) | Alasan |
|---------|---------------|-------|-------------------------|--------|
| [Atribut] | [Sub-atribut] | QA-01 | (H, H) | [Alasan prioritas] |

## 2.3 Kendala (`CON-XX`)
| ID | Kendala | Sumber | Dampak Desain |
|----|---------|--------|---------------|
| CON-01 | [Batasan tetap, bukan preferensi] | [Sumber] | [Dampak] |

## 2.4 Concern Arsitektural (`CRN-XX`)
| ID | Concern | Jenis | Catatan |
|----|---------|-------|---------|
| CRN-01 | [mis. Logging / error handling / modularitas] | [Umum/Internal] | [Catatan] |

## 2.5 Daftar Driver Terpadu
| ID | Jenis | Ringkasan | Prioritas | Status Awal |
|----|-------|-----------|-----------|-------------|
| QA-01 | QA | [Ringkasan] | Tinggi | Belum |
| CON-01 | Kendala | [Ringkasan] | Tinggi | Belum |
| CRN-01 | Concern | [Ringkasan] | Sedang | Belum |
