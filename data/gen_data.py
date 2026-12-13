"""Generator data Kasus 21 (Sebaran limbah tahu di sungai).

Data yang dibangkitkan hanya 12 sel sumur (dari rng = Random(SEED)).
Partikel ke-r tidak disimpan: ia dibangkitkan ulang oleh pekerja dari rng(r) = Random(SEED * 1000003 + r).

Pakai:  python data/gen_data.py --n 8000
"""
import argparse
import json
import os
from random import Random

SEED = 25110110014          # SEED = NIM
LEBAR = 2000                # sel x: 0..1999, garis ujung x = 2000
TINGGI = 60                 # sel y: 0..59
JUMLAH_SUMUR = 12
UKURAN_POTONG = 1000        # satu potong = 1000 partikel


def bangun_sumur(seed=SEED):
    """12 sel sumur di tepi sungai (y = 0 atau y = 59), urutan pemanggilan rng tetap:
    untuk tiap sumur: x = randint(1, 1999), lalu y = choice((0, 59))."""
    rng = Random(seed)
    sumur = []
    for _ in range(JUMLAH_SUMUR):
        x = rng.randint(1, LEBAR - 1)
        y = rng.choice((0, TINGGI - 1))
        sumur.append((x, y))
    return sumur


def tulis(data_dir, n, potong=UKURAN_POTONG, seed=SEED):
    os.makedirs(data_dir, exist_ok=True)
    sumur = bangun_sumur(seed)
    with open(os.path.join(data_dir, "sumur.txt"), "w") as f:
        for x, y in sumur:
            f.write(f"{x} {y}\n")
    meta = {"seed": seed, "n": n, "potong": potong,
            "lebar": LEBAR, "tinggi": TINGGI}
    with open(os.path.join(data_dir, "meta.json"), "w") as f:
        json.dump(meta, f)
    return sumur


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, required=True, help="banyak partikel")
    ap.add_argument("--out", default=os.path.dirname(os.path.abspath(__file__)))
    a = ap.parse_args()
    s = tulis(a.out, a.n)
    print(f"ditulis ke {a.out}: N={a.n}, SEED={SEED}, sumur={s}")
