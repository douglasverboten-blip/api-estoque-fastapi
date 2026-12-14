"""Mini API de estoque com FastAPI.

Conceitos praticados:
- rota GET (listar e buscar)
- rota POST (criar)
- parâmetro de caminho (/produtos/{id})
- parâmetro de consulta (?estoque_baixo=true)
- modelo Pydantic com validação
- erro 404 com HTTPException
- documentação automática em /docs
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="API de Estoque", version="1.0.0")


class Produto(BaseModel):
    nome: str = Field(min_length=2)
    preco: float = Field(gt=0)
    quantidade: int = Field(ge=0)


# Banco de dados fake: uma lista em memória.
produtos: list[dict] = [
    {"id": 1, "nome": "Roteador Wi-Fi 6", "preco": 349.90, "quantidade": 8},
    {"id": 2, "nome": "Switch Gigabit 8 portas", "preco": 129.90, "quantidade": 3},
    {"id": 3, "nome": "Cabo Cat6 100m", "preco": 219.90, "quantidade": 1},
]


@app.get("/")
def inicio():
    return {"mensagem": "API de estoque no ar! Veja /docs"}


@app.get("/produtos")
def listar_produtos(estoque_baixo: bool = False):
    if estoque_baixo:
        return [p for p in produtos if p["quantidade"] < 5]
    return produtos


@app.get("/produtos/{produto_id}")
def buscar_produto(produto_id: int):
    for produto in produtos:
        if produto["id"] == produto_id:
            return produto
    raise HTTPException(status_code=404, detail="Produto não encontrado")


@app.post("/produtos", status_code=201)
def criar_produto(produto: Produto):
    novo = {"id": len(produtos) + 1, **produto.model_dump()}
    produtos.append(novo)
    return novo
