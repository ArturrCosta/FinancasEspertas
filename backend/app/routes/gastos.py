from fastapi import APIRouter, HTTPException, status

from app.database import supabase
from app.ml.classificador import classificador
from app.schemas.gastos import GastoCriacao, GastoResposta, TextoGasto
from app.services.analise import analisar_gastos


router = APIRouter(
    prefix="/gastos",
    tags=["Gastos"]
)


@router.post(
    "/",
    response_model=GastoResposta,
    status_code=status.HTTP_201_CREATED,
)
def criar_gasto(gasto: GastoCriacao):
    dados = {
        "descricao": gasto.descricao,
        "valor": gasto.valor,
        "categoria": gasto.categoria
    }

    resultado = supabase.table("gastos").insert(dados).execute()

    return resultado.data[0]


@router.post("/inteligente", response_model=list[GastoCriacao])
def analisar_gasto_inteligente(entrada: TextoGasto):
    try:
        return analisar_gastos(entrada.texto)
    except ValueError as erro:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail=str(erro),
        ) from erro


@router.post(
    "/lote",
    response_model=list[GastoResposta],
    status_code=status.HTTP_201_CREATED,
)
def criar_gastos(gastos: list[GastoCriacao]):
    if not gastos:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Informe ao menos um gasto",
        )

    dados = [gasto.model_dump() for gasto in gastos]
    resultado = supabase.table("gastos").insert(dados).execute()

    return resultado.data


@router.get("/categorias", response_model=list[str])
def listar_categorias():
    return classificador.listar_categorias()


@router.put("/{gasto_id}", response_model=GastoResposta)
def atualizar_gasto(gasto_id: int, gasto: GastoCriacao):
    dados = {
        "descricao": gasto.descricao,
        "valor": gasto.valor,
        "categoria": gasto.categoria,
    }

    resultado = (
        supabase.table("gastos")
        .update(dados)
        .eq("id", gasto_id)
        .execute()
    )

    if not resultado.data:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Gasto não encontrado",
        )

    return resultado.data[0]


@router.delete("/{gasto_id}", status_code=status.HTTP_204_NO_CONTENT)
def excluir_gasto(gasto_id: int):
    resultado = (
        supabase.table("gastos")
        .delete()
        .eq("id", gasto_id)
        .execute()
    )

    if not resultado.data:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Gasto não encontrado",
        )


@router.get("/", response_model=list[GastoResposta])
def listar_gastos():
    resultado = (
        supabase.table("gastos")
        .select("*")
        .order("created_at", desc=True)
        .execute()
    )

    return resultado.data
