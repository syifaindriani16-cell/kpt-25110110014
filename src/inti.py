"""Inti komputasi Kasus 21: jalan acak partikel limbah (dipakai serial, paralel, dan nanti worker PAS)."""
import json
import os
from random import Random

MOD = (1 << 61) - 1
Y_AWAL = 30
LANGKAH_MAX = 20000
JUMLAH_SUMUR = 12
# peluang kumulatif satu rng.random() per langkah
P_MAJU, P_MUNDUR, P_KIRI = 0.6, 0.7, 0.85


def baca_data(data_dir):
    """Membaca berkas masukan (ikut waktu ukur). Kembalikan (meta, peta_sumur).
    peta_sumur: {x * tinggi + y: bitmask sumur}."""
    with open(os.path.join(data_dir, "meta.json")) as f:
        meta = json.load(f)
    tinggi = meta["tinggi"]
    peta = {}
    with open(os.path.join(data_dir, "sumur.txt")) as f:
        for k, baris in enumerate(f):
            x, y = map(int, baris.split())
            kunci = x * tinggi + y
            peta[kunci] = peta.get(kunci, 0) | (1 << k)
    return meta, peta


def jalan_partikel(seed_partikel, peta, lebar=2000, tinggi=60, langkah_max=LANGKAH_MAX):
    """Satu partikel. Kembalikan (sampai_ujung, bitmask_sumur_tersentuh, banyak_langkah).
    Tepi memantul: langkah yang keluar grid diganti langkah berlawanan."""
    rnd = Random(seed_partikel).random
    x = 0
    y = Y_AWAL
    ymax = tinggi - 1
    kena = 0
    langkah = 0
    while langkah < langkah_max:
        langkah += 1
        u = rnd()
        if u < 0.6:
            x += 1
        elif u < 0.7:
            x = x - 1 if x > 0 else 1
        elif u < 0.85:
            y = y - 1 if y > 0 else 1
        else:
            y = y + 1 if y < ymax else ymax - 1
        if y == 0 or y == ymax:
            m = peta.get(x * tinggi + y)
            if m:
                kena |= m
        if x == lebar:
            return True, kena, langkah
    return False, kena, langkah


def hitung_potong(potong, n, ukuran, seed, peta, lebar=2000, tinggi=60, langkah_max=LANGKAH_MAX):
    """Potong ke-`potong` = partikel r dari potong*ukuran sampai min(n, (potong+1)*ukuran)-1.
    Partikel r memakai rng(r) = Random(seed * 1000003 + r).
    Kembalikan (ujung, [12 hitungan sumur], total_langkah) -- semuanya bilangan bulat."""
    awal = potong * ukuran
    akhir = min(n, awal + ukuran)
    ujung = 0
    langkah_total = 0
    sumur = [0] * JUMLAH_SUMUR
    for r in range(awal, akhir):
        sampai, kena, langkah = jalan_partikel(seed * 1000003 + r, peta, lebar, tinggi, langkah_max)
        langkah_total += langkah
        if sampai:
            ujung += 1
        if kena:
            for k in range(JUMLAH_SUMUR):
                if (kena >> k) & 1:
                    sumur[k] += 1
    return ujung, sumur, langkah_total


def banyak_potong(n, ukuran):
    return (n + ukuran - 1) // ukuran


def gabung(daftar_hasil):
    """Tahap gabung: menjumlahkan hasil potong menurut urutan nomor potong."""
    ujung = 0
    langkah = 0
    sumur = [0] * JUMLAH_SUMUR
    for u, s, l in daftar_hasil:
        ujung += u
        langkah += l
        for k in range(JUMLAH_SUMUR):
            sumur[k] += s[k]
    return ujung, sumur, langkah


def cek_benar(ujung, sumur, langkah):
    """cs([ujung, 12 sumur, total langkah]) = jumlah (k+1) * nilai_k mod 2^61 - 1."""
    daftar = [ujung] + list(sumur) + [langkah]
    return sum((k + 1) * v for k, v in enumerate(daftar)) % MOD


def cetak(ujung, sumur, langkah, t_baca, t_hitung, t_gabung, t_total, extra=""):
    print(f"BACA={t_baca:.4f}")
    print(f"HITUNG={t_hitung:.4f}")
    print(f"GABUNG={t_gabung:.6f}")
    print(f"DETIK={t_total:.4f}")
    print(f"MENCAPAI_UJUNG={ujung}")
    print("SUMUR=" + ",".join(map(str, sumur)))
    print(f"TOTAL_LANGKAH={langkah}")
    print(f"CEK={cek_benar(ujung, sumur, langkah)}")
