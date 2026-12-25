# IF2116 · A08 · Klasifikasi langganan deposito berjangka

M.Alief Mufthi (231111319), Dafa Aditya Nazwan Priyadi (231111548), M.Sendy Aulia (231111455). Program Studi Teknik Informatika, Medan, 2026.

## Mulai di sini

1. Baca PANDUAN_PENGUMPULAN.md sebelum mengunggah. Laporan yang diserahkan berada di reports/final_report/Laporan_Akhir_A08_Revisi.pdf. Isikan kelas dan URL GitHub pada sampul.
2. Ekstrak seluruh proyek. Buka terminal di direktori yang memuat run.py dan gunakan Python 3.12.16. Instalasi pertama memerlukan internet. Di Windows CMD jalankan perintah berikut.

```bat
py -3.12 -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
python demo.py
python run.py
```

Di Linux atau macOS gunakan `python3.12 -m venv .venv` dan `source .venv/bin/activate`, kemudian ikuti tiga perintah terakhir.

- demo.py memeriksa integritas data, menghitung pembagian profil, memuat model tepercaya, melatih ulang konfigurasi final, membandingkan seluruh probabilitas dan metrik, serta menyimpan matriks kebingungan. Hanya muat joblib tepercaya.
- run.py menjalankan notebook terpadu dengan kernel baru dan mengganti keluaran notebook, model, tabel, gambar, persyaratan versi dan audit lokal. Simpan salinan awal untuk perbandingan. Gunakan python -Xfrozen_modules=off run.py untuk menghindari pesan debugger. Perbedaan waktu dan metadata normal. PDF dan salinan eksperimen tidak berubah otomatis.
- Alternatif interaktif memakai VS Code dengan ekstensi Jupyter dan kernel .venv. Buka notebooks/A08_M1_M7_v2.ipynb lalu pilih Restart Kernel and Run All Cells. Jangan menjalankan beberapa notebook bersamaan dalam satu salinan karena lokasi hasil sama.
- Notebook 01–09 masing-masing memuat prasyarat. Beberapa mengulangi pelatihan. Untuk reproduksi penuh cukup jalankan notebook terpadu sekali. Gunakan 01–09 untuk pembahasan tahap tertentu.
- Untuk memeriksa keutuhan awal sebelum mengedit atau menjalankan ulang, gunakan python verify_files.py. Manifest mencatat paket distribusi awal. Perubahan pada PDF, CSV atau metadata notebook memang akan mengubah hash.

## Rancangan dan temuan

Berkas bank-full.csv cocok dengan SHA-256 pada laporan M1. Target y=yes berarti pembukaan deposito. M1 menggunakan urutan waktu. Rekonstruksi M2–M7 memisahkan grup profil dan memakai tiga fold internal. Skor M1 dan rekonstruksi tidak sebanding secara langsung. Data uji berisi 9.043 baris. Tidak ada ID individu. Pemisahan grup tidak menjamin setiap orang hanya muncul di satu bagian.

HGB-2 mencapai AP validasi 0,3834 ± 0,0136. Gunakan probabilitas kelas positif dan ambang persis di models/model_config.json. Pada data uji didapat TP 437, FP 601, TN 7.384, FN 621. AP 0,3899, presisi 42,10%, recall 41,30% dan F1 41,70%. Hasil tidak menjamin keuntungan kampanye.

## Peta isi

- data memuat sumber UCI, dokumentasi lisensi dan indeks pemisahan. UCI Bank Marketing oleh Moro, Rita dan Cortez (2014), https://doi.org/10.24432/C5K306, CC BY 4.0. File mentah tanpa perubahan.
- docs memuat tujuan, asumsi dan sumber. src berisi fungsi impor yang dipakai demo.py. Notebook terpadu memuat kode lengkap agar mudah diperiksa.
- experiments menyimpan salinan perbandingan. results menyimpan keluaran, termasuk contoh kesalahan dan prediksi per baris. models memuat pipeline dan ambang.
- reports/M1 merupakan PDF unggahan asli. M2–M7 adalah laporan tahap yang disusun ulang berdasarkan eksperimen versi 2 dengan halaman bukti dari laporan akhir. Laporan ini tidak membuktikan pengumpulan historis. Tinjau dan jalankan ulang bersama kelompok sebelum mengakui hasil sebagai eksperimen kelompok.
- presentation berisi slide, naskah, pembagian presentasi dan latihan defense. reproducibility memuat konfigurasi dan bukti eksekusi.
