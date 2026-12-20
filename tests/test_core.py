import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from bloglisto.core import draft

FUENTE = ("Según el informe anual de la cámara de comercio local, las pymes que "
          "digitalizaron su catálogo vendieron un 18 por ciento más durante el año "
          "pasado, con datos relevados en 240 negocios de la provincia.\n\n"
          "El mismo informe señala que el costo inicial promedio fue de 300 euros "
          "y que la mayoría recuperó la inversión en menos de seis meses de uso.")

class TestBlogListo(unittest.TestCase):
    def test_con_fuentes(self):
        r = draft("Catálogos digitales", FUENTE)
        self.assertEqual(r["estado"], "borrador"); self.assertEqual(r["fuentes"], 2)
    def test_cita_fuente(self):
        self.assertIn("18 por ciento", draft("Tema", FUENTE)["borrador"])
    def test_sin_fuentes(self):
        r = draft("Tema", "poco")
        self.assertEqual(r["estado"], "sin_fuentes"); self.assertIn("sin_fuentes", r["borrador"])
    def test_vacio(self): self.assertEqual(draft("Tema", "")["estado"], "sin_fuentes")
    def test_no_inventa_cifras(self):
        r = draft("Tema", "")
        self.assertNotIn("18 por ciento", r["borrador"])
    def test_estructura(self):
        b = draft("Tema", FUENTE)["borrador"]
        for s in ("El problema", "Lo que dicen las fuentes", "Ejemplo concreto", "Cierre"):
            self.assertIn(s, b)
    def test_objetivo_palabras(self):
        self.assertIn("600-900", draft("Tema", FUENTE)["borrador"])
    def test_tema_en_titulo(self):
        self.assertTrue(draft("Mi tema", FUENTE)["borrador"].startswith("# Mi tema"))

if __name__ == "__main__": unittest.main()
