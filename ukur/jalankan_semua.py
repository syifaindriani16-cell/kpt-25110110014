"""Menjalankan semua tahap pengukuran PTS berurutan. Jalankan dari akar repo:

    python ukur/jalankan_semua.py

Prasyarat: data sudah dibangkitkan (python data/gen_data.py --n <N>). Colokkan charger, tutup aplikasi lain,
jangan dipakai selama berjalan (perkiraan 15-25 menit untuk N dengan serial ~40 detik).
"""
import os
import subprocess
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PY = sys.executable


def jalan(judul, perintah, keluar=None):
    print(f"\n=== {judul} ===", flush=True)
    if keluar:
        with open(os.path.join(RAIZ, keluar), "w", encoding="utf-8") as f:
            r = subprocess.run(perintah, cwd=RAIZ, stdout=f, stderr=subprocess.STDOUT)
    else:
        r = subprocess.run(perintah, cwd=RAIZ)
    if r.returncode != 0:
        sys.exit(f"GAGAL pada tahap: {judul}")


def main():
    if not os.path.exists(os.path.join(RAIZ, "data", "meta.json")):
        sys.exit("Data belum ada. Jalankan: python data/gen_data.py --n <N>")
    os.makedirs(os.path.join(RAIZ, "hasil"), exist_ok=True)
    jalan("1/6 tes kebenaran", [PY, "-m", "unittest", "discover", "-s", "tests", "-v"], "hasil/test_benar.txt")
    baris = [l for l in open(os.path.join(RAIZ, "hasil", "test_benar.txt"), encoding="utf-8").read().splitlines() if l.strip()]
    if baris[-1].strip() != "OK":
        sys.exit("TES GAGAL, lihat hasil/test_benar.txt:\n" + "\n".join(baris[-15:]))
    print("tes OK")
    jalan("2/6 rasio cpu/wall (thread lawan proses)", [PY, "ukur/proto_thread_proses.py"])
    jalan("3/6 profil cProfile serial", [PY, "-m", "cProfile", "-s", "cumtime", "src/serial.py"], "hasil/profil.txt")
    jalan("4/6 ukur skala", [PY, "ukur/ukur_skala.py"])
    jalan("5/6 analisis speedup", [PY, "ukur/analisis.py"])
    jalan("6/6 ringkasan untuk docs", [PY, "ukur/buat_ringkasan.py"])
    print("\nSELESAI. Buka hasil/ringkasan_docs.md untuk bahan docs/01, 02, 04. Commit folder hasil/.")


if __name__ == "__main__":
    main()
