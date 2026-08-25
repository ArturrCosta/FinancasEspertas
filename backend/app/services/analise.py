import re

from app.ml.classificador import classificador


PADRAO_VALOR = re.compile(
    r"(?<!\w)(?:R\$\s*)?"
    r"(?P<valor>\d{1,3}(?:\.\d{3})+(?:,\d{1,2})?|\d+(?:[,.]\d{1,2})?)"
    r"(?:\s*(?:reais?|BRL))?(?!\w)",
    re.IGNORECASE,
)

PADRAO_SEPARADOR = re.compile(r"\s*(?:;|,|\be\b)\s*", re.IGNORECASE)


def _converter_valor(valor: str) -> float:
    if "," in valor:
        valor = valor.replace(".", "").replace(",", ".")
    elif re.fullmatch(r"\d{1,3}(?:\.\d{3})+", valor):
        valor = valor.replace(".", "")

    return float(valor)


def extrair_valor(texto: str) -> float | None:
    resultado = PADRAO_VALOR.search(texto)

    if not resultado:
        return None

    return _converter_valor(resultado.group("valor"))


def extrair_descricao(texto: str) -> str:
    descricao = PADRAO_VALOR.sub(" ", texto, count=1)
    descricao = re.sub(
        r"^(?:eu\s+)?(?:gastei|paguei|comprei|desembolsei)\b",
        "",
        descricao,
        flags=re.IGNORECASE,
    )
    descricao = re.sub(
        r"^\s*(?:em|no|na|nos|nas|com|de|por)\s+",
        "",
        descricao,
        flags=re.IGNORECASE,
    )
    descricao = re.sub(r"\s+", " ", descricao).strip(" ,.-;")
    descricao = re.sub(
        r"\s+(?:em|no|na|nos|nas|com|de|por)$",
        "",
        descricao,
        flags=re.IGNORECASE,
    )
    descricao = descricao[:200].rstrip()

    return descricao[:1].upper() + descricao[1:] if descricao else "Gasto"


def separar_gastos(texto: str) -> list[str]:
    valores = list(PADRAO_VALOR.finditer(texto))

    if len(valores) <= 1:
        return [texto]

    cortes: list[tuple[int, int]] = []

    for valor_atual, proximo_valor in zip(valores, valores[1:]):
        intervalo = texto[valor_atual.end():proximo_valor.start()]
        separadores = list(PADRAO_SEPARADOR.finditer(intervalo))

        if not separadores:
            raise ValueError(
                "Separe cada gasto com vírgula, ponto e vírgula ou a palavra 'e'"
            )

        separador = separadores[-1]
        cortes.append(
            (
                valor_atual.end() + separador.start(),
                valor_atual.end() + separador.end(),
            )
        )

    trechos: list[str] = []
    inicio = 0

    for inicio_separador, fim_separador in cortes:
        trechos.append(texto[inicio:inicio_separador].strip())
        inicio = fim_separador

    trechos.append(texto[inicio:].strip())

    if any(len(PADRAO_VALOR.findall(trecho)) != 1 for trecho in trechos):
        raise ValueError("Não foi possível associar cada valor a um gasto")

    return trechos


def analisar_gasto(texto: str) -> dict[str, str | float]:
    valor = extrair_valor(texto)

    if valor is None or valor <= 0:
        raise ValueError("Não foi possível identificar um valor válido no texto")

    descricao = extrair_descricao(texto)

    return {
        "descricao": descricao,
        "valor": valor,
        "categoria": classificador.classificar(descricao),
    }


def analisar_gastos(texto: str) -> list[dict[str, str | float]]:
    return [analisar_gasto(trecho) for trecho in separar_gastos(texto)]
