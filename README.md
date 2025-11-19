<Table>
  <tr>
    <td><a href= "https://www.comgas.com.br/"><img src="documentos/img/section1/logo-comgas.png" alt="Comgás" border="0"></td>
    <td>
      <a href= "https://www.inteli.edu.br/"><img src="documentos/img/section1/logo-Inteli.png" alt="Inteli - Instituto de Tecnologia e Liderança" border="0"></a>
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



## Professores:
### Orientador(a) 
- <a href="https://www.linkedin.com/in/vanunes/">Vanessa Nunes</a>
### Instrutores
- <a href="https://www.linkedin.com/in/reginaldo-arakaki-9574222b/">Computação - Reginaldo Arakaki</a>
- <a href="https://www.linkedin.com/in/professor1/">Computação - Bryan Ferreira</a>
- <a href="https://www.linkedin.com/in/cristinagramani/">Matemática e Física - Cristina Gramani</a>
- <a href="https://www.linkedin.com/in/lisane-valdo/">Negócios - Lisane Valdo</a>
- <a href="https://www.linkedin.com/in/francisco-escobar/">Design - Francisco Escobar</a> 
- <a href="https://www.linkedin.com/in/filipe-gon%C3%A7alves-08a55015b/">Liderança - Filipe Gonçalves</a>

## 📝 Descrição

**Problema Central:**
O processo atual de monitoramento de qualidade de atendimento telefônico é extremamente limitado, com apenas cerca de **1% das chamadas sendo avaliadas manualmente** por analistas. Este modelo apresenta múltiplas limitações:

- **Baixa Cobertura**: A amostragem de 1% é insuficiente para detectar padrões e problemas recorrentes
- **Alto Esforço Manual**: Cada avaliação requer escuta completa do áudio e análise manual por funcionários especializados
- **Processo Sequencial**: Dependência de intervenção humana em todas as etapas, criando gargalos operacionais
- **Falta de Padronização**: Ausência de critérios objetivos e consistentes para avaliação de qualidade
- **Tempo de Resposta Lento**: Horas ou dias para identificar e corrigir problemas no atendimento
- **Dificuldade de Escalabilidade**: Impossibilidade de aumentar a cobertura sem aumento proporcional de custos.

## 📝 LINKS

<a href="/documentos/manual-instalacao.md">Link para o Manual de Instruções</a> que explica como montar, conectar e utilizar o protótipo.

<a href="/documentos/index.md">Link para a documentação geral</a> do projeto.

## 📁 Estrutura de pastas

```
2025-2A-T13-ES07-G04/
├── documentos/
│   ├── img/
│   ├── tables/
│   ├── GestaoConfiguracao.md
│   ├── GestaoProjeto.md
│   ├── GuiaPadroesDesenvolvimento.md
│   ├── Index.md
│   ├── Manual-instalacao.md
│   ├── Orcamento-Projeto.md
│   └── Projeto.md
├── README.md
└── src/
    ├── backend/
    │   └── nlp_service/
    │       ├── api/
    │       │   ├── clients/
    │       │   ├── controllers/
    │       │   ├── models/
    │       │   ├── repositories/
    │       │   └── services/
    │       ├── data/
    │       │   └── examples/
    │       ├── Dockerfile
    │       ├── main.py
    │       └── requirements.txt
    ├── database/
    │   ├── 01_create_database.sql
    │   ├── 02_initial_data.sql
    │   └── readme.md
    ├── dataset/
    ├── docker-compose.yml
    ├── frontend/
    │   ├── app/
    │   ├── components/
    │   ├── next.config.js
    │   ├── package.json
    │   ├── tailwind.config.js
    │   ├── tsconfig.json
    │   └── types/
    └── types/
        └── chat.ts
```

Dentre os arquivos presentes na raiz do projeto, definem-se:

- **readme.md**: arquivo que serve como guia e explicação geral sobre o projeto (o mesmo que você está lendo agora).

- **documentos**: aqui estão todos os documentos do projeto, incluindo:
  - **img/**: pasta contendo imagens relacionadas ao projeto (diagramas BPMN, personas, matrizes, logotipos, etc.)
  - **GestaoConfiguracao.md**: documento de gestão de configuração
  - **GestaoProjeto.md**: documento de gestão do projeto
  - **GuiaPadroesDesenvolvimento.md**: guia de padrões de desenvolvimento
  - **Index.md**: índice da documentação
  - **Manual-instalacao.md**: manual de instalação
  - **Projeto.md**: documentação principal do projeto

- **src**: nesta pasta encontra-se todo o código fonte do sistema, incluindo:
  - **aad/**: módulo AAD
  - **database/**: scripts e configurações de banco de dados
  - **dataset/**: conjuntos de dados utilizados no projeto

- **.gitignore**: arquivo que define quais arquivos e pastas devem ser ignorados pelo Git

- **.github/**: pasta contendo configurações específicas do GitHub (workflows, templates, etc.)

## 💻 Configuração para desenvolvimento

Para configurar o desenvolvimento da aplicação, [instale o git](https://git-scm.com/downloads) e clone esse repositório em seu computador através do comando:

```
git clone https://github.com/Inteli-College/2025-2A-T13-ES07-G04
```
Em seguida siga as instruções presentes em nosso <a href="/documentos/manual-instalacao.md">manual de instalação</a>.

## 🗃 Histórico de lançamentos

* 0.1.0 - 15/08/2025
    * ESPECIFICAÇÃO DE REQUISITOS FUNCIONAIS E NÃO FUNCIONAIS
    * ENTENDIMENTO DO NEGÓCIO
    * GESTÃO DE PROJETO E CONFIGURAÇÃO
* 0.2.0 - 29/08/2025
    * DESIGN COMPREENSIVO E PROJETO VISUAL
    * DESENVOLVIMENTO E DOCUMENTAÇÃO TÉCNICA DO PROJETO
    * DESIGN COMPREENSIVO E PROJETO VISUAL
* 0.3.0 - 12/09/2025
    * PLANEJAMENTO DE TESTES SISTÊMICOS
    * DESENVOLVIMENTO E DOCUMENTAÇÃO TÉCNICA DO PROJETO
    * GESTÃO DE PROJETOS EVOLUTIVA
* 0.4.0 - 26/09/2025
    * GESTÃO DE PROJETOS EVOLUTIVA E ANÁLISE DE VIABILIDADE FINANCEIRA
    * EXECUÇÃO DE TESTES SISTÊMICOS
    * DESENVOLVIMENTO E DOCUMENTAÇÃO TÉCNICA DO PROJETO
* 0.5.0 - 09/10/2025
    * GESTÃO DE PROJETOS EVOLUTIVA E APRESENTAÇÃO FINAL
    * DOCUMENTAÇÃO TÉCNICA FINAL
    * DESENVOLVIMENTO E DOCUMENTAÇÃO TÉCNICA DO PROJETO

## 📋 Licença/License

<p xmlns:cc="http://creativecommons.org/ns#" xmlns:dct="http://purl.org/dc/terms/">
  <a property="dct:title" rel="cc:attributionURL" href="https://github.com/Inteli-College/2025-2A-T13-ES07-G04">S.O. System</a>
  by
  <a rel="cc:attributionURL dct:creator" property="cc:attributionName" href="https://www.inteli.edu.br/">INTELI,</a>
  <a rel="cc:attributionURL dct:creator" property="cc:attributionName" href="https://www.linkedin.com/in/arthur-bretas/">Arthur Bretas Oliveira,</a>
  <a rel="cc:attributionURL dct:creator" property="cc:attributionName" href="https://www.linkedin.com/in/joao-guilherme-salomao/">João Guilherme Salomão,</a>
  <a rel="cc:attributionURL dct:creator" property="cc:attributionName" href="https://www.linkedin.com/in/lucca-henrique-pereira/">Lucca Henrique Pereira,</a>
  <a rel="cc:attributionURL dct:creator" property="cc:attributionName" href="https://www.linkedin.com/in/marlos-do-carmo-guedes-366987250/">Marlos Guedes,</a>
  <a rel="cc:attributionURL dct:creator" property="cc:attributionName" href="https://www.linkedin.com/in/nicolasramons/">Nicolas Ramon,</a>
  <a rel="cc:attributionURL dct:creator" property="cc:attributionName" href="https://www.linkedin.com/in/rafael-furtado-victor-dos-santos/">Rafael Furtado,</a>
  <a rel="cc:attributionURL dct:creator" property="cc:attributionName" href="https://www.linkedin.com/in/thiagovolcati/">Thiago Volcati</a>
  is licensed under
  <a href="http://creativecommons.org/licenses/by/4.0/?ref=chooser-v1" target="_blank" rel="license noopener noreferrer" style="display:inline-block;">
    Attribution 4.0 International
    <img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/cc.svg?ref=chooser-v1" alt="CC logo">
    <img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/by.svg?ref=chooser-v1" alt="BY logo">
  </a>
</p>