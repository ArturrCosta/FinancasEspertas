from pydantic import BaseModel


class GastoCriacao(BaseModel):
    descricao: str
    valor: float
    categoria: str