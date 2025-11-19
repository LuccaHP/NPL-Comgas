<Table>
  <tr>
    <td><a href= "https://www.comgas.com.br/"><img src="img/section1/logo-comgas.png" alt="Comgás" border="0"></td>
    <td>
      <a href= "https://www.inteli.edu.br/"><img src="img/section1/logo-Inteli.png" alt="Inteli - Instituto de Tecnologia e Liderança" border="0"></a>
    </td>
  </tr>
</table>

# Nome do Projeto: S.O. System

## Nome do Grupo: S.O. (Só Ouvindo)
## Integrantes:

- <a href="https://www.linkedin.com/in/arthur-bretas/">Arthur Bretas Oliveira</a>
- <a href="https://www.linkedin.com/in/joao-guilherme-salomao/">João Guilherme Salomão</a>
- <a href="https://www.linkedin.com/in/lucca-henrique-pereira/">Lucca Henrique Pereira</a>
- <a href="https://www.linkedin.com/in/marlos-do-carmo-guedes-366987250/">Marlos Guedes</a>
- <a href="https://www.linkedin.com/in/nicolasramons/">Nicolas Ramon</a>
- <a href="https://www.linkedin.com/in/rafael-furtado-victor-dos-santos/">Rafael Furtado</a>
- <a href="https://www.linkedin.com/in/thiagovolcati/">Thiago Volcati</a>


# Manual de Instalação — S.O. System

> Este guia descreve como preparar o ambiente, configurar variáveis e executar o sistema completo (Frontend + Backends) usando Docker Compose. Também traz verificação e solução de problemas.

## Sumário

- [1. Visão geral](#1-visão-geral)
- [2. Pré-requisitos](#2-pré-requisitos)
- [3. Instalação com Docker](#3-instalação-com-docker)
  - [Clonar o repositório](#clonar-o-repositório)
  - [Estrutura relevante](#estrutura-relevante)
  - [Variáveis de ambiente](#variáveis-de-ambiente)
  - [Executar com Docker Compose](#executar-com-docker-compose)
  - [Verificação rápida](#verificação-rápida)
- [4. Execução local (sem Docker)](#4-execução-local-sem-docker-—-opcional)
- [5. Dicas e solução de problemas (Troubleshooting)](#5-dicas-e-solução-de-problemas-troubleshooting)
- [6. Referências](#6-referências)


## 1. Visão geral

O S.O. System é composto por:
- Backend NLP (`nlp_service`, FastAPI) em `src/backend/nlp_service` — processamento/QA de chamadas e endpoints RAG.
- Backend LLM (`llm_service`, FastAPI) em `src/backend/llm_service` — chat/relatórios e integração com RAG.
- Frontend (`Next.js/TypeScript`) em `src/frontend` — interface web.
- Orquestração via `src/docker-compose.yml`.

---

## 2. Pré-requisitos

- Git instalado: `https://git-scm.com/downloads`
- Docker Desktop (com WSL2 no Windows): `https://www.docker.com/products/docker-desktop/`
- Recomendado: CPU 4+ núcleos, 8 GB RAM livres, 6 GB de disco.
- Opcional (execução sem Docker):
  - Node.js 18+ e npm para o frontend
  - Python 3.11+ para os serviços FastAPI

---

## 3. Instalação com Docker

### Clonar o repositório

```bash
git clone https://github.com/Inteli-College/2025-2A-T13-ES07-G04
cd 2025-2A-T13-ES07-G04
```

---

### Estrutura relevante

```
src/
  backend/
    nlp_service/        # FastAPI NLP + QA + RAG endpoints
    llm_service/        # FastAPI LLM + Chat + PDFs
  frontend/             # Next.js UI
  docker-compose.yml    # Orquestração dos 3 serviços
```

---

### Variáveis de ambiente

Crie arquivos `.env` para cada backend conforme abaixo.

1) `src/backend/nlp_service/.env`
```env
# Logging e desempenho
LOG_LEVEL=INFO
QA_MAX_WORKERS=8
PYTHONUNBUFFERED=1

# Banco (opcional; se usar RAG/DB real)
# Exemplo (Postgres):
# DATABASE_URL=postgresql+psycopg2://user:password@host:5432/database
```

2) `src/backend/llm_service/.env`
```env
# Chave da OpenAI (opcional; sem ela o serviço usa fallback local)
OPENAI_API_KEY=coloque_sua_chave_aqui
OPENAI_MODEL=gpt-4o-mini

# URL interna para o NLP Service (compose já resolve nlp_service)
NLP_SERVICE_URL=http://nlp_service:8000
```

Observações:
- Se não definir `OPENAI_API_KEY`, o `llm_service` funciona com respostas fallback (sem chamada externa).
- O `NLP_SERVICE_URL` default já é `http://nlp_service:8000`; mantenha para uso via Docker Compose.
- O Frontend recebe URLs via compose e não requer `.env` próprio para rodar em Docker.

---

### Executar com Docker Compose

1) Entre na pasta `src`:
```bash
cd src
```

2) Suba os serviços em segundo plano:
```bash
docker compose up -d --build
```

O compose cria e inicia:
- `nlp_service` em `http://localhost:8000`
- `llm_service` em `http://localhost:8100`
- `frontend` em `http://localhost:3000`

3) Logs (opcional):
```bash
docker compose logs -f nlp_service
# ou
docker compose logs -f llm_service
# ou
docker compose logs -f frontend_service
```

4) Parar os serviços:
```bash
docker compose down
```

---

### Verificação rápida

- Backend NLP: `http://localhost:8000/health` deve retornar `{ "status": "ok" }`.
- Backend LLM: `http://localhost:8100/health` deve retornar `{ "status": "ok" }`.
- Frontend: acesse `http://localhost:3000` no navegador.

Se o Frontend estiver no ar, a aplicação exibirá a interface do chatbot e dashboard.

---

## 4. Execução local (sem Docker) — opcional

Frontend:
```bash
cd src/frontend
npm install
npm run dev
# Acesse http://localhost:3000
```

NLP Service (FastAPI):
```bash
cd src/backend/nlp_service
python -m venv .venv && source .venv/bin/activate  # (no Windows use .venv\Scripts\Activate)
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

LLM Service (FastAPI):
```bash
cd src/backend/llm_service
python -m venv .venv && source .venv/bin/activate  # (no Windows use .venv\Scripts\Activate)
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8100 --reload
```

Ajuste as variáveis para apontar `NEXT_PUBLIC_API_URL=http://localhost:8000` e `LLM_BASE_URL=http://localhost:8100` caso rode o frontend fora do Docker.

---

## 5. Dicas e solução de problemas (Troubleshooting)

- Portas em uso (EADDRINUSE):
  - Verifique se `3000`, `8000` e `8100` estão livres. Pare serviços que conflitam ou edite as portas no `docker-compose.yml`.
- Windows + WSL2:
  - Habilite WSL2 e use Docker Desktop com back-end WSL2.
  - Em antivírus/firewall corporativo, permita Docker Desktop e tráfego local.
- Healthcheck falhando:
  - Veja logs: `docker compose logs -f nlp_service` e `llm_service`.
  - Espere ~40s: há `start_period` nos healthchecks do compose.
- OPENAI_API_KEY ausente:
  - O `llm_service` responde com fallback. Para usar modelos OpenAI, defina `OPENAI_API_KEY` no `.env` do `llm_service` e reinicie os containers.
- Atualizar dependências do Frontend:
  - Dentro do container ou localmente: `npm install` e `npm run build` se necessário. Em dev, o compose usa `npm run dev`.
- Hot reload no Windows:
  - Já habilitado via `CHOKIDAR_USEPOLLING` e `WATCHPACK_POLLING` no compose. Se estiver lento, aumente recursos do Docker Desktop.
- Desempenho QA:
  - Ajuste `QA_MAX_WORKERS` no `.env` do `nlp_service` conforme sua CPU.

---

## 6. Referências

- Documentação principal: consulte `documentos/Projeto.md` e `README.md` na raiz do repositório.
- Compose e serviços: `src/docker-compose.yml`.
- Código dos serviços: `src/backend/nlp_service` e `src/backend/llm_service`.
- Frontend: `src/frontend`.