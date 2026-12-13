# kpt-25110110014

## 1 Identitas
- Nama  : <ISI NAMA>
- NIM   : 25110110014
- Kelas : <ISI KELAS>

## 2 Kasus
**No. 21 - Sebaran limbah tahu di sungai** (Simulasi Monte Carlo, tingkat ★)

Kolom Data: sungai = grid 2000 x 60 sel, 12 sel sumur di tepi dengan posisi acak dari rng (SEED = NIM). N partikel, partikel r memakai
rng(r), mulai di sel (0, 30). Setiap langkah: maju peluang 0,6; mundur 0,1; kiri 0,15; kanan 0,15; tepi memantul; paling banyak 20000 langkah.

Tafsiran yang saya pakai (kolom Data tidak merinci):
- `rng(r) = random.Random(SEED * 1000003 + r)`; satu langkah = satu `rng.random()` u: u<0,6 maju (x+1); u<0,7 mundur (x-1); u<0,85 kiri (y-1); selain itu kanan (y+1).
- Sel x = 0..1999, partikel "mencapai ujung" saat x = 2000. y = 0..59.
- Memantul: langkah yang keluar grid diganti langkah berlawanan (di x = 0 mundur -> x = 1; di y = 0 kiri -> y = 1; di y = 59 kanan -> y = 58).
- 12 sumur dari `Random(SEED)`: tiap sumur `x = randint(1, 1999)`, `y = choice((0, 59))` (tepi sungai).
- Sumur "tersentuh" bila partikel pernah berada di selnya; dihitung sekali per partikel per sumur.
- Satu potong = 1000 partikel (nomor potong dari data, bukan dari banyak worker).
- Cek benar: `MENCAPAI_UJUNG`, 12 hitungan `SUMUR`, `TOTAL_LANGKAH`, dan `CEK = cs([ujung, 12 sumur, total langkah])`, semuanya bilangan bulat.

## 3 Cara menjalankan
Python 3.12+ (hanya pustaka standar). Dari folder akar repo:

```
python data/gen_data.py --n <N>          # N: TODO isi N hasil aturan 30 detik
python src/serial.py                     # versi serial
python src/paralel.py --worker 4         # versi paralel, ganti 4 dengan p
python -m unittest discover -s tests -v > hasil/test_benar.txt 2>&1   # tes (Command Prompt / Git Bash)
python ukur/proto_thread_proses.py       # bahan docs/02
python ukur/ukur_skala.py                # pengukuran skala -> hasil/ukur_skala.csv
python ukur/analisis.py                  # tabel untuk docs/04 -> hasil/tabel_speedup.md
```
**N = TODO** (dipakai untuk semua pengukuran). Profil: `python -m cProfile -s cumtime src/serial.py > hasil/profil.txt`.

(PAS: langkah dari clone sampai hasil ditambahkan nanti.)

## 4 Ringkasan hasil
- Cek benar serial: TODO (dari hasil/ukur_skala.csv)
- Speedup: TODO (dari hasil/tabel_speedup.md)
- PAS: TODO

## 5 Pernyataan AI
AI (Claude) dipakai untuk membantu menulis kerangka kode dan skrip ukur; semua pemakaian dicatat di JURNAL-AI.md. Semua angka di docs/ berasal dari CSV/log di hasil/ yang saya ukur sendiri.
