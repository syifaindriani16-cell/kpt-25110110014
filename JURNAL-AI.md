# JURNAL-AI - PTS Kasus 21 Sebaran Limbah Tahu di Sungai
# Nama: Syifa Indriani
# NIM: 25110110014
# Kelas: TI-B1
# Repo: https://github.com/syifaindriani16-cell/kpt-25110110014
# Rilis: v-pts

## J01 - Thread vs Proses

**Tanggal:** 12 Desember 2026
**Tujuan:** Memilih thread atau proses untuk program paralel kasus 21.
**Prompt:** "Buat program paralel kasus 21 pake thread aja biar cepet dan gampang, bisa nggak?"
**Ringkasan jawaban AI:** AI bilang thread tidak akan mempercepat inti ini karena GIL di Python, jadi harus pakai proses (multiprocessing).
**Dipakai/ditolak:** Dipakai. File `src/paralel.py`, commit `v-pts`.
**Bukti:** `hasil/rasio_cpu_wall.csv` - rasio cpu/wall thread sekitar 1,0, sedangkan proses naik mengikuti jumlah worker. `src/paralel.py` memakai `multiprocessing.Pool`.
**Yang dipelajari:** Untuk hitungan berat di Python, thread ketahan GIL jadi tidak paralel beneran. Harus pakai proses biar tiap core jalan sendiri-sendiri.

## J02 - Hasil Paralel Sama Seperti Serial

**Tanggal:** 12 Desember 2026
**Tujuan:** Memastikan hasil paralel sama persis dengan serial untuk p berapapun.
**Prompt:** "Hasil paralel harusnya sama persis dengan serial buat p berapapun, bener nggak? Gimana caranya?"
**Ringkasan jawaban AI:** AI bilang hasil paralel sama persis dengan serial untuk p berapapun, karena tiap partikel memakai rng(r) sendiri, jadi pembagian potong tidak mengubah hasil.
**Dipakai/ditolak:** Dipakai. File `src/paralel.py` dan `src/serial.py`, commit `v-pts`.
**Bukti:** Diuji dengan `python -m unittest` dan file `hasil/test_benar.txt`. Kolom `cek` di `hasil/ukur_skala.csv` sama di semua baris, cek = 3639674120 untuk serial, 1, 2, 4, dan 8 worker.
**Yang dipelajari:** Karena partikel r selalu memakai `rng(r)` dengan SEED = NIM (25110110014), hasil tidak tergantung urutan proses atau jumlah worker. Ini yang bikin hasil bisa diulang persis.

## J03 - Speedup Dibatasi Jumlah Potong

**Tanggal:** 12 Desember 2026
**Tujuan:** Menjelaskan kenapa speedup tidak sampai 8x saat pakai 8 worker.
**Prompt:** "Kenapa speedup gw nggak nyampe 8x pas pake 8 worker? Padahal udah 8 worker."
**Ringkasan jawaban AI:** AI bilang speedup dibatasi jumlah potong (N/1000) dan ketimpangan beban, karena tiap partikel jalannya beda-beda panjangnya.
**Dipakai/ditolak:** Dipakai. File `hasil/tabel_speedup.md` dan `hasil/ukur_skala.csv`, commit `v-pts`.
**Bukti:** N = 65000, jadi cuma ada 65 potong (65000 / 1000). Hasil ukur: serial median 39.01 detik, 8 worker 13.13 detik, speedup 2.97x, efisiensi 0.37. Nilai Karp-Flatt naik saat p naik, artinya ada bagian serial / beban tidak rata.
**Yang dipelajari:** Kalau potongnya dikit dan beban tiap potong beda (ada partikel yang 20000 langkah, ada yang cepet sampai ujung), ada worker yang selesai duluan dan nganggur, jadi speedup tidak bisa maksimal.

## J04 - Cek Sumur Hanya di Tepi

**Tanggal:** 12 Desember 2026
**Tujuan:** Mempercepat inti jalan acak tanpa mengubah hasil.
**Prompt:** "Cek sumur tiap langkah apa cuma pas di tepi aja biar cepet? Hasilnya sama nggak?"
**Ringkasan jawaban AI:** AI bilang pemeriksaan sumur hanya di y=0/59 membuat inti lebih cepat, karena sumur cuma ada di tepi sungai.
**Dipakai/ditolak:** Dipakai. File `src/serial.py` dan `src/paralel.py`, commit `v-pts`.
**Bukti:** Diuji dengan `python -m unittest`, hasil `hasil/test_benar.txt` tetap sama, cek = 3639674120. Waktu serial median 39.01 detik untuk N=65000.
**Yang dipelajari:** Tidak perlu cek 12 sumur tiap langkah. Cukup cek saat y = 0 atau y = 59, karena cuma di situ partikel bisa menyentuh sumur. Hasilnya sama, tapi inti jadi lebih cepat.

## J05 - Tahap Gabung Sangat Kecil

**Tanggal:** 12 Desember 2026
**Tujuan:** Mencari bagian mana yang paling serial di program ini.
**Prompt:** "Bagian mana yang paling serial? Tahap gabungnya berat nggak?"
**Ringkasan jawaban AI:** AI bilang tahap gabung dan baca data sangat kecil (f ~ 0), yang berat itu inti jalan acaknya.
**Dipakai/ditolak:** Dipakai. File `hasil/fraksi_serial.csv` dan `docs/04_pengukuran.md`, commit `v-pts`.
**Bukti:** `hasil/fraksi_serial.csv` menunjukkan fraksi serial f sangat kecil. Tahap gabung hanya menjumlahkan 12 hitungan sumur + total langkah per potong, jadi sangat cepat dibanding jalan acak 65000 partikel.
**Yang dipelajari:** Bottleneck-nya bukan di gabung hasil, tapi di inti jalan acak yang panjangnya beda-beda. Jadi buat PAS nanti, yang perlu diperbaiki adalah pembagian beban, bukan tahap gabungnya.