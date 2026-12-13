"""Pengukuran skala PTS. Menulis hasil/ukur_skala.csv dan hasil/fraksi_serial.csv.

python ukur/ukur_skala.py
Colokkan charger, tutup aplikasi lain. Data harus sudah dibangkitkan (data/gen_data.py --n N).
"""
import argparse
import json
import os
import re
import statistics
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mesin

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def daftar_worker(core):
    p, hasil = 1, []
    while p < core:
        hasil.append(p)
        p *= 2
    hasil.append(core)
    return hasil


def jalan(perintah):
    r = subprocess.run(perintah, capture_output=True, text=True, cwd=RAIZ)
    if r.returncode != 0:
        sys.exit(f"GAGAL: {perintah}\n{r.stderr}")
    return dict(re.findall(r"^([A-Z_]+)=(.*)$", r.stdout, re.M))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ulang-serial", type=int, default=5)
    ap.add_argument("--ulang", type=int, default=3)
    a = ap.parse_args()
    core = os.cpu_count()
    with open(os.path.join(RAIZ, "data", "meta.json")) as f:
        n = json.load(f)["n"]
    out = os.path.join(RAIZ, "hasil", "ukur_skala.csv")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    py = sys.executable
    cek_semua, fraksi = set(), []
    with open(out, "w", newline="") as f, open(os.path.join(RAIZ, "hasil", "fraksi_serial.csv"), "w") as ff:
        f.write(f"# mesin: {mesin.ringkas()}\n# perintah: python ukur/ukur_skala.py\n# N: {n}\n")
        f.write("worker,ulangan,detik,cek\n")
        ff.write("ulangan,baca,hitung,gabung,fraksi_serial\n")
        for u in range(1, max(a.ulang_serial, a.ulang) + 1):
            if u <= a.ulang_serial:
                h = jalan([py, "src/serial.py"])
                f.write(f"serial,{u},{h['DETIK']},{h['CEK']}\n"); f.flush()
                cek_semua.add(h["CEK"])
                b, c, g, t = (float(h[k]) for k in ("BACA", "HITUNG", "GABUNG", "DETIK"))
                ff.write(f"{u},{b},{c},{g},{(b + g) / t:.6f}\n"); ff.flush()
                print(f"serial  ulangan {u}: {h['DETIK']} s", flush=True)
            if u <= a.ulang:
                for p in daftar_worker(core):
                    h = jalan([py, "src/paralel.py", "--worker", str(p)])
                    f.write(f"{p},{u},{h['DETIK']},{h['CEK']}\n"); f.flush()
                    cek_semua.add(h["CEK"])
                    print(f"worker {p:>2} ulangan {u}: {h['DETIK']} s", flush=True)
    if len(cek_semua) != 1:
        sys.exit(f"PERINGATAN: kolom cek tidak sama di semua baris: {cek_semua}")
    print(f"Selesai. cek sama di semua baris = {cek_semua.pop()}. CSV: {out}")


if __name__ == "__main__":
    main()
