# T28 – Pengujian Aktual Skenario QA (QA-03)

## Tujuan
Melakukan simulasi uji beban pada prototipe callback pembayaran dengan target 50 transaksi/detik selama 60 detik. Pengujian mengamati waktu respons, kegagalan HTTP, iterasi yang tidak sempat dijalankan, dan keberhasilan simulasi pembukaan akses KRS.

## Kesesuaian dengan QA-03
- Beban target: 50 TPS.
- Durasi: 60 detik (target teoritis 3.000 iterasi).
- Target performa: P95 di bawah 5 detik.
- Target kehilangan pesan: 0%.
- Alur: callback pembayaran diterima -> diproses secara idempoten -> status LUNAS -> `krs_open: true`.

## Batasan dan kejujuran pengujian
Pengujian ini menggunakan `mock_api.py`, yaitu server tiruan lokal. Ini bukan aplikasi pembayaran UMI, tidak terhubung ke QRIS/bank, dan tidak melakukan verifikasi tanda tangan RSA-SHA256 atau OAuth 2.0. Karena itu hasil hanya menggambarkan performa prototipe mock API pada komputer yang menjalankannya, bukan performa sistem produksi.

## Isi folder
- `mock_api.py`: server tiruan yang menerima webhook.
- `load-test.js`: skrip k6 dengan laju kedatangan konstan 50 request/detik.
- `README.md`: petunjuk dan format pencatatan hasil.

## Persiapan
1. Instal Python 3.
2. Instal k6 mengikuti petunjuk resmi: https://grafana.com/docs/k6/latest/set-up/install-k6/
3. Buka terminal pada folder `evaluasi/skenario-qa/`.

## Cara menjalankan (dua terminal)
Terminal 1 – jalankan mock API:
```bash
python mock_api.py
```
Pastikan muncul pesan `Mock API aktif di http://127.0.0.1:8080`.

Terminal 2 – periksa server, lalu jalankan uji:
```bash
curl http://127.0.0.1:8080/health
k6 run load-test.js
```

Setelah pengujian selesai, lihat statistik server:
```bash
curl http://127.0.0.1:8080/stats
```

Untuk menyimpan keluaran k6:
```bash
k6 run --summary-export hasil-qa03.json load-test.js
```

## Kriteria evaluasi
- **Lulus target P95:** `http_req_duration` P95 kurang dari 5.000 ms.
- **Lulus target kehilangan pesan pada prototipe:** `message_loss` = 0 dan `dropped_iterations` = 0. Periksa juga total request pada ringkasan k6 dan `received` pada `/stats`.
- **Pembukaan KRS simulatif:** setiap respons sukses mengandung `payment_status: "LUNAS"` dan `krs_open: true`.
- **Kegagalan:** jika salah satu target tidak tercapai, laporkan apa adanya dan jangan mengubah angka hasil.

Catatan: `dropped_iterations` berarti k6 tidak dapat memulai seluruh iterasi sesuai laju yang diminta; ini bukan pengganti pengukuran kehilangan pesan aplikasi. Bandingkan juga jumlah request yang dikirim, respons sukses, dan statistik server.

## Hasil Pengujian Aktual QA-03

Pengujian dilakukan menggunakan k6 terhadap mock API
selama 60 detik dengan target 50 transaksi per detik.

| Metrik | Target | Hasil Aktual | Status |
|---|---:|---:|---|
| Laju transaksi | 50 TPS | 49,9986 TPS | Tercapai |
| Durasi | 60 detik | 60 detik | Tercapai |
| Total request | 3.000 | 3.000 | Tercapai |
| P95 | < 5.000 ms | 6,33 ms | Tercapai |
| HTTP gagal | < 1% | 0% | Tercapai |
| Dropped iterations | 0 | 0 | Tercapai |
| Message loss | 0 | 0 | Tercapai |
| Pembukaan KRS | Berhasil | 3.000 | Tercapai |

### Statistik Mock API

- Transaksi diterima: 3.000
- Transaksi unik: 3.000
- Transaksi duplikat: 0
- Transaksi tidak valid: 0

### Kesimpulan

Berdasarkan hasil pengujian, mock API mampu
menerima sekitar 50 transaksi per detik selama
60 detik dengan total 3.000 request.

Nilai P95 sebesar 6,33 ms, HTTP request gagal
0%, dropped iterations 0, dan seluruh 3.000
respons berhasil menunjukkan status LUNAS serta
akses KRS terbuka.

Dengan demikian, target QA-03 tercapai pada
lingkungan mock API yang diuji.

Catatan: Pengujian dilakukan pada mock API lokal,
bukan pada sistem pembayaran UMI yang sebenarnya.
