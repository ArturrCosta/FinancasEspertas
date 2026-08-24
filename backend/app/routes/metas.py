from fastapi import APIRouter, HTTPException, status
from postgrest.exceptions import APIError

from app.database import supabase
from app.schemas.metas import (
    CarteiraResposta,
    CompraMetaResposta,
    MetaCriacao,
    MetaResposta,
    MovimentacaoCriacao,
    MovimentacaoResposta,
)


router = APIRouter(prefix="/metas", tags=["Metas"])


def traduzir_erro_banco(erro: APIError) -> HTTPException:
    mensagem = str(erro)

    if "Saldo insuficiente" in mensagem or "Meta já concluída" in mensagem:
        return HTTPException(status_code=status.HTTP_409_CONFLICT, detail=mensagem)
    if "Meta não encontrada" in mensagem:
        return HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=mensagem)

    return HTTPException(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        detail="Não foi possível concluir a operação",
    )


def obter_carteira() -> CarteiraResposta:
    carteira = (
        supabase.table("carteira_metas")
        .select("saldo")
        .eq("id", 1)
        .single()
        .execute()
    )
    concluidas = (
        supabase.table("metas")
        .select("id")
        .eq("status", "concluida")
        .execute()
    )

    return CarteiraResposta(
        saldo=carteira.data["saldo"],
        metas_concluidas=len(concluidas.data),
    )


@router.get("/carteira", response_model=CarteiraResposta)
def consultar_carteira():
    return obter_carteira()


@router.post("/carteira/depositos", response_model=CarteiraResposta)
def depositar_na_carteira(movimentacao: MovimentacaoCriacao):
    try:
        supabase.rpc(
            "movimentar_carteira_metas",
            {"p_tipo": "deposito", "p_valor": str(movimentacao.valor)},
        ).execute()
    except APIError as erro:
        raise traduzir_erro_banco(erro) from erro

    return obter_carteira()


@router.post("/carteira/retiradas", response_model=CarteiraResposta)
def retirar_da_carteira(movimentacao: MovimentacaoCriacao):
    try:
        supabase.rpc(
            "movimentar_carteira_metas",
            {"p_tipo": "retirada", "p_valor": str(movimentacao.valor)},
        ).execute()
    except APIError as erro:
        raise traduzir_erro_banco(erro) from erro

    return obter_carteira()


@router.get(
    "/carteira/movimentacoes",
    response_model=list[MovimentacaoResposta],
)
def listar_movimentacoes():
    resultado = (
        supabase.table("movimentacoes_metas")
        .select("*")
        .order("created_at", desc=True)
        .execute()
    )
    return resultado.data


@router.post("/{meta_id}/comprar", response_model=CompraMetaResposta)
def comprar_meta(meta_id: int):
    try:
        resultado = supabase.rpc("comprar_meta", {"p_meta_id": meta_id}).execute()
    except APIError as erro:
        raise traduzir_erro_banco(erro) from erro

    return resultado.data


@router.post("/", response_model=MetaResposta, status_code=status.HTTP_201_CREATED)
def criar_meta(meta: MetaCriacao):
    resultado = (
        supabase.table("metas")
        .insert(
            {
                "nome": meta.nome,
                "valor_objetivo": str(meta.valor_objetivo),
                "valor_atual": 0,
                "status": "ativa",
            }
        )
        .execute()
    )
    return resultado.data[0]


@router.put("/{meta_id}", response_model=MetaResposta)
def atualizar_meta(meta_id: int, meta: MetaCriacao):
    resultado = (
        supabase.table("metas")
        .update({"nome": meta.nome, "valor_objetivo": str(meta.valor_objetivo)})
        .eq("id", meta_id)
        .eq("status", "ativa")
        .execute()
    )

    if not resultado.data:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Meta ativa não encontrada",
        )
    return resultado.data[0]


@router.delete("/{meta_id}", status_code=status.HTTP_204_NO_CONTENT)
def excluir_meta(meta_id: int):
    resultado = (
        supabase.table("metas")
        .delete()
        .eq("id", meta_id)
        .eq("status", "ativa")
        .execute()
    )

    if not resultado.data:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Meta ativa não encontrada",
        )


@router.get("/", response_model=list[MetaResposta])
def listar_metas():
    resultado = (
        supabase.table("metas")
        .select("id,nome,valor_objetivo,status,concluida_em,created_at")
        .order("created_at", desc=True)
        .execute()
    )
    return resultado.data
