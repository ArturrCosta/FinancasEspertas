from datetime import datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, Field, field_validator


class MetaCriacao(BaseModel):
    nome: str = Field(min_length=1, max_length=200)
    valor_objetivo: Decimal = Field(gt=0, decimal_places=2)

    @field_validator("nome")
    @classmethod
    def limpar_nome(cls, nome: str) -> str:
        nome = nome.strip()
        if not nome:
            raise ValueError("O nome da meta não pode estar vazio")
        return nome


class MovimentacaoCriacao(BaseModel):
    valor: Decimal = Field(gt=0, decimal_places=2)


class MetaResposta(MetaCriacao):
    id: int
    status: Literal["ativa", "concluida"] = "ativa"
    concluida_em: datetime | None = None
    created_at: datetime | None = None


class CarteiraResposta(BaseModel):
    saldo: Decimal
    metas_concluidas: int


class MovimentacaoResposta(BaseModel):
    id: int
    tipo: Literal["deposito", "retirada", "compra", "migracao"]
    valor: Decimal
    meta_id: int | None = None
    created_at: datetime | None = None


class CompraMetaResposta(BaseModel):
    meta: MetaResposta
    carteira: CarteiraResposta
