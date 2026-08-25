import unittest

from app.ml.classificador import classificador


class ClassificadorPalavrasChaveTest(unittest.TestCase):
    def test_normaliza_maiusculas_acentos_e_pontuacao(self):
        self.assertEqual(classificador.classificar("Conta de ÁGUA!"), "Moradia")

    def test_reconhece_aliases_de_plural(self):
        self.assertEqual(classificador.classificar("dois livros"), "Educação")
        self.assertEqual(classificador.classificar("nos restaurantes"), "Alimentação")

    def test_prioriza_expressoes_especificas(self):
        self.assertEqual(
            classificador.classificar("material de construção"),
            "Moradia",
        )
        self.assertEqual(classificador.classificar("material escolar"), "Educação")
        self.assertEqual(classificador.classificar("posto de gasolina"), "Transporte")
        self.assertEqual(classificador.classificar("conta de luz"), "Moradia")
        self.assertEqual(classificador.classificar("lançamento Netflix"), "Lazer")

    def test_nao_pontua_palavra_repetida(self):
        self.assertEqual(
            classificador.classificar("mercado mercado mercado e gasolina"),
            "Outros",
        )

    def test_retorna_outros_em_empate(self):
        self.assertEqual(classificador.classificar("Uber para o cinema"), "Outros")

    def test_retorna_outros_sem_correspondencia(self):
        self.assertEqual(classificador.classificar("mensalidade da academia"), "Outros")


if __name__ == "__main__":
    unittest.main()
