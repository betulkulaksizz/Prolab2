import unittest
from program import Kitap, Kutuphane


class TestKitap(unittest.TestCase):

    def test_kitap_olusturma(self):
        kitap = Kitap("1984", "George Orwell", 1949)
        self.assertEqual(kitap.isim, "1984")
        self.assertEqual(kitap.yazar, "George Orwell")
        self.assertEqual(kitap.yil, 1949)

    def test_kitap_str(self):
        kitap = Kitap("Simyacı", "Paulo Coelho", 1988)
        beklenen = "Kitap: Simyacı, Yazar: Paulo Coelho, Yıl: 1988"
        self.assertEqual(str(kitap), beklenen)


class TestKutuphane(unittest.TestCase):

    def setUp(self):
        """Her testten önce temiz kütüphane"""
        self.kutuphane = Kutuphane()
        self.kitap1 = Kitap("Dune", "Frank Herbert", 1965)
        self.kitap2 = Kitap("1984", "George Orwell", 1949)

        self.kutuphane.kitap_ekle(self.kitap1)
        self.kutuphane.kitap_ekle(self.kitap2)

    # --- EKLEME ---
    def test_kitap_ekle(self):
        self.assertEqual(len(self.kutuphane.kitaplar), 2)

    # --- ARAMA ---
    def test_kitap_ara_bulunur(self):
        kitap = self.kutuphane.kitap_ara("Dune")
        self.assertIsNotNone(kitap)
        self.assertEqual(kitap.yazar, "Frank Herbert")

    def test_kitap_ara_bulunamaz(self):
        kitap = self.kutuphane.kitap_ara("Harry Potter")
        self.assertIsNone(kitap)

    # --- SILME ---
    def test_kitap_sil(self):
        self.kutuphane.kitap_sil("Dune")
        self.assertEqual(len(self.kutuphane.kitaplar), 1)

    def test_kitap_sil_yoksa(self):
        self.kutuphane.kitap_sil("Yok Kitap")
        self.assertEqual(len(self.kutuphane.kitaplar), 2)

    # --- LISTELEME ---
    def test_kitaplari_listele(self):
        liste = self.kutuphane.kitaplari_listele()
        self.assertEqual(len(liste), 2)
        self.assertIn(self.kitap1, liste)
        self.assertIn(self.kitap2, liste)


if __name__ == "__main__":
    unittest.main()
