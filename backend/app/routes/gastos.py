from fastapi import APIRouter
from app.schemas.gastos import GastoCriacao
from app.database import supabase


router = APIRouter(
    prefix="/gastos",
    tags=["Gastos"]
)


@router.post("/")
def criar_gasto(gasto: GastoCriacao):
    dados = {
        "descricao": gasto.descricao,
        "valor": gasto.valor,
        "categoria": gasto.categoria
    }

    resultado = supabase.table("gastos").insert(dados).execute()

    return resultado.data[0]


@router.get("/")
def listar_gastos():
    resultado = supabase.table("gastos").select("*").execute()

    return resultado.data