from datetime import datetime

from pydantic import BaseModel, Field, field_validator


class TextoGasto(BaseModel):
    texto: str = Field(min_length=1, max_length=500)

    @field_validator("texto")
    @classmethod
    def limpar_texto(cls, texto: str) -> str:
        texto = texto.strip()
        if not texto:
            raise ValueError("O texto do gasto não pode estar vazio")
        return texto


class GastoCriacao(BaseModel):
    descricao: str = Field(min_length=1, max_length=200)
    valor: float = Field(gt=0, allow_inf_nan=False)
    categoria: str = Field(min_length=1, max_length=100)

    @field_validator("descricao", "categoria")
    @classmethod
    def limpar_campos_texto(cls, valor: str) -> str:
        valor = valor.strip()
        if not valor:
            raise ValueError("O campo não pode estar vazio")
        return valor


class GastoResposta(BaseModel):
    id: int
    descricao: str
    valor: float
    categoria: str
    created_at: datetime | None = None
