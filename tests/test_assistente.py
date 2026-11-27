import unittest
from src.assistente import consultar, EXEMPLOS
class AssistenteTest(unittest.TestCase):
    def test_temas(self):
        for tema in EXEMPLOS:
            resultado = consultar(tema)
            self.assertEqual(resultado["tema"], tema)
            self.assertIn("int main(void)", resultado["codigo"])
    def test_normalizacao(self):
        self.assertEqual(consultar(" VETORES ")["tema"], "vetores")
    def test_desconhecido(self):
        with self.assertRaises(ValueError):
            consultar("outro")
if __name__ == "__main__":
    unittest.main()
