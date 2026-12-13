## Data dan N
- SEED = 25110110014; perintah: `python data/gen_data.py --n <N>`
- N = TODO (aturan 30 detik: median serial >= 30 s)

## Baseline
(minimal 5 waktu jalan serial, median >= 30 s; dari hasil/ukur_skala.csv)

| ulangan | detik |
|---|---|
| TODO | TODO |

Median = TODO s. CPU: TODO; core logis: TODO; RAM: TODO; OS: TODO; Python: TODO (salin dari baris kepala hasil/ukur_skala.csv).

## Profil
(cProfile: `python -m cProfile -s cumtime src/serial.py > hasil/profil.txt`; tempel 5 baris teratas + nama file)

TODO

## Prediksi Amdahl
Fraksi serial f = TODO (hasil/fraksi_serial.csv: waktu baca data + tahap gabung dibagi total). S(p) = 1 / (f + (1 - f) / p).

| p | prediksi S(p) |
|---|---|
| TODO | TODO |
