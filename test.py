import io
import unittest
from contextlib import redirect_stdout

from buku import Buku


class TestBuku(unittest.TestCase):
    def setUp(self):
        self.buku = Buku(
            kode_buku="BK-001",
            judul="Clean Code",
            penulis="Robert C. Martin",
            penerbit="Prentice Hall",
            tahun_terbit=2008,
        )

    def test_getters_dan_enkapsulasi(self):
        self.assertEqual(self.buku.get_kode_buku(), "BK-001")
        self.assertEqual(self.buku.get_judul(), "Clean Code")
        self.assertEqual(self.buku.get_penulis(), "Robert C. Martin")
        self.assertEqual(self.buku.get_penerbit(), "Prentice Hall")
        self.assertEqual(self.buku.get_tahun_terbit(), 2008)

        with self.assertRaises(AttributeError):
            _ = self.buku.__judul

    def test_perbarui_atribut_tidak_mengubah_kode_buku(self):
        self.buku.perbarui_atribut(
            judul="Clean Code (Ed. 2)",
            penulis="Robert C. Martin",
            penerbit="Pearson",
            tahun_terbit=2020,
        )
        self.assertEqual(self.buku.get_kode_buku(), "BK-001")
        self.assertEqual(self.buku.get_judul(), "Clean Code (Ed. 2)")
        self.assertEqual(self.buku.get_penerbit(), "Pearson")
        self.assertEqual(self.buku.get_tahun_terbit(), 2020)

    def test_ke_tuple(self):
        hasil = self.buku.ke_tuple()
        self.assertIsInstance(hasil, tuple)
        self.assertEqual(
            hasil,
            ("BK-001", "Clean Code", "Robert C. Martin", "Prentice Hall", 2008),
        )

    def test_tampilkan_info(self):
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            self.buku.tampilkan_info()
        output = buffer.getvalue()

        self.assertIn("BK-001", output)
        self.assertIn("Clean Code", output)
        self.assertIn("Robert C. Martin", output)
        self.assertIn("Prentice Hall", output)
        self.assertIn("2008", output)


if __name__ == "__main__":
    unittest.main()