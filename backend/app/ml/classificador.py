import re
import unicodedata


CATEGORIAS = ("Alimentação", "Transporte", "Lazer", "Educação", "Moradia")

ALIASES = {
    "cursos": "curso",
    "livros": "livro",
    "restaurantes": "restaurante",
    "supermercados": "supermercado",
}

PALAVRAS = {
    "Alimentação": {
        "mercado": 2,
        "supermercado": 2,
        "comida": 2,
        "lanche": 2,
        "restaurante": 2,
        "pizza": 2,
        "hamburguer": 2,
        "padaria": 2,
        "almoco": 2,
        "jantar": 2,
    },
    "Transporte": {
        "uber": 2,
        "onibus": 2,
        "gasolina": 2,
        "combustivel": 2,
        "taxi": 2,
        "passagem": 2,
        "estacionamento": 2,
        "posto": 2,
        "abastecimento": 2,
    },
    "Lazer": {
        "cinema": 2,
        "jogo": 2,
        "games": 2,
        "show": 2,
        "festa": 2,
        "parque": 2,
        "streaming": 2,
        "netflix": 2,
    },
    "Educação": {
        "curso": 2,
        "livro": 2,
        "escola": 2,
        "faculdade": 2,
        "apostila": 2,
        "material": 1,
    },
    "Moradia": {
        "aluguel": 2,
        "luz": 2,
        "agua": 2,
        "internet": 2,
        "energia": 2,
    },
}

EXPRESSOES = {
    "Alimentação": {"pedido de comida": 3},
    "Transporte": {"posto de gasolina": 3},
    "Lazer": {
        "assinatura netflix": 3,
        "lancamento netflix": 3,
    },
    "Educação": {"material escolar": 3},
    "Moradia": {
        "material de construcao": 3,
        "conta de agua": 3,
        "conta de luz": 3,
    },
}


def _sem_acentos(texto: str) -> str:
    decomposicao = unicodedata.normalize("NFKD", texto)
    return "".join(
        caractere
        for caractere in decomposicao
        if not unicodedata.combining(caractere)
    )


class ClassificadorPalavrasChave:
    def tokenizar(self, texto: str) -> list[str]:
        texto_normalizado = _sem_acentos(texto.casefold())
        palavras = re.findall(r"\b\w+\b", texto_normalizado)
        return [ALIASES.get(palavra, palavra) for palavra in palavras]

    def listar_categorias(self) -> list[str]:
        return [*CATEGORIAS, "Outros"]

    def classificar(self, texto: str) -> str:
        tokens = self.tokenizar(texto)
        palavras_unicas = set(tokens)
        texto_normalizado = f" {' '.join(tokens)} "
        pontuacoes = dict.fromkeys(CATEGORIAS, 0)

        for categoria in CATEGORIAS:
            for expressao, peso in EXPRESSOES.get(categoria, {}).items():
                if f" {expressao} " in texto_normalizado:
                    pontuacoes[categoria] += peso

            for palavra, peso in PALAVRAS[categoria].items():
                if palavra in palavras_unicas:
                    pontuacoes[categoria] += peso

        maior_pontuacao = max(pontuacoes.values())
        vencedoras = [
            categoria
            for categoria, pontuacao in pontuacoes.items()
            if pontuacao == maior_pontuacao
        ]

        if maior_pontuacao == 0 or len(vencedoras) != 1:
            return "Outros"

        return vencedoras[0]


classificador = ClassificadorPalavrasChave()
