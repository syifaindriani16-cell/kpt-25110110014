## Rasio cpu/wall
Dari hasil/rasio_cpu_wall.csv (`python ukur/proto_thread_proses.py`):

| mode | worker | wall (s) | cpu (s) | cpu/wall |
|---|---|---|---|---|
| TODO | | | | |

## Proses lawan thread
Inti = jalan acak Python murni (`rng.random()` + perbandingan per langkah), tidak melepas GIL. Penjelasan dengan angka dari tabel di atas: TODO.

## Keputusan
Mekanisme: **proses** (`ProcessPoolExecutor`, konteks spawn) di src/paralel.py. Alasan: TODO (angka rasio cpu/wall).
Versi Python: TODO (laporkan juga bila memakai free-threaded).
