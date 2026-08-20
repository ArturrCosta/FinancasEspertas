from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import gastos, metas


app = FastAPI(
    title="Finanças Inteligentes API",
    description="API do sistema de gestão financeira",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],  # Permite todos os métodos (GET, POST, PUT, DELETE, etc.)
    allow_headers=["*"],  # Permite todos os cabeçalhos (Headers)
)

app.include_router(gastos.router)
app.include_router(metas.router)


@app.get("/")
def inicio():
    return {
        "mensagem": "API do Finanças Inteligentes funcionando!"
    }
