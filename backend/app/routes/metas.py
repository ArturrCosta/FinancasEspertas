from fastapi import APIRouter, HTTPException, status

from app.database import supabase
from app.schemas.metas import MetaCriacao, MetaResposta, ValorMetaAdicao


router = APIRouter(
    prefix="/metas",
    tags=["Metas"],
)


@router.post(
    "/",
    response_model=MetaResposta,
    status_code=status.HTTP_201_CREATED,
)
def criar_meta(meta: MetaCriacao):
    dados = {
        "nome": meta.nome,
        "valor_objetivo": meta.valor_objetivo,
        "valor_atual": 0,
    }

    resultado = supabase.table("metas").insert(dados).execute()

    return resultado.data[0]


@router.put("/{meta_id}", response_model=MetaResposta)
def atualizar_meta(meta_id: int, meta: MetaCriacao):
    dados = {
        "nome": meta.nome,
        "valor_objetivo": meta.valor_objetivo,
    }

    resultado = (
        supabase.table("metas")
        .update(dados)
        .eq("id", meta_id)
        .execute()
    )

    if not resultado.data:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Meta não encontrada",
        )

    return resultado.data[0]


@router.patch("/{meta_id}/valor", response_model=MetaResposta)
def adicionar_valor_meta(meta_id: int, adicao: ValorMetaAdicao):
    consulta = (
        supabase.table("metas")
        .select("valor_atual")
        .eq("id", meta_id)
        .execute()
    )

    if not consulta.data:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Meta não encontrada",
        )

    valor_atual = float(consulta.data[0].get("valor_atual") or 0)
    novo_valor = round(valor_atual + adicao.valor, 2)

    resultado = (
        supabase.table("metas")
        .update({"valor_atual": novo_valor})
        .eq("id", meta_id)
        .execute()
    )

    if not resultado.data:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Meta não encontrada",
        )

    return resultado.data[0]


@router.delete("/{meta_id}", status_code=status.HTTP_204_NO_CONTENT)
def excluir_meta(meta_id: int):
    resultado = (
        supabase.table("metas")
        .delete()
        .eq("id", meta_id)
        .execute()
    )

    if not resultado.data:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Meta não encontrada",
        )


@router.get("/", response_model=list[MetaResposta])
def listar_metas():
    resultado = (
        supabase.table("metas")
        .select("*")
        .order("created_at", desc=True)
        .execute()
    )

    return resultado.data
