## Potong
Satu potong = 1000 partikel berurutan (partikel r = potong*1000 .. potong*1000+999), jadi banyak potong = ceil(N/1000) dan ditetapkan dari data,
bukan dari banyak worker (`inti.banyak_potong`). Potong saling bebas: partikel r memakai `Random(SEED*1000003 + r)` sendiri. Fungsi: `inti.hitung_potong`.
Potong dibagikan dinamis lewat `executor.map(..., chunksize=1)`.

## Data bersama
Yang dibagi: peta 12 sumur + parameter (n, ukuran potong, seed). Dikirim sekali per proses lewat `initializer` (`paralel._init_worker`), hanya dibaca, tidak pernah
ditulis -> tidak ada race condition dan tidak perlu lock. Tiap tugas hanya membawa nomor potong (bilangan kecil), tidak membawa data besar.
Pengaman = read-only + tidak ada state yang dimodifikasi lintas proses. (Buktikan dengan tes: tests/test_benar.py::test_paralel_sama_dengan_serial.)

## Tahap gabung
`inti.gabung`: menjumlahkan (ujung, 12 hitungan sumur, total langkah) semua potong menurut urutan nomor potong; semuanya bilangan bulat sehingga hasil
tidak bergantung urutan. `inti.cek_benar` menghitung cs. Dijalankan di proses induk setelah semua hasil masuk.
