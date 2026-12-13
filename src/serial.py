"""Versi serial Kasus 21.  python src/serial.py [--data-dir data] [--n N]"""
import argparse
import os
import sys
from time import perf_counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import inti

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def jalankan(data_dir, n_override=None):
    t0 = perf_counter()
    meta, peta = inti.baca_data(data_dir)
    n = n_override or meta["n"]
    ukuran = meta["potong"]
    t1 = perf_counter()
    hasil = [inti.hitung_potong(p, n, ukuran, meta["seed"], peta, meta["lebar"], meta["tinggi"])
             for p in range(inti.banyak_potong(n, ukuran))]
    t2 = perf_counter()
    ujung, sumur, langkah = inti.gabung(hasil)
    t3 = perf_counter()
    return dict(ujung=ujung, sumur=sumur, langkah=langkah,
                t_baca=t1 - t0, t_hitung=t2 - t1, t_gabung=t3 - t2, t_total=t3 - t0)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", default=os.path.join(RAIZ, "data"))
    ap.add_argument("--n", type=int, default=None)
    a = ap.parse_args()
    h = jalankan(a.data_dir, a.n)
    inti.cetak(h["ujung"], h["sumur"], h["langkah"], h["t_baca"], h["t_hitung"], h["t_gabung"], h["t_total"])
