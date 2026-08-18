from pydantic import BaseModel


class GastoCriacao(BaseModel):
    descricao: str
    valor: float
    categoria: str


class GastoResposta(BaseModel):
    id: int
    descricao: str
    valor: float
    categoria: str