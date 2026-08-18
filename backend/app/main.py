from fastapi import FastAPI
from app.routes import gastos
from app.database import supabase



app = FastAPI(
    title="Finanças Inteligentes API",
    description="API do sistema de gestão financeira",
    version="1.0.0"
)

app.include_router(gastos.router)


@app.get("/")
def inicio():
    return {
        "mensagem": "API do Finanças Inteligentes funcionando!"
    }


@app.post("/gastos/")
def criar_gasto(gasto: GastoCriacao):
    dados = {
        "descricao": gasto.descricao,
        "valor": gasto.valor,
        "categoria": gasto.categoria
    }

    resultado = supabase.table("gastos").insert(dados).execute()

    return resultado.data[0]

@app.get("/gastos/")
def listar_gastos():
    resultado = supabase.table("gastos").select("*").execute()

    return resultado.data