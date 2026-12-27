# Pemetaan 4+1 Architectural Views & Rancangan Cloud (BAB IV: 4.1 & 4.3)

- **Tanggal:** 27 Desember 2026
- **PIC:** Aidil Luthfi (`A1` — `13020240291`)
- **Rujukan:** `ADR-001`, `ADR-002`, `add-iterations/01-driver-arsitektur.md`, `diagrams/README.md`

## 4.1 Pemetaan 4+1 Architectural Views
| View | Diagram / Artefak | Nomor Gambar | PIC | Status |
|------|-------------------|--------------|-----|--------|
| Logical View | Class Diagram | Gambar 4.4 | `A4` | Tunda (`T12`) |
| Development View | Component & Package Diagram | Gambar 4.5, 4.6 | `A4` | Tunda (`T16`, `T17`) |
| Process View | Sequence, Activity, State Machine Diagram | Gambar 4.7, 4.8, 4.9 | `A3` | Selesai (`T13`–`T15`) |
| Physical View | Deployment Diagram | Gambar 4.10 | `A4` | Tunda (`T18`) |
| +1 Scenario View | Use Case Diagram | Gambar 4.3 | `A4` | Tunda (`T11`) |
| Ikhtisar (Non-UML) | Context Diagram, Blueprint, Utility Tree | Gambar 4.1, 4.2, 2.1 | `A4` / `A1` | Sebagian (`T05` selesai) |

## 4.3 Pemetaan Komponen dan Alokasi Cloud
| Komponen | Provided Interface | Required Interface | Model Cloud / Node |
|----------|--------------------|--------------------|--------------------|
| `BillingInfoService` | `getActiveBill(nim)` | Koneksi `Database Akademik & Billing UMI`, *subscribe* `payment.success` | PaaS / Container Compute |
| `PaymentGatewayService` | `createPaymentInstrument(billId, channel)` | `QRIS / SNAP BI Adapter`, `Virtual Account Multi-Bank Adapter` | PaaS / Container Compute |
| `PaymentCallbackService` | `handleCallback(payload, signature)` | `verifySignature(RSA-SHA256)`, *publish* ke `Message Broker / Queue` | PaaS / Container Compute (di belakang API Gateway / HTTPS) |
| `PaymentHistoryService` | `recordPaidAndUnlockKRS(event)` | *subscribe* `payment.success`, `Database Akademik & Billing UMI` | PaaS / Container Compute (*auto-scaling* worker) |
| `Message Broker / Queue` | Topic/Queue `payment.success` | Storage antrean persisten | Managed Service (PaaS — RabbitMQ/Kafka) |
| `Database Akademik & Billing UMI` | SQL / Query tagihan & riwayat | *Unique constraint* `transaction_id` | Managed DB / Server Kampus (IaaS/PaaS) |
| `Jaringan QRIS Nasional / SNAP BI` | Open API QRIS & Webhook | OAuth 2.0 & RSA-SHA256 | Layanan Eksternal (SaaS / Open API) |
| `Mitra Perbankan / Payment Aggregator` | Open API VA & Webhook | Kontrak keamanan bank mitra | Layanan Eksternal (SaaS / Open API) |

### Dampak Kualitas, Biaya, Keamanan, dan Operasi
- **Kualitas:** Pemisahan *compute* dan `Message Broker / Queue` menjaga target `QA-03` (`50 TPS`, `<= 5 detik P95`, *loss* `0%`) serta mendukung *auto-scaling* pekerja konsumen untuk mitigasi sensitivitas `SP-1`. *(Catatan: uji aktual `T28` masih berupa simulasi lokal `k6` + `mock_api.py` dengan P95 `6,33 ms`, bukan pengukuran produksi cloud.)*
- **Biaya:** Penambahan *managed* `Message Broker / Queue` menambah beban infrastruktur (selaras skor biaya `3/5` pada evaluasi UTS `5.2`), namun sepadan dengan target penghematan biaya admin lintas bank bagi mahasiswa (`Rp5.000–Rp9.500` -> **Rp0**).
- **Keamanan:** Komunikasi eksternal wajib memakai TLS/HTTPS, tanda tangan digital `RSA-SHA256`, autentikasi `OAuth 2.0`, penyimpanan *secret/key* terkelola, serta jadwal rotasi sertifikat berkala (`CON-01`, `CRN-02`).
- **Operasi:** Diperlukan *centralized logging*, pemantauan panjang antrean broker (*queue depth*), *unique constraint* pada `transaction_id` (`R-2`), dan *health check* otomatis untuk memicu *fallback* ke `Virtual Account Multi-Bank Adapter` saat gangguan *switching* QRIS (`R-1`).
