import unittest

from app.services.analise import analisar_gasto, analisar_gastos


class AnaliseGastosTest(unittest.TestCase):
    def test_classifica_a_descricao_limpa(self):
        self.assertEqual(
            analisar_gasto("Gastei 80 no supermercado"),
            {
                "descricao": "Supermercado",
                "valor": 80.0,
                "categoria": "Alimentação",
            },
        )

    def test_separa_gastos_com_valor_antes_da_descricao(self):
        self.assertEqual(
            analisar_gastos("Gastei 50 no mercado e 20 no Uber"),
            [
                {
                    "descricao": "Mercado",
                    "valor": 50.0,
                    "categoria": "Alimentação",
                },
                {
                    "descricao": "Uber",
                    "valor": 20.0,
                    "categoria": "Transporte",
                },
            ],
        )

    def test_separa_gastos_com_valor_depois_da_descricao(self):
        self.assertEqual(
            analisar_gastos("mercado 50, cinema 30"),
            [
                {
                    "descricao": "Mercado",
                    "valor": 50.0,
                    "categoria": "Alimentação",
                },
                {
                    "descricao": "Cinema",
                    "valor": 30.0,
                    "categoria": "Lazer",
                },
            ],
        )

    def test_separa_tres_gastos_com_valores_monetarios(self):
        resultados = analisar_gastos(
            "R$ 50,00 no mercado; R$ 20,50 no Uber e R$ 30 no cinema"
        )

        self.assertEqual([gasto["valor"] for gasto in resultados], [50.0, 20.5, 30.0])
        self.assertEqual(
            [gasto["categoria"] for gasto in resultados],
            ["Alimentação", "Transporte", "Lazer"],
        )

    def test_mantem_descricao_composta_com_um_unico_valor(self):
        resultado = analisar_gastos("Comprei pão e leite por 30")

        self.assertEqual(len(resultado), 1)
        self.assertEqual(resultado[0]["descricao"], "Pão e leite")
        self.assertEqual(resultado[0]["valor"], 30.0)

    def test_rejeita_varios_valores_sem_separador(self):
        with self.assertRaisesRegex(ValueError, "Separe cada gasto"):
            analisar_gastos("50 mercado 20 Uber")


if __name__ == "__main__":
    unittest.main()
