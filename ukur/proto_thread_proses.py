"""Prototipe thread lawan proses -> hasil/rasio_cpu_wall.csv (bahan docs/02-bottleneck.md).
rasio cpu/wall = waktu CPU total / waktu dinding. ~1 = satu core terpakai; ~p = p core terpakai.

python ukur/proto_thread_proses.py --n 4000 --worker 4
"""
import argparse
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
import multiprocessing as mp

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "src"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import inti
import mesin

_A = {}


def _init(n, ukuran, seed, peta, lebar, tinggi):
    _A.update(n=n, ukuran=ukuran, seed=seed, peta=peta, lebar=lebar, tinggi=tinggi)


def _tugas(potong):
    c0 = time.process_time()
    h = inti.hitung_potong(potong, _A["n"], _A["ukuran"], _A["seed"], _A["peta"], _A["lebar"], _A["tinggi"])
    return h, time.process_time() - c0     # CPU yang dipakai proses itu untuk tugas ini


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=4000)
    ap.add_argument("--worker", type=int, default=min(4, os.cpu_count()))
    ap.add_argument("--ulang", type=int, default=3)
    a = ap.parse_args()
    meta, peta = inti.baca_data(os.path.join(RAIZ, "data"))
    uk, p = meta["potong"], a.worker
    ids = list(range(inti.banyak_potong(a.n, uk)))
    args = (a.n, uk, meta["seed"], peta, meta["lebar"], meta["tinggi"])
    baris = []
    for u in range(1, a.ulang + 1):
        # serial
        c0, w0 = time.process_time(), time.perf_counter()
        for i in ids:
            inti.hitung_potong(i, *args[:1], uk, meta["seed"], peta)
        baris.append(("serial", 1, u, time.perf_counter() - w0, time.process_time() - c0))
        # thread
        _init(*args)
        c0, w0 = time.process_time(), time.perf_counter()
        with ThreadPoolExecutor(p) as ex:
            list(ex.map(lambda i: inti.hitung_potong(i, a.n, uk, meta["seed"], peta), ids))
        baris.append(("thread", p, u, time.perf_counter() - w0, time.process_time() - c0))
        # proses
        w0 = time.perf_counter()
        with ProcessPoolExecutor(p, mp_context=mp.get_context("spawn"), initializer=_init, initargs=args) as ex:
            cpu = sum(c for _, c in ex.map(_tugas, ids, chunksize=1))
        baris.append(("proses", p, u, time.perf_counter() - w0, cpu))
    out = os.path.join(RAIZ, "hasil", "rasio_cpu_wall.csv")
    with open(out, "w") as f:
        f.write(f"# mesin: {mesin.ringkas()}\n# perintah: python ukur/proto_thread_proses.py --n {a.n} --worker {p}\n# N: {a.n}\n")
        f.write("mode,worker,ulangan,wall,cpu,rasio_cpu_per_wall\n")
        for m, w, u, wl, cp in baris:
            f.write(f"{m},{w},{u},{wl:.4f},{cp:.4f},{cp / wl:.3f}\n")
    print(open(out).read())


if __name__ == "__main__":
    main()
