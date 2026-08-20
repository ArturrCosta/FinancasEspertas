import re

from app.ml.classificador import classificador


PADRAO_VALOR = re.compile(
    r"(?<!\w)(?:R\$\s*)?"
    r"(?P<valor>\d{1,3}(?:\.\d{3})+(?:,\d{1,2})?|\d+(?:[,.]\d{1,2})?)"
    r"(?:\s*(?:reais?|BRL))?(?!\w)",
    re.IGNORECASE,
)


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
    descricao = re.sub(r"\s+", " ", descricao).strip(" ,.-")
    descricao = re.sub(
        r"\s+(?:em|no|na|nos|nas|com|de|por)$",
        "",
        descricao,
        flags=re.IGNORECASE,
    )
    descricao = descricao[:200].rstrip()

    return descricao[:1].upper() + descricao[1:] if descricao else "Gasto"


def analisar_gasto(texto: str) -> dict[str, str | float]:

    valor = extrair_valor(texto)

    if valor is None or valor <= 0:
        raise ValueError("Não foi possível identificar um valor válido no texto")

    categoria = classificador.classificar(texto)

    return {
        "descricao": extrair_descricao(texto),
        "valor": valor,
        "categoria": categoria
    }
