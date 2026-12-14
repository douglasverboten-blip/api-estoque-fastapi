# Mini projeto FastAPI — API de Estoque

Projeto de estudo do Douglas: uma API REST de estoque, no espírito dos
sistemas internos de vendas/estoque que a Cigame usa.

## Como rodar

```bash
pip install "fastapi[standard]"
fastapi dev main.py
```

Depois abra http://127.0.0.1:8000/docs para testar no navegador.

## Rotas

| Método | Rota | O que faz |
| --- | --- | --- |
| GET | `/` | Mensagem inicial |
| GET | `/produtos` | Lista os produtos |
| GET | `/produtos?estoque_baixo=true` | Só produtos com quantidade < 5 |
| GET | `/produtos/{id}` | Busca um produto (404 se não existir) |
| POST | `/produtos` | Cria um produto (JSON validado pelo Pydantic) |

Exemplo de POST:

```json
{"nome": "Alicate de crimpar", "preco": 59.90, "quantidade": 10}
```

## Conceitos aprendidos

- **Rota**: `@app.get("/produtos")` liga um endereço a uma função Python.
- **Parâmetro de caminho**: `{produto_id}` vem na URL; o tipo `int` valida sozinho.
- **Parâmetro de consulta**: `?estoque_baixo=true` vira argumento da função.
- **Pydantic**: a classe `Produto` valida o JSON recebido (preço > 0 etc.).
  Se vier errado, o FastAPI responde 422 automaticamente.
- **HTTPException**: devolve erro com código e mensagem (ex.: 404).
- **/docs**: documentação interativa gerada automaticamente (Swagger).

## Próximos passos

1. Adicionar `PUT /produtos/{id}` para atualizar e `DELETE` para remover.
2. Trocar a lista em memória por SQLite.
3. Publicar no GitHub com este README.
