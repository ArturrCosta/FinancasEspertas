import re

from app.ml.classificador import classificador


def extrair_valor(texto):

    padrao = r"(\d+(?:[,.]\d{1,2})?)"

    resultado = re.search(padrao, texto)

    if not resultado:
        return None

    valor = resultado.group(1).replace(",", ".")

    return float(valor)


def analisar_gasto(texto):

    valor = extrair_valor(texto)

    categoria = classificador.classificar(texto)

    return {
        "descricao": texto,
        "valor": valor,
        "categoria": categoria
    }