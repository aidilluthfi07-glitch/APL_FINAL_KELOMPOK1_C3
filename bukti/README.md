# Indeks Bukti Studi Kasus Riil (Lampiran B)

Seluruh data pribadi (NIM, nama lengkap, nomor rekening/VA, dan nomor referensi transaksi) pada bukti di bawah ini telah disensor sebelum diunggah ke repository.

| No | Sumber Bukti | Waktu Pengambilan | Metode | Lokasi File (`data-observasi/`) | Status | Ringkasan Temuan |
|----|--------------|-------------------|--------|----------------------------------|--------|------------------|
| 1 | Halaman Tagihan Portal UMI | [Isi tanggal pengambilan] | Pengamatan langsung | `tagihan.png` | **Selesai** | `BillingInfoService` & `PaymentGatewayService` hanya menyediakan metode bayar VA bank mitra disertai biaya admin tambahan di luar tagihan pokok. |
| 2 | Struk Transfer Lintas Bank ke VA UMI | [Isi tanggal pengambilan] | Dokumentasi transaksi | `struk.png` | **Selesai** | Potongan ganda pada transaksi non-mitra ke VA UMI: biaya admin VA (Rp2.500–Rp3.000) + transfer antarbank (Rp2.500 BI-FAST / Rp6.500 *online*) = total **Rp5.000–Rp9.500**. |
