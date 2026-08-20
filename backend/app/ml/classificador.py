import re


class ClassificadorNaiveBayes:

    def __init__(self):
        self.categorias = {
            "Alimentação": [
                "mercado",
                "supermercado",
                "comida",
                "lanche",
                "restaurante",
                "pizza",
                "hamburguer",
                "padaria",
                "almoço",
                "jantar"
            ],

            "Transporte": [
                "uber",
                "ônibus",
                "onibus",
                "gasolina",
                "combustível",
                "combustivel",
                "táxi",
                "taxi",
                "passagem",
                "estacionamento"
            ],

            "Lazer": [
                "cinema",
                "jogo",
                "games",
                "show",
                "festa",
                "parque",
                "streaming"
            ],

            "Educação": [
                "curso",
                "livro",
                "escola",
                "faculdade",
                "apostila",
                "material"
            ],

            "Moradia": [
                "aluguel",
                "luz",
                "água",
                "agua",
                "internet",
                "energia"
            ]
        }

    def tokenizar(self, texto):
        return re.findall(r"\b\w+\b", texto.lower())

    def listar_categorias(self):
        return [*self.categorias, "Outros"]

    def classificar(self, texto):

        palavras = self.tokenizar(texto)

        pontuacoes = {}

        for categoria, palavras_categoria in self.categorias.items():

            pontuacao = 0

            for palavra in palavras:
                if palavra in palavras_categoria:
                    pontuacao += 1

            pontuacoes[categoria] = pontuacao

        melhor_categoria = max(
            pontuacoes,
            key=pontuacoes.get
        )

        if pontuacoes[melhor_categoria] == 0:
            return "Outros"

        return melhor_categoria


classificador = ClassificadorNaiveBayes()
