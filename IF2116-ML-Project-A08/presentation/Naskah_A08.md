# Naskah presentasi A08

Usulan durasi 10 menit ditambah demo dan tanya jawab. Setiap anggota perlu menguasai seluruh materi.

## M.Alief Mufthi (slide 1–5)

**1. Prediksi langganan deposito sebelum kampanye telepon**

Selamat siang. Kami meneliti apakah riwayat nasabah bisa membantu memilih siapa yang perlu dihubungi lebih dahulu.



**2. Siapa yang perlu bank hubungi lebih dahulu?**

Target y bernilai yes ketika nasabah berlangganan. Kami menilai kemampuan prediksi tanpa menyimpulkan bahwa panggilan menyebabkan langganan.

Hanya 11,70% catatan berakhir dengan langganan deposito. Bank perlu menentukan prioritas saat waktu agen terbatas.

**3. Riwayat sukses berkaitan dengan respons**

Proporsi respons tertinggi dan jumlah peminat terbesar berasal dari kelompok berbeda. Mengabaikan riwayat yang tidak diketahui akan menghilangkan banyak peluang.

Sebanyak 777 dari 1.202 nasabah dengan riwayat sukses kembali merespons. Kelompok tanpa hasil tercatat menyumbang 2.716 respons positif.

**4. Informasi apa yang tersedia sebelum kontak?**

Durasi panggilan baru tersedia setelah panggilan berakhir. Nilai unknown tetap menjadi kategori. Sentinel minus satu pada pdays berarti belum pernah dihubungi.

Kami mengeluarkan durasi, jumlah kontak kampanye, hari, bulan dan kanal kontak terakhir. Pipeline mempelajari skala dan kategori di dalam setiap fold.

**5. Profil yang sama masuk ke satu bagian data**

M1 menguji urutan waktu. Di sini kami menguji profil baru. Kunci grup terdiri dari sembilan atribut dan indikator riwayat. Tanpa ID nasabah, profil berbeda tetap bisa mewakili satu orang.

Kami menahan satu dari lima fold grup untuk pengujian. Tiga fold internal membandingkan model tanpa mencampur profil yang sama.

## Dafa Aditya Nazwan Priyadi (slide 6–10)

**6. Akurasi saja menyembunyikan peminat yang terlewat**

AP merangkum presisi sepanjang kenaikan recall. Transformasi saldo dan pemadatan fitur riwayat meningkatkan AP regresi logistik menjadi 0,3504.

Aturan mayoritas melewatkan semua peminat. Average precision (AP) validasi naik dari 0,1170 pada baseline ke 0,3451 pada regresi logistik.

**7. Ambang keputusan mengubah beban telepon**

Setiap skor berasal dari model yang tidak berlatih pada baris tersebut. Kurva presisi dan recall membantu melihat konsekuensi penambahan kontak.

Saat ambang turun dari 0,5 ke 0,2, jumlah peminat yang terlewat turun dari 3.475 ke 2.549. Positif palsu bertambah 1.918.

**8. Selisih skor latih dan validasi menyempit**

Kami juga mengganti seed pembagian menjadi 43 dan 44 untuk memeriksa stabilitas. Selisih kecil antara dua model perlu ditafsirkan dengan hati-hati.

Ketika sampel bertambah dari 6.027 ke 24.111 per fold, AP validasi naik dari 0,3560 ke 0,3795. AP latih akhir masih lebih tinggi, yaitu 0,4564.

**9. HGB unggul tipis dalam pencarian parameter**

Kami menguji empat kombinasi per algoritma pada tiga fold. HGB-2 menggunakan 80 iterasi, maksimum 15 daun dan laju belajar 0,05. Variasi skor antarfold membatasi klaim keunggulan.

Histogram Gradient Boosting (HGB-2) mencapai AP 0,3834 ± 0,0136. Random Forest terbaik mencapai 0,3748.

**10. Ambang F1 terbaik pada validasi**

Ambang dipilih dari probabilitas kelas positif dengan F1 tertinggi. Ambang ini belum memperhitungkan biaya panggilan atau pendapatan per deposito.

Dengan skor di luar fold, F1 naik dari 0,2774 ke 0,4093. Kami mengunci ambang sebelum membuka data uji.

## M.Sendy Aulia (slide 11–15)

**11. Model menemukan 437 dari 1.058 peminat**

AP uji mencapai 0,3899 dan ROC AUC 0,7480. Dibandingkan ambang 0,5, daftar baru menjangkau 250 peminat tambahan dengan 514 positif palsu tambahan.

Dari 1.038 prioritas, 601 merupakan positif palsu. Model melewatkan 621 peminat. Presisi mencapai 42,10%, recall 41,30% dan F1 41,70%.

**12. Hasil kampanye lalu paling memengaruhi skor**

Kami mengulangi pengacakan sebanyak lima kali per fitur. Hasil ini menunjukkan ketergantungan model. Hubungan sebab akibat memerlukan rancangan lain.

Ketika kami mengacak hasil kampanye sebelumnya, AP turun rata-rata 0,1493. Pengacakan usia menurunkan AP sebesar 0,0423.

**13. Tanpa riwayat, recall turun hampir separuh**

Kami mengganti tiga kolom riwayat sekaligus. Evaluasi waktu memakai bagian pengembangan sehingga tetap perlu validasi prospektif pada kampanye baru.

Dalam simulasi waktu, ROC AUC turun menjadi 0,6832. Pada uji utama, kelompok usia 30–59 tahun menyumbang 543 dari 621 peminat yang terlewat.

**14. Bagaimana kami memeriksa hasil?**

Buka repository dan tunjukkan notebook, konfigurasi dan model. Jalankan python demo.py. Cocokkan hitungan TP, FP dan FN dengan tabel 9 dalam laporan.

Dua eksekusi menghasilkan prediksi identik. Kami juga membandingkan skor model tersimpan dengan hasil pelatihan ulang menggunakan seed 42.

**15. Prioritas kontak tetap perlu evaluasi lapangan**

Kami menyarankan uji dengan batas jumlah telepon yang nyata serta evaluasi terpisah bagi nasabah tanpa riwayat. Terima kasih. Kami siap menjawab pertanyaan.

Model membantu menyusun urutan panggilan, tetapi masih melewatkan lebih dari separuh peminat. Langkah berikutnya adalah menguji kapasitas kontak dan biaya pada kampanye baru.
