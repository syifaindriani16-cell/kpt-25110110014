"""Menghitung tabel untuk docs/04 dari hasil/ukur_skala.csv (tidak diketik tangan).
python ukur/analisis.py  -> hasil/tabel_speedup.md
"""
import csv
import os
import statistics
from collections import defaultdict

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    waktu = defaultdict(list)
    with open(os.path.join(RAIZ, "hasil", "ukur_skala.csv")) as f:
        for r in csv.DictReader(l for l in f if not l.startswith("#")):
            waktu[r["worker"]].append(float(r["detik"]))
    with open(os.path.join(RAIZ, "hasil", "fraksi_serial.csv")) as f:
        fr = statistics.median(float(r["fraksi_serial"]) for r in csv.DictReader(f))
    ts = statistics.median(waktu["serial"])
    baris = [f"T_serial (median {len(waktu['serial'])} jalan) = {ts:.3f} s; fraksi serial f (baca+gabung)/total = {fr:.5f}\n",
             "| p | median (s) | speedup | efisiensi | Karp-Flatt | Amdahl prediksi | selisih speedup (prediksi - hasil) |",
             "|---|---|---|---|---|---|---|"]
    for p in sorted((int(k) for k in waktu if k != "serial")):
        t = statistics.median(waktu[str(p)])
        s = ts / t
        e = s / p
        kf = f"{(1 / s - 1 / p) / (1 - 1 / p):.4f}" if p >= 2 else "-"
        am = 1 / (fr + (1 - fr) / p)
        baris.append(f"| {p} | {t:.3f} | {s:.3f} | {e:.3f} | {kf} | {am:.3f} | {am - s:.3f} |")
    teks = "\n".join(baris) + "\n"
    with open(os.path.join(RAIZ, "hasil", "tabel_speedup.md"), "w") as f:
        f.write(teks)
    print(teks)


if __name__ == "__main__":
    main()
