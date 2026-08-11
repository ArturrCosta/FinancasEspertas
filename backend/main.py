from fastapi import FastAPI

app = FastAPI(
    title="Finanças Inteligentes API",
    description="API do sistema de gestão financeira",
    version="1.0.0"
)


@app.get("/")
def inicio():
    return {
        "mensagem": "API do Finanças Inteligentes funcionando!"
    }