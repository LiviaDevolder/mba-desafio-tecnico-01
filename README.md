# Desafio 1 - MBA Engenharia de Software com IA - Full Cycle

Sistema RAG (Retrieval-Augmented Generation) que ingere um documento PDF e responde perguntas via CLI com base exclusivamente no conteudo do documento, usando LangChain, PostgreSQL com pgVector e Google Gemini.

## Tecnologias

- Python 3.10+
- LangChain
- PostgreSQL + pgVector
- Google Gemini (embeddings + LLM)
- Docker & Docker Compose

## Pre-requisitos

- Python 3.10 ou superior
- Docker e Docker Compose
- Chave de API do Google (Google AI Studio)

## Configuracao

1. Clone o repositorio:

```bash
git clone <url-do-repositorio>
cd mba-desafio-tecnico-01
```

2. Crie e ative o ambiente virtual:

```bash
python3 -m venv venv
source venv/bin/activate
```

3. Instale as dependencias:

```bash
pip install -r requirements.txt
```

4. Configure as variaveis de ambiente:

```bash
cp .env.example .env
```

Edite o arquivo `.env` e insira sua `GOOGLE_API_KEY`.

## Execucao

1. Suba o banco de dados:

```bash
docker compose up -d
```

2. Execute a ingestao do PDF:

```bash
python src/ingest.py
```

3. Inicie o chat:

```bash
python src/chat.py
```

## Uso

Apos iniciar o chat, faca perguntas sobre o conteudo do PDF:

```
Chat iniciado! Digite 'sair' para encerrar.

Faca sua pergunta: Qual o faturamento da empresa?

PERGUNTA: Qual o faturamento da empresa?
RESPOSTA: O faturamento foi de ...

Faca sua pergunta: sair
Encerrando chat. Ate logo!
```

Perguntas fora do contexto do PDF receberao a resposta:
"Nao tenho informacoes necessarias para responder sua pergunta."

## Estrutura do Projeto

```
├── docker-compose.yml          # PostgreSQL + pgVector
├── requirements.txt            # Dependencias Python
├── .env.example                # Template de variaveis de ambiente
├── src/
│   ├── ingest.py               # Ingestao do PDF no banco vetorial
│   ├── search.py               # Busca semantica + LLM
│   └── chat.py                 # Interface CLI
├── document.pdf                # Documento para ingestao
└── README.md                   # Este arquivo
```
