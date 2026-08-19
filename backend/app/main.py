from fastapi import FastAPI
from app.routes import gastos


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