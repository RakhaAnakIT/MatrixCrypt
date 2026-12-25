"""Jalankan dari folder MatrixCrypt dengan python -m unittest discover -s tests -v."""
import csv
import unittest
from pathlib import Path

from streamlit.testing.v1 import AppTest
from modules import matrix as m
from modules.hill_cipher import (
    angka_ke_teks, bentuk_vektor, bersihkan_pesan, hapus_padding,
    tambah_padding, teks_ke_angka,
)

ROOT = Path(__file__).resolve().parents[1]
KUNCI = [[3, 3], [2, 5]]


def transformasi(teks, kunci):
    blok = bentuk_vektor(teks_ke_angka(teks))
    hasil = [m.modulo_vektor(m.kali_matriks(kunci, v)) for v in blok]
    return angka_ke_teks(hasil)


class Matematika(unittest.TestCase):
    def test_hitung_manual_ra(self):
        self.assertEqual(m.hitung_determinan(3, 3, 2, 5), 9)
        hasil = m.kali_matriks(KUNCI, [[17], [0]])
        self.assertEqual(hasil, [[51], [34]])
        self.assertEqual(m.modulo_vektor(hasil), [[25], [8]])

    def test_invers_dan_identitas(self):
        for k in [KUNCI, [[5, 2], [3, 7]], [[0, 1], [1, 0]], [[-1, 0], [0, 1]]]:
            inv = m.invers_matriks(k)
            for i in range(2):
                kolom = [[inv[0][i]], [inv[1][i]]]
                hasil = m.modulo_vektor(m.kali_matriks(k, kolom))
                self.assertEqual(hasil, [[1-i], [i]])

    def test_kunci_ditolak(self):
        for det in [0, -2, 6, 13, 26]:
            self.assertFalse(m.validasi_kunci(det))
            self.assertIsNone(m.invers_matriks([[1, 0], [0, det]]))

    def test_kasus_csv(self):
        with (ROOT / "tests/kasus.csv").open(encoding="utf-8") as file:
            for kasus in csv.DictReader(file):
                with self.subTest(pesan=kasus["input"]):
                    teks = bersihkan_pesan(kasus["input"])
                    self.assertEqual(teks, kasus["bersih"])
                    blok = tambah_padding(teks)
                    self.assertEqual(blok, kasus["padding"])
                    kode = transformasi(blok, KUNCI)
                    self.assertEqual(kode, kasus["ciphertext"])
                    self.assertEqual(transformasi(kode, m.invers_matriks(KUNCI)), blok)

    def test_satu_padding(self):
        self.assertEqual(hapus_padding("BOXX"), "BOX")
        self.assertEqual(hapus_padding("HALO"), "HALO")


class Antarmuka(unittest.TestCase):
    def setUp(self):
        self.app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=20).run()

    def cek(self):
        self.assertFalse(self.app.exception.values, self.app.exception.values)

    def test_enkripsi_dan_reset(self):
        a = self.app
        a.button[0].click().run()
        a.text_area[0].set_value("Rakha").run()
        a.button[0].click().run()
        self.assertEqual(a.text_area(key="hasil_enkripsi").value, "ZIZDRL")
        a.number_input(key="enc_d").set_value(4).run()
        self.assertTrue(a.button[0].disabled)
        self.assertEqual(a.text_area(key="hasil_enkripsi").value, "")
        a.button[1].click().run()
        self.assertFalse(a.button[0].disabled)
        self.assertEqual(a.text_area[0].value, "")
        self.cek()

    def test_input_kosong(self):
        a = self.app
        a.button[0].click().run()
        for teks in ["", "123!"]:
            a.text_area[0].set_value(teks).run()
            a.button[0].click().run()
            self.assertTrue(a.warning.values)
            self.assertEqual(a.text_area(key="hasil_enkripsi").value, "")
            self.cek()

    def test_dekripsi_padding_dan_navigasi(self):
        a = self.app
        a.button[1].click().run()
        a.text_area[0].set_value("ABC").run()
        self.assertTrue(a.button[0].disabled)
        a.text_area[0].set_value("ZIZDRL").run()
        a.button[0].click().run()
        self.assertEqual(a.code.values[-1], "RAKHAX")
        a.checkbox[0].check().run()
        self.assertEqual(a.code.values[-1], "RAKHA")
        a.checkbox[0].uncheck().run()
        self.assertEqual(a.code.values[-1], "RAKHAX")
        a.radio[0].set_value("Dashboard").run()
        a.button[1].click().run()
        self.assertEqual(a.text_area[0].value, "")
        self.assertEqual(a.session_state.hasil_dekripsi, "")
        self.cek()

    def test_eksplorasi(self):
        a = self.app
        a.radio[0].set_value("Dekripsi").run()
        self.assertEqual([tab.label for tab in a.tabs], ["OBE", "SPL", "Eigen"])
        self.assertIn("101/9", str(a.tabs[1].markdown.values))
        self.assertEqual(len(a.tabs[2].success), 2)
        for nama, nilai in zip("abcd", [1, 2, 2, 4]):
            a.number_input(key="dec_" + nama).set_value(nilai)
        a.run()
        self.assertTrue(a.tabs[0].warning.values)
        self.assertTrue(a.button[0].disabled)
        self.cek()

    def test_tentang(self):
        self.app.radio[0].set_value("Tentang").run()
        self.assertIn("Tentang MatrixCrypt", self.app.title.values)
        self.cek()
