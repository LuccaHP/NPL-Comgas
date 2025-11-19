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

# Sumário


- [1. Introdução](#1-introdução)
  - [1.1 Objetivo do Documento](#11-objetivo-do-documento)
- [2. Padrões de Codificação](#2-padrões-de-codificação)
  - [2.1 Naming Conventions](#21-naming-conventions)
  - [2.2 Formatação de Código](#22-formatação-de-código)
  - [2.3 Comentários e Documentação](#23-comentários-e-documentação)
- [3. Padrões de Projeto](#3-padrões-de-projeto)
  - [3.1 Design Patterns](#31-design-patterns)
  - [3.2 Arquitetura de Software](#32-arquitetura-de-software)
- [4. Práticas de Desenvolvimento](#4-práticas-de-desenvolvimento)
  - [4.1 Testes Automatizados](#41-testes-automatizados)
  - [4.2 Controle de Qualidade](#42-controle-de-qualidade)
- [5. Ferramentas e Tecnologias](#5-ferramentas-e-tecnologias)
  - [5.1 Ferramentas de Desenvolvimento](#51-ferramentas-de-desenvolvimento)
  - [5.2 Tecnologias e Frameworks](#52-tecnologias-e-frameworks)
  - [5.3 Bibliotecas Específicas de PLN](#53-bibliotecas-específicas-de-pln)

# 1. Introdução


## 1.1 Objetivo do Documento

Este documento estabelece padrões de codificação e práticas de desenvolvimento para garantir a qualidade e a consistência do código no projeto de análise de dados com Processamento de Linguagem Natural (PLN).

A adoção destes padrões serve para facilitar a manutenção, melhorar a legibilidade do código, promover a colaboração entre membros da equipe e garantir a qualidade das análises de PLN realizadas.

# 2. Padrões de Codificação

## 2.1 Naming Conventions

- Variáveis e Funções: Utilize snake_case
  - Exemplos:
    - ```python
      user_name = "John"
      def calculate_total():
          pass
      ```

- Classes: Utilize PascalCase
  - Exemplos:
    - ```python
      class UserProfile:
          pass
      class TextProcessor:
          pass
      ```

- Constantes: Utilize UPPER_CASE com underscores
  - Exemplo:
    - ```python
      MAX_USERS = 100
      DEFAULT_MODEL_PATH = "models/bert-base"
      ```

- Módulos e Pacotes: Utilize snake_case para arquivos e diretórios
  - Exemplos:
    - `text_processor.py`
    - `data_preprocessing/`

## 2.2 Formatação de Código

- Indentação: Utilize 4 espaços para indentação (não use tabs).
- Linhas: Mantenha o comprimento das linhas em até 88 caracteres (padrão Black).
- Imports: Organize imports em grupos separados por linha em branco:
  - Imports da biblioteca padrão Python
  - Imports de bibliotecas de terceiros
  - Imports locais da aplicação

- Exemplo:
  ```python
  import os
  import sys
  
  import pandas as pd
  import numpy as np
  import streamlit as st
  
  from text_processor import TextProcessor
  from models.sentiment_analyzer import SentimentAnalyzer
  ```

## 2.3 Comentários e Documentação

- Comentários de Linha: Use para explicar lógica complexa.
  - Exemplo: `# Calcula o total com desconto`

- Docstrings: Use docstrings para documentar funções, classes e módulos seguindo o padrão Google ou NumPy.
  - Exemplo Google Style:
    ```python
    def calculate_total(price: float, quantity: int) -> float:
        """Calcula o total de um pedido.
        
        Args:
            price: Preço do item.
            quantity: Quantidade do item.
            
        Returns:
            Total calculado.
        """
        return price * quantity
    ```

- Documentação da API Streamlit
  - Documente todas as funções Streamlit com docstrings explicando parâmetros e retornos.
  - Utilize comentários para explicar a lógica de negócio complexa.

# 3. Padrões de Projeto

## 3.1 Design Patterns

- **Factory Pattern**: Para criação de diferentes tipos de modelos de PLN.
- **Strategy Pattern**: Para diferentes algoritmos de pré-processamento de texto.
- **Observer Pattern**: Para monitoramento de métricas de performance dos modelos.

## 3.2 Arquitetura de Software

- Utilize a Arquitetura de Três Camadas:
  - **Camada de Apresentação**: Streamlit para interface do usuário
  - **Camada de Negócios**: Serviços Python para lógica de PLN e análise
  - **Camada de Dados**: Pandas, NumPy e bibliotecas específicas de PLN para manipulação de dados

- Estrutura de Diretórios Recomendada:
  ```
  src/
  ├── app.py                 # Aplicação principal Streamlit
  ├── components/            # Componentes Streamlit reutilizáveis
  ├── services/              # Lógica de negócio
  ├── models/                # Modelos de PLN
  ├── utils/                 # Utilitários e helpers
  ├── data/                  # Dados e datasets
  └── tests/                 # Testes automatizados
  ```

# 4. Práticas de Desenvolvimento

## 4.1 Testes Automatizados

- Testes Unitários: Utilize pytest para criar testes unitários
  - Exemplo:
    ```python
    def test_calculate_total():
        assert calculate_total(10.0, 3) == 30.0
    ```

- Testes de Integração: Utilize pytest para testes de integração com modelos de PLN
  - Exemplo: Testar o pipeline completo de pré-processamento e análise de sentimento.

- Testes de Interface: Utilize streamlit-testing para testes da interface Streamlit.

## 4.2 Controle de Qualidade

- Revisão de Código: Todos os commits devem ser revisados por pelo menos um outro desenvolvedor.
- Utilizar flake8 para análise estática de código Python.
- Utilizar Black para formatação automática de código.
- Utilizar isort para organização automática de imports.

# 5. Ferramentas e Tecnologias

## 5.1 Ferramentas de Desenvolvimento

- Editor de Código: Utilize Visual Studio Code como editor padrão.
- Plugins recomendados: Python, Pylance, Black Formatter, isort, GitLens.

## 5.2 Tecnologias e Frameworks

- **Linguagem Principal**: Python 3.9+
- **Framework Web**: Streamlit para interface de usuário
- **Processamento de Linguagem Natural**:
  - NLTK para processamento básico de texto
  - spaCy para processamento avançado de linguagem natural
  - Transformers (Hugging Face) para modelos de linguagem
  - scikit-learn para algoritmos de machine learning
- **Manipulação de Dados**:
  - Pandas para análise e manipulação de dados
  - NumPy para computação numérica
  - Matplotlib e Plotly para visualizações
- **Gestão de Dependências**: Poetry ou pip com requirements.txt
- **Ambiente Virtual**: Utilize venv ou conda para isolamento de dependências

## 5.3 Bibliotecas Específicas de PLN

- **Pré-processamento**: NLTK, spaCy, re (regex)
- **Análise de Sentimento**: TextBlob, VADER, modelos customizados
- **Extração de Entidades**: spaCy NER, Stanford NER
- **Classificação de Texto**: scikit-learn, Transformers
- **Visualização de Texto**: WordCloud, Plotly, Matplotlib

