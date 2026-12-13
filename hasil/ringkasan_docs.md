# Bahan untuk docs/ (otomatis dari hasil/*.csv)

## docs/01-baseline.md

### Data dan N
- SEED = 25110110014; `python data/gen_data.py --n 65000`
- N = 65000

### Baseline
- mesin: Intel(R) Core(TM) i7-1065G7 CPU @ 1.30GHz, 8 core logis, RAM 16 GB, Windows-10-10.0.19045-SP0, Python 3.12.10

| ulangan | detik |
|---|---|
| 1 | 36.362 |
| 2 | 39.699 |
| 3 | 40.327 |
| 4 | 39.757 |
| 5 | 38.947 |

Median serial = **39.699 s** (>= 30 s: LULUS). Nilai Cek benar serial = 3639674120

### Profil (cProfile, 8 baris teratas, file hasil/profil.txt)
```
   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
     15/1    0.000    0.000   75.670   75.670 {built-in method builtins.exec}
        1    0.000    0.000   75.670   75.670 serial.py:1(<module>)
        1    0.000    0.000   75.645   75.645 serial.py:13(jalankan)
       65    0.052    0.001   75.644    1.164 inti.py:58(hitung_potong)
    65000   54.254    0.001   75.593    0.001 inti.py:29(jalan_partikel)
259968727   20.197    0.000   20.197    0.000 {method 'random' of '_random.Random' objects}
    65001    0.030    0.000    0.674    0.000 random.py:126(__init__)
    65001    0.097    0.000    0.643    0.000 random.py:135(seed)
```

## docs/02-bottleneck.md

(hasil/rasio_cpu_wall.csv belum ada)

## docs/04-laporan-speedup.md

### Tabel speedup (hasil/tabel_speedup.md)

T_serial (median 5 jalan) = 39.699 s; fraksi serial f (baca+gabung)/total = 0.00001

| p | median (s) | speedup | efisiensi | Karp-Flatt | Amdahl prediksi | selisih speedup (prediksi - hasil) |
|---|---|---|---|---|---|---|
| 1 | 38.464 | 1.032 | 1.032 | - | 1.000 | -0.032 |
| 2 | 21.577 | 1.840 | 0.920 | 0.0871 | 2.000 | 0.160 |
| 4 | 14.325 | 2.771 | 0.693 | 0.1478 | 4.000 | 1.229 |
| 8 | 13.196 | 3.008 | 0.376 | 0.2370 | 7.999 | 4.991 |

### Fakta untuk bagian Analisis (dihitung dari CSV)

- Biaya tambahan versi paralel: median `--worker 1` = 38.464 s vs serial 39.699 s (selisih -1.235 s, -3.11%).
- Banyak potong = ceil(65000/1000) = 65.
- p = 1: 65 potong / 1 worker = 65.00 potong per worker (sisa pembagian 0).
- p = 2: 65 potong / 2 worker = 32.50 potong per worker (sisa pembagian 1).
- p = 4: 65 potong / 4 worker = 16.25 potong per worker (sisa pembagian 1).
- p = 8: 65 potong / 8 worker = 8.12 potong per worker (sisa pembagian 1).
