# RAG API — Qdrant + OpenAI

API REST construída com **FastAPI** para Retrieval-Augmented Generation (RAG), utilizando **Qdrant** como banco vetorial e **OpenAI** para embeddings e assistente de perguntas.

---

## Arquitetura

```
main.py                  → Entrypoint FastAPI
api/                     → Routers (endpoints)
services/                → Lógica de negócio
  autenticationService.py → Clientes Qdrant e OpenAI
```

---

## Autenticação (`services/autenticationService.py`)

Para evitar repetição de código e centralizar a lógica de conexão, criei funções dedicadas para realizar a autenticação com o Qdrant e a OpenAI. Dessa forma, qualquer serviço que precise de um cliente autenticado simplesmente chama a função correspondente, mantendo o código organizado e fácil de manter.

### O que são funções em Python?

Funções são blocos de código reutilizáveis definidos com a palavra-chave `def`. Elas recebem parâmetros (opcionais), executam uma lógica e podem retornar um valor com `return`. O principal benefício é evitar duplicação — você escreve a lógica uma vez e chama quantas vezes precisar.

```python
def minha_funcao(parametro):
    resultado = parametro * 2
    return resultado
```

Neste projeto, as funções `autentication_qdrant()` e `autentication_openai()` seguem exatamente esse princípio: encapsulam a criação dos clientes autenticados para que os demais serviços apenas chamem a função sem se preocupar com detalhes de conexão.

### `autentication_qdrant()`

Cria e retorna uma instância de `QdrantClient` autenticada usando as variáveis de ambiente:

| Variável | Descrição |
|---|---|
| `QDRANT_URL` | URL do servidor Qdrant (ex: `http://0.0.0.0:6333`) |
| `QDRANT_API_KEY` | Chave de API do Qdrant |

```python
from qdrant_client import QdrantClient
client = QdrantClient(url=os.getenv("QDRANT_URL"), api_key=os.getenv("QDRANT_API_KEY"))
```

### `autentication_openai()`

Cria e retorna uma instância do cliente `OpenAI` autenticada:

| Variável | Descrição |
|---|---|
| `OPENAI_API_KEY` | Chave de API da OpenAI |

```python
from openai import OpenAI
cliente_openai = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
```

### Quem consome

| Serviço | Usa |
|---|---|
| `collectionService` | `autentication_qdrant()` — criar, listar e detalhar coleções |
| `embeddingsService` | `autentication_openai()` — gerar embeddings com `text-embedding-3-small` |
| `upsertService` | `autentication_qdrant()` — inserir pontos (dense + sparse) |
| `queryService` | `autentication_qdrant()` + embeddings — busca simples e híbrida (RRF) |
| `assistentService` | `autentication_openai()` — responder perguntas via `gpt-4o-mini` |

---

## Referências

- [Qdrant API — Create Collection](https://api.qdrant.tech/api-reference/collections/create-collection)

---

## Funcionalidades

- **Collections** — criar, listar e detalhar coleções no Qdrant
- **Embeddings** — gerar vetores com `text-embedding-3-small`
- **Upsert** — indexar documentos com vetores densos e esparsos
- **Query** — busca semântica simples e busca híbrida (dense + sparse com RRF)
- **Assistente** — perguntas e respostas baseadas em trechos recuperados (RAG)
- **Miscellaneous** — extração de texto de PDF e chunking com overlap

---

## Setup

1. Clone o repositório e crie o ambiente virtual:

```bash
python -m venv venv
source venv/bin/activate
```

2. Instale as dependências:

```bash
pip install -r requirements.txt
```

3. Configure as variáveis de ambiente copiando o exemplo:

```bash
cp .env_exemplo .env
```

Preencha `.env` com suas chaves reais.

4. Rode a API:

```bash
uvicorn main:app --reload
```

A API estará disponível em `http://localhost:8000`. Documentação interativa em `http://localhost:8000/docs`.
