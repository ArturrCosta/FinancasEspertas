from datetime import datetime

from pydantic import BaseModel, Field, field_validator


class MetaCriacao(BaseModel):
    nome: str = Field(min_length=1, max_length=200)
    valor_objetivo: float = Field(gt=0, allow_inf_nan=False)

    @field_validator("nome")
    @classmethod
    def limpar_nome(cls, nome: str) -> str:
        nome = nome.strip()
        if not nome:
            raise ValueError("O nome da meta não pode estar vazio")
        return nome


class ValorMetaAdicao(BaseModel):
    valor: float = Field(gt=0, allow_inf_nan=False)


class MetaResposta(MetaCriacao):
    id: int
    valor_atual: float
    created_at: datetime | None = None
