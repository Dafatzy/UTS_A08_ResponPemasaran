# Simulasi defense A08

Usulan urutan pembicara ada di Naskah_A08.md. Tukar peran saat berlatih agar semua anggota bisa menjawab pertanyaan di luar bagiannya.

## Demonstrasi sekitar dua menit

Buka README di GitHub, lalu tunjukkan data/raw, notebooks dan models. Di notebook terpadu tunjukkan blok M1 yang mengecek SHA-256 dan pemisahan grup. Di M6 tunjukkan ranking AP dan pemilihan ambang. Di terminal lingkungan aktif jalankan python demo.py. Tunjukkan 437 TP dan 621 FN di hasil terminal dan Tabel 9. Buka results/error_analysis/kesalahan.csv untuk membahas satu FP dan satu FN. Jika internet bermasalah, gunakan salinan lokal dan jelaskan mana keluaran tersimpan. Jangan menyebut keluaran lama sebagai eksekusi langsung.

## Pertanyaan yang perlu dijawab semua anggota

1. **Mengapa data ini cocok?** Target y mencatat apakah terjadi langganan deposito. Dataset Portugal memuat 45.211 observasi, termasuk 5.289 positif. Konteks lama dan negara berbeda membatasi penerapan lokal.
2. **Bagaimana memastikan dataset sama?** Hash SHA-256 cocok dengan laporan M1 bagian 2.1. Kecocokan file tidak membuktikan semua skrip historis identik.
3. **Mengapa menghapus duration?** Durasi baru diketahui setelah panggilan. Campaign mencakup kontak terakhir. Day, month dan contact juga menggambarkan kontak aktual.
4. **Apakah kebocoran mustahil?** Tidak. Profil yang sama terpisah antarbagian dan pipeline dilatih per fold. Seseorang mungkin muncul dengan profil berbeda karena tidak tersedia ID.
5. **Mengapa mengganti validasi M1?** M1 menilai urutan waktu. Evaluasi utama sekarang menilai profil baru. Simulasi urutan waktu terpisah hanya diagnosis pada data pengembangan. Jangan menyatakan skor membaik dari M1 berdasarkan dua protokol ini.
6. **Apa arti unknown?** Nilai kategoris eksplisit. Pdays −1 menandai belum pernah dihubungi. Menghapus semua unknown dapat membuang mayoritas sampel.
7. **Mengapa akurasi tidak cukup?** Model mayoritas meraih akurasi validasi sekitar 88,3% meski tidak menangkap satu pun kelas positif.
8. **Apa arti AP dan SD?** AP menimbang presisi menurut tambahan recall. SD populasi tiga skor fold menggambarkan variasi pembagian. SD bukan interval kepercayaan.
9. **Mengapa HGB-2?** AP validasi tertinggi 0,3834. RF terbaik 0,3748. Selisih kecil dan tidak membuktikan keunggulan signifikan. Laju belajar 0,05, 15 daun dan 80 iterasi.
10. **Mengapa ambang 0,1977?** F1 tertinggi pada prediksi di luar fold pelatihan. Data uji tidak menentukan ambang. Pemilihan parameter dan ambang pada fold yang sama dapat membuat F1 validasi optimistis.
11. **Apa biaya mengubah ambang?** Dibanding 0,5, diperoleh 250 TP tambahan dan 514 FP tambahan. Keuntungan uang belum bisa dihitung tanpa biaya dan nilai deposito.
12. **Bagaimana menghitung presisi dan recall?** Presisi 437/1.038 dan recall 437/1.058. F1 adalah rata-rata harmonik keduanya. TN 7.384 dan FN 621.
13. **Mengapa poutcome penting?** Mengacak nilainya menurunkan AP rata-rata 0,1493. Ini mengukur ketergantungan prediktif, tidak membuktikan sebab akibat.
14. **Apa masalah terbesar saat penerapan?** Tanpa riwayat, recall turun dari 41,30% menjadi 21,27%. Evaluasi khusus nasabah tanpa riwayat dan pengujian kampanye baru diperlukan.
15. **Bagaimana menguji reproduksibilitas?** Kunci versi dan seed, periksa seluruh probabilitas terhadap prediksi tersimpan, lalu jalankan ulang dengan kernel baru. Durasi dan metadata waktu boleh berbeda.
16. **Apa langkah berikutnya?** Uji kampanye baru, ukur presisi pada kuota panggilan nyata dan periksa kesenjangan antarkelompok usia. Jangan menyingkirkan nasabah hanya berdasarkan skor ini.
