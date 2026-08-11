from fastapi import APIRouter
from app.schemas.gastos import GastoCriacao


router = APIRouter(
    prefix="/gastos",
    tags=["Gastos"]
)


@router.get("/")
def listar_gastos():
    return {
        "mensagem": "Lista de gastos"
    }


@router.post("/")
def criar_gasto(gasto: GastoCriacao):
    return {
        "mensagem": "Gasto recebido com sucesso!",
        "gasto": gasto
    }