# 🧪 Testes do NLP Service

Esta pasta contém testes unitários e de integração para validar as funcionalidades do NLP Service.

## 📁 Estrutura de Testes

```
tests/
├── __init__.py                     # Configuração base dos testes
├── conftest.py                     # Fixtures globais e configurações pytest
├── pytest.ini                     # Configuração do pytest
├── fixtures/
│   └── test_data.py               # Dados de teste e fixtures compartilhadas
├── unit/                          # Testes unitários (rápidos, isolados)
│   ├── test_call_repository.py    # Testes do repository PostgreSQL
│   ├── test_call_analysis_model.py # Testes do modelo ORM
│   └── test_call_analysis_controller.py # Testes dos endpoints RAG
└── integration/                   # Testes de integração (lentos, end-to-end)
    └── test_nlp_service_integration.py # Testes de fluxos completos
```

## 🚀 Como Executar os Testes

### Pré-requisitos

1. **Instalar dependências de teste:**
```bash
pip install pytest pytest-asyncio pytest-mock httpx
```

2. **Configurar ambiente de teste** (opcional):
```bash
export DATABASE_URL="postgresql://test:test@localhost:5432/test_nlp"
export OPENAI_API_KEY="test_key"
export WATSON_API_KEY="test_key"
```

### Comandos de Execução

#### 📋 Executar todos os testes
```bash
pytest
```

#### ⚡ Executar apenas testes unitários (rápidos)
```bash
pytest -m unit
```

#### 🔗 Executar testes de integração
```bash
pytest -m integration --integration
```

#### 🗄️ Executar testes que requerem banco
```bash
pytest -m database --database
```

#### 🎯 Executar testes específicos
```bash
# Testes do repository
pytest tests/unit/test_call_repository.py

# Testes do modelo
pytest tests/unit/test_call_analysis_model.py

# Testes dos endpoints
pytest tests/unit/test_call_analysis_controller.py

# Teste específico
pytest tests/unit/test_call_repository.py::TestCallRepository::test_save_call_analysis_success
```

#### 📊 Executar com cobertura
```bash
pip install pytest-cov
pytest --cov=api --cov-report=html
```

#### 🐛 Executar em modo verbose para debug
```bash
pytest -v -s
```

## 🏷️ Markers de Teste

Os testes são organizados com markers para execução seletiva:

- **`unit`**: Testes unitários rápidos e isolados
- **`integration`**: Testes de integração que podem ser lentos
- **`database`**: Testes que requerem conexão com banco de dados
- **`nlp`**: Testes específicos de funcionalidades NLP
- **`api`**: Testes de endpoints da API
- **`performance`**: Testes de performance (desabilitados por padrão)
- **`realistic`**: Testes com dados realistas (requerem setup especial)

## 📋 Cobertura de Testes

### ✅ Testes Implementados

#### **CallRepository** (`test_call_repository.py`)
- ✅ Salvamento de análises (sucesso/falha)
- ✅ Busca por ID (encontrada/não encontrada)
- ✅ Busca textual full-text (com/sem resultados)
- ✅ Cálculo de estatísticas (com dados/banco vazio/erro)
- ✅ Tratamento de erros do banco de dados

#### **CallAnalysis Model** (`test_call_analysis_model.py`)
- ✅ Criação a partir de dados de análise
- ✅ Dados mínimos vs completos
- ✅ Geração de conteúdo pesquisável
- ✅ Serialização para dict
- ✅ Manipulação de campos JSON e arrays
- ✅ Casos extremos e validação

#### **CallAnalysisController** (`test_call_analysis_controller.py`)
- ✅ Endpoint de busca textual (`/search`)
- ✅ Endpoint de estatísticas (`/stats`)
- ✅ Endpoint de busca por ID (`/{id}`)
- ✅ Endpoint de listagem paginada (`/`)
- ✅ Endpoint de health check (`/health/rag`)
- ✅ Validação de parâmetros e tratamento de erros
- ✅ Paginação e casos extremos

### 🚧 Testes de Integração (Planejados)

#### **Pipeline Completo**
- 🔄 Processamento end-to-end de áudio
- 🔄 Integração Watson STT + OpenAI + PostgreSQL
- 🔄 Fluxo completo via API

#### **Performance**
- 🔄 Processamento de arquivos grandes
- 🔄 Múltiplos uploads simultâneos
- 🔄 Performance de queries com volume

#### **Cenários Realistas**  
- 🔄 Chamadas reais de call center
- 🔄 Múltiplos idiomas e sotaques
- 🔄 Validação de precisão dos critérios QA

## 🔧 Configuração de Ambiente de Teste

### Banco de Dados de Teste
Para testes que requerem banco real, configure:

```bash
# Docker com PostgreSQL para testes
docker run --name test-postgres \
  -e POSTGRES_DB=test_nlp \
  -e POSTGRES_USER=test \
  -e POSTGRES_PASSWORD=test \
  -p 5433:5432 \
  -d postgres:13

# Variável de ambiente
export DATABASE_URL="postgresql://test:test@localhost:5433/test_nlp"
```

### Arquivos de Teste
Para testes realistas, adicione arquivos em `tests/fixtures/`:
- `sample_audio.wav` - Áudio curto para testes
- `large_audio.wav` - Áudio longo para testes de performance
- `noisy_audio.wav` - Áudio com ruído para testes de robustez

## 📈 Exemplos de Uso

### Teste Unitário Básico
```python
@pytest.mark.unit
def test_repository_save_success(repository, sample_call_id, sample_metadata):
    # Arrange
    mock_analysis = Mock()
    
    # Act  
    result = await repository.save_call_analysis(call_id, metadata)
    
    # Assert
    assert result["status"] == "success"
```

### Teste de API
```python
@pytest.mark.api
def test_search_endpoint(client):
    # Act
    response = client.get("/v1/calls/search?query=cliente&limit=5")
    
    # Assert
    assert response.status_code == 200
    assert "results" in response.json()
```

### Teste de Integração
```python
@pytest.mark.integration
@pytest.mark.asyncio  
async def test_complete_pipeline():
    # Act
    result = await service.process_audio_file(audio_content, filename)
    
    # Assert
    assert result.analysis_score > 0
```

## 🛠️ Comandos Úteis

```bash
# Executar apenas testes que falharam na última execução
pytest --lf

# Executar com paralelização (se instalado pytest-xdist)
pytest -n auto

# Parar no primeiro erro
pytest -x

# Mostrar testes mais lentos
pytest --durations=10

# Executar com profiling
pytest --profile

# Gerar relatório JUnit para CI/CD
pytest --junitxml=report.xml
```

## 🔍 Debug de Testes

Para debugar testes que estão falhando:

1. **Usar print statements:**
```python
def test_something():
    result = function_under_test()
    print(f"Result: {result}")  # Usar pytest -s para ver prints
    assert result == expected
```

2. **Usar pytest-pdb:**
```bash
pip install pytest-pdb
pytest --pdb  # Para no primeiro erro
pytest --pdb-trace  # Para em cada teste
```

3. **Logs detalhados:**
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## 📊 Métricas de Qualidade

Execute regularmente para manter qualidade:

```bash
# Cobertura de código
pytest --cov=api --cov-report=term-missing

# Análise estática com flake8
pip install flake8
flake8 api/ tests/

# Type checking com mypy
pip install mypy
mypy api/
```

---

## 🎯 Próximos Passos

1. **Implementar testes de integração reais** com banco de teste
2. **Adicionar testes de performance** com métricas
3. **Criar testes de carga** para validar escalabilidade  
4. **Implementar testes de segurança** para endpoints
5. **Adicionar testes de compatibilidade** entre versões

**Os testes estão prontos para garantir a qualidade e confiabilidade do NLP Service! 🚀**