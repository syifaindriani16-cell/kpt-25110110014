## Tabel speedup
(salin dari hasil/tabel_speedup.md yang dibuat `python ukur/analisis.py`; T_serial = median serial CSV yang sama)

TODO

## Prediksi lawan hasil
Bandingkan kolom "Amdahl prediksi" dengan speedup terukur per p: TODO.

## Analisis
Dua alasan selisih dari ideal, masing-masing dengan angka dan nama file:
1. TODO (mis. biaya start proses spawn / selisih serial vs --worker 1 di hasil/ukur_skala.csv)
2. TODO (mis. banyak potong = ceil(N/1000) vs p -> potong terakhir menimbulkan ketimpangan; atau core logis != core fisik)

## Optimasi
Keputusan: TODO. Sebelum: TODO s (commit TODO). Sesudah: TODO s (commit TODO). Bukti: hasil/TODO.
