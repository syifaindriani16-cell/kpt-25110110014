"""Tes kebenaran: paralel = serial pada data kecil. Hanya unittest; data kecil dibangkitkan sendiri."""
import os
import sys
import tempfile
import unittest
from random import Random

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "src"))
sys.path.insert(0, os.path.join(RAIZ, "data"))

import gen_data  # noqa: E402
import inti      # noqa: E402
import serial    # noqa: E402
import paralel   # noqa: E402

N_KECIL = 350
POTONG_KECIL = 100   # 3 potong penuh + 1 potong sisa


def jalan_acuan(seed_r, sumur, lebar=2000, tinggi=60, langkah_max=20000):
    """Pembanding ditulis dengan cara lain (daftar arah, himpunan sumur) untuk menguji inti.jalan_partikel."""
    rng = Random(seed_r)
    x, y = 0, 30
    kena = set()
    for langkah in range(1, langkah_max + 1):
        u = rng.random()
        if u < 0.6:
            dx, dy = 1, 0
        elif u < 0.7:
            dx, dy = -1, 0
        elif u < 0.85:
            dx, dy = 0, -1
        else:
            dx, dy = 0, 1
        nx, ny = x + dx, y + dy
        if nx < 0:
            nx = x - dx
        if ny < 0 or ny > tinggi - 1:
            ny = y - dy
        x, y = nx, ny
        for k, s in enumerate(sumur):
            if (x, y) == s:
                kena.add(k)
        if x == lebar:
            return True, kena, langkah
    return False, kena, langkah


class TesKasus21(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.dir = cls.tmp.name
        cls.sumur = gen_data.tulis(cls.dir, N_KECIL, potong=POTONG_KECIL)
        cls.s = serial.jalankan(cls.dir)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_generator_sumur(self):
        a = gen_data.bangun_sumur()
        self.assertEqual(a, gen_data.bangun_sumur())          # deterministik dari SEED
        self.assertEqual(len(a), 12)
        for x, y in a:
            self.assertIn(y, (0, 59))                         # di tepi sungai
            self.assertTrue(1 <= x <= 1999)

    def test_inti_sama_dengan_acuan(self):
        meta, peta = inti.baca_data(self.dir)
        for r in range(25):
            seed_r = meta["seed"] * 1000003 + r
            sampai, kena, langkah = inti.jalan_partikel(seed_r, peta)
            a_sampai, a_kena, a_langkah = jalan_acuan(seed_r, self.sumur)
            self.assertEqual((sampai, langkah), (a_sampai, a_langkah))
            self.assertEqual({k for k in range(12) if (kena >> k) & 1}, a_kena)

    def test_serial_deterministik(self):
        h = serial.jalankan(self.dir)
        self.assertEqual(inti.cek_benar(h["ujung"], h["sumur"], h["langkah"]),
                         inti.cek_benar(self.s["ujung"], self.s["sumur"], self.s["langkah"]))

    def test_paralel_sama_dengan_serial(self):
        cek_serial = inti.cek_benar(self.s["ujung"], self.s["sumur"], self.s["langkah"])
        for p in (1, 2, 3):
            with self.subTest(worker=p):
                h = paralel.jalankan(self.dir, p)
                self.assertEqual(h["ujung"], self.s["ujung"])
                self.assertEqual(h["sumur"], self.s["sumur"])
                self.assertEqual(h["langkah"], self.s["langkah"])
                self.assertEqual(inti.cek_benar(h["ujung"], h["sumur"], h["langkah"]), cek_serial)

    def test_invarian(self):
        s = self.s
        self.assertLessEqual(s["ujung"], N_KECIL)
        for v in s["sumur"]:
            self.assertLessEqual(v, N_KECIL)
        self.assertLessEqual(s["langkah"], N_KECIL * 20000)
        self.assertGreater(s["ujung"], 0)

    def test_batas_langkah(self):
        meta, peta = inti.baca_data(self.dir)
        u, sm, l = inti.hitung_potong(0, 50, 50, meta["seed"], peta, langkah_max=10)
        self.assertEqual((u, l), (0, 50 * 10))                # 10 langkah tidak cukup mencapai x = 2000

    def test_potong_dari_data_bukan_dari_worker(self):
        meta, peta = inti.baca_data(self.dir)
        sebagian = [inti.hitung_potong(p, N_KECIL, POTONG_KECIL, meta["seed"], peta)
                    for p in range(inti.banyak_potong(N_KECIL, POTONG_KECIL))]
        self.assertEqual(len(sebagian), 4)
        self.assertEqual(inti.gabung(sebagian)[2], self.s["langkah"])


if __name__ == "__main__":
    unittest.main()
