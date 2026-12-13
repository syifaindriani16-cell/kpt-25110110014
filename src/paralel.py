"""Versi paralel Kasus 21: python src/paralel.py --worker <p>

Proses (bukan thread) karena kerja per partikel adalah Python murni (tertahan GIL).
Pool memakai konteks 'spawn' di semua OS supaya perilakunya sama dengan Windows/macOS.
"""
import argparse
import multiprocessing as mp
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from time import perf_counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import inti

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_G = {}


def _init_worker(n, ukuran, seed, peta, lebar, tinggi):
    # Data bersama: hanya baca (read-only), tiap proses memegang salinannya -> aman tanpa lock.
    _G.update(n=n, ukuran=ukuran, seed=seed, peta=peta, lebar=lebar, tinggi=tinggi)


def _tugas(potong):
    # Yang dikirim ke worker hanya nomor potong (bilangan kecil).
    g = _G
    return inti.hitung_potong(potong, g["n"], g["ukuran"], g["seed"], g["peta"], g["lebar"], g["tinggi"])


def jalankan(data_dir, worker, n_override=None):
    t0 = perf_counter()
    meta, peta = inti.baca_data(data_dir)
    n = n_override or meta["n"]
    ukuran = meta["potong"]
    t1 = perf_counter()
    with ProcessPoolExecutor(max_workers=worker, mp_context=mp.get_context("spawn"),
                             initializer=_init_worker,
                             initargs=(n, ukuran, meta["seed"], peta, meta["lebar"], meta["tinggi"])) as ex:
        hasil = list(ex.map(_tugas, range(inti.banyak_potong(n, ukuran)), chunksize=1))  # urut nomor potong
    t2 = perf_counter()
    ujung, sumur, langkah = inti.gabung(hasil)
    t3 = perf_counter()
    return dict(ujung=ujung, sumur=sumur, langkah=langkah,
                t_baca=t1 - t0, t_hitung=t2 - t1, t_gabung=t3 - t2, t_total=t3 - t0)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--worker", type=int, required=True)
    ap.add_argument("--data-dir", default=os.path.join(RAIZ, "data"))
    ap.add_argument("--n", type=int, default=None)
    a = ap.parse_args()
    h = jalankan(a.data_dir, a.worker, a.n)
    inti.cetak(h["ujung"], h["sumur"], h["langkah"], h["t_baca"], h["t_hitung"], h["t_gabung"], h["t_total"])
