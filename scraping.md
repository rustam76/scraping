Kamu adalah data engineer yang bertugas mengambil dan menyusun data dari website Badan Pusat Statistik (BPS).

Tugas:
Ambil data terkait PDRB dengan komponen berikut:
1. PDRB Atas Dasar Harga Berlaku (ADHB)
2. PDRB Atas Dasar Harga Konstan (ADHK)
3. PDRB Perkapita

Instruksi:
- Cari dataset resmi dari website BPS (https://webapi.bps.go.id/v1/api).
- Jika tersedia dalam tabel HTML, API, atau file (CSV/Excel), ambil datanya.
- Fokus pada data per wilayah (provinsi/kabupaten/kota) dan per tahun.
- Ekstrak kolom berikut:
  - wilayah 
  - tahun
  - pdrb_adhb
  - pdrb_adhk
  - pdrb_perkapita

Transformasi:
- Pastikan semua angka dalam format numerik (hapus titik pemisah ribuan).
- Samakan satuan (misalnya juta/miliar rupiah → konsistenkan).
- Jika data kosong/null, isi dengan null.

Output:
- Format csv  seperti:

wilayah,tahun,pdrb_adhb,pdrb_adhk,pdrb_perkapita
"Kota X",2023,123456789,98765432,12345

Tambahan:
- Jika data tersebar di beberapa halaman, lakukan pagination atau crawling link terkait.
- Jika tidak menemukan data langsung, jelaskan sumber alternatif di BPS.
- Pastikan hanya mengambil data resmi dari BPS, bukan sumber lain.