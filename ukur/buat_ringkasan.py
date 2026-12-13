"""Menyusun hasil/ringkasan_docs.md dari CSV/log di hasil/ (semua angka dihitung dari berkas, bukan diketik)."""
import csv
import math
import os
import statistics
from collections import defaultdict

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
H = os.path.join(RAIZ, "hasil")


def baca_csv(nama):
    kepala, baris = [], []
    with open(os.path.join(H, nama)) as f:
        for l in f:
            (kepala if l.startswith("#") else baris).append(l)
    return kepala, list(csv.DictReader(baris))


def main():
    out = []
    kep, rows = baca_csv("ukur_skala.csv")
    n = int(kep[2].split(":")[1])
    waktu = defaultdict(list)
    cek = set()
    for r in rows:
        waktu[r["worker"]].append(float(r["detik"]))
        cek.add(r["cek"])
    ts = statistics.median(waktu["serial"])
    out.append("# Bahan untuk docs/ (otomatis dari hasil/*.csv)\n")
    out.append("## docs/01-baseline.md\n")
    out.append("### Data dan N\n- SEED = 25110110014; `python data/gen_data.py --n %d`\n- N = %d\n" % (n, n))
    out.append("### Baseline\n" + "\n".join(k.strip().replace("# ", "- ", 1) for k in kep[:1]) + "\n")
    out.append("| ulangan | detik |\n|---|---|")
    for i, t in enumerate(waktu["serial"], 1):
        out.append(f"| {i} | {t:.3f} |")
    out.append(f"\nMedian serial = **{ts:.3f} s** ({'>= 30 s: LULUS' if ts >= 30 else 'KURANG DARI 30 s: naikkan N!'}). Nilai Cek benar serial = {sorted(cek)[0] if len(cek) == 1 else 'TIDAK SAMA: ' + str(cek)}\n")
    pr = os.path.join(H, "profil.txt")
    if os.path.exists(pr):
        isi = open(pr, errors="replace").read().splitlines()
        i = next((k for k, l in enumerate(isi) if "ncalls" in l), None)
        if i is not None:
            out.append("### Profil (cProfile, 8 baris teratas, file hasil/profil.txt)\n```\n" + "\n".join(isi[i:i + 9]) + "\n```\n")
    out.append("## docs/02-bottleneck.md\n")
    try:
        kep2, r2 = baca_csv("rasio_cpu_wall.csv")
        agg = defaultdict(list)
        for r in r2:
            agg[(r["mode"], r["worker"])].append(r)
        out.append("### Rasio cpu/wall (median, hasil/rasio_cpu_wall.csv)\n")
        out.append("| mode | worker | wall (s) | cpu (s) | cpu/wall |\n|---|---|---|---|---|")
        for (m, w), v in agg.items():
            out.append(f"| {m} | {w} | {statistics.median(float(x['wall']) for x in v):.3f} | "
                       f"{statistics.median(float(x['cpu']) for x in v):.3f} | "
                       f"{statistics.median(float(x['rasio_cpu_per_wall']) for x in v):.3f} |")
        out.append("")
    except FileNotFoundError:
        out.append("(hasil/rasio_cpu_wall.csv belum ada)\n")
    out.append("## docs/04-laporan-speedup.md\n")
    out.append("### Tabel speedup (hasil/tabel_speedup.md)\n")
    out.append(open(os.path.join(H, "tabel_speedup.md")).read())
    out.append("### Fakta untuk bagian Analisis (dihitung dari CSV)\n")
    potong = math.ceil(n / 1000)
    w1 = statistics.median(waktu["1"]) if "1" in waktu else None
    if w1:
        out.append(f"- Biaya tambahan versi paralel: median `--worker 1` = {w1:.3f} s vs serial {ts:.3f} s (selisih {w1 - ts:+.3f} s, {100 * (w1 / ts - 1):+.2f}%).")
    out.append(f"- Banyak potong = ceil({n}/1000) = {potong}.")
    for p in sorted(int(k) for k in waktu if k != "serial"):
        out.append(f"- p = {p}: {potong} potong / {p} worker = {potong / p:.2f} potong per worker (sisa pembagian {potong % p}).")
    out.append("")
    with open(os.path.join(H, "ringkasan_docs.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    print("\n".join(out))


if __name__ == "__main__":
    main()
