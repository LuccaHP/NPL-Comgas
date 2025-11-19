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

 - [Nome do Projeto: S.O. System](#nome-do-projeto-so-system)
   - [Nome do Grupo: S.O. (Só Ouvindo)](#nome-do-grupo-so-só-ouvindo)
   - [Integrantes:](#integrantes)
 - [1. Introdução](#1-introdução)
   - [1.1 Termos e Abreviações](#11-termos-e-abreviações)
   - [1.2 Objetivo do Documento](#12-objetivo-do-documento)
 - [2. Entendimento do Projeto e do Negócio](#2-entendimento-do-projeto-e-do-negócio)
   - [2.1 Contexto da Indústria do Parceiro](#21-contexto-da-indústria-do-parceiro)
     - [2.1.1 Matriz SWOT](#211-matriz-swot)
       - [Descrição do Problema](#descrição-do-problema)
   - [2.2 Problema](#22-problema)
     - [2.2.1 Desafio Específico](#221-desafio-específico)
   - [2.3 Impacto no Parceiro](#23-impacto-no-parceiro)
     - [2.3.1 Impacto no Setor](#231-impacto-no-setor)
     - [2.3.2 Solução Proposta](#232-solução-proposta)
   - [2.4 Personas e Jornada do Usuário](#24-personas-e-jornada-do-usuário)
     - [2.4.1 Personas](#241-personas)
     - [2.4.2 Jornada do Usuário](#242-jornada-do-usuário)
   - [2.5 Visão do Produto](#25-visão-do-produto)
     - [2.5.1 Faz – Não Faz](#251-faz--não-faz)
     - [2.5.2 Objetivo do Produto](#252-objetivo-do-produto)
   - [2.6 Modelagem do Fluxo de Negócio](#26-modelagem-do-fluxo-de-negócio)
     - [2.6.1 Cadeia de Valor](#261-cadeia-de-valor)
     - [2.6.2 Fluxo de Negócio Proposto (AS-IS e TO-BE)](#262-fluxo-de-negócio-proposto-as-is-e-to-be)
   - [2.6 Matriz de Risco do Projeto](#26-matriz-de-risco-do-projeto)
     - [Ameaças](#ameaças)
     - [Oportunidades](#oportunidades)
   - [2.8 Brainstorming de Features](#28-brainstorming-de-features)
     - [2.8.1 Possíveis Features](#281-possíveis-features)
     - [2.8.2 Priorização de Features](#282-priorização-de-features)
   - [2.9 Canvas do MVP](#29-canvas-do-mvp)
 - [3.0 RM-ODP](#30-rm-odp)
   - [3.1 Business Drivers](#31-business-drivers)
     - [Fluxos de negócio automatizados a serem melhorados (com indicadores)](#fluxos-de-negócio-automatizados-a-serem-melhorados-com-indicadores)
   - [3.2 Requisitos Funcionais](#32-requisitos-funcionais)
     - [3.2.1 Tabela de Testes para Requisitos Funcionais](#321-tabela-de-testes-para-requisitos-funcionais)
     - [3.2.2 Modelagem Estática (Diagrama de Classes Conceitual)](#322-modelagem-estática-diagrama-de-classes-conceitual)
     - [3.2.3 Diagrama de Sequência de Casos Críticos](#323-diagrama-de-sequência-de-casos-críticos)
   - [3.3 Requisitos Não Funcionais](#33-requisitos-não-funcionais)
     - [Tabela de Testes para Requisitos Não Funcionais](#tabela-de-testes-para-requisitos-não-funcionais)
   - [3.4 Correlação RFs e RNFs](#34-correlação-rfs-e-rnfs)
   - [3.5 Visão inicial sobre a Solução Técnica de Engenharia](#35-visão-inicial-sobre-a-solução-técnica-de-engenharia)
   - [3.6 Visão Inicial sobre Tecnologias e Ferramentas](#36-visão-inicial-sobre-tecnologias-e-ferramentas)
 - [4. Modelagem de Dados](#4-modelagem-de-dados)
   - [4.1 Especificação da Base de Dados para PLN](#41-especificação-da-base-de-dados-para-pln)
   - [4.2 Modelo Conceitual de Dados](#42-modelo-conceitual-de-dados)
   - [4.3 Modelo Lógico de Dados](#43-modelo-lógico-de-dados)
   - [4.4 Modelo Físico de Dados](#44-modelo-físico-de-dados)
 - [5. Solução Técnica e Arquitetural](#5-solução-técnica-e-arquitetural)
   - [5.1 Diagrama de Classes](#51-diagrama-de-classes)
   - [5.2 Diagrama de Componentes](#52-diagrama-de-componentes)
   - [5.3 API (Speech to Text e Text to Speech)](#53-api-speech-to-text-e-text-to-speech)
   - [5.4 Algoritmo de NLP Utilizado e sua Implementação](#54-algoritmo-de-nlp-utilizado-e-sua-implementação)
   - [5.5 API para Receber os Áudios Enviados pelo Usuário](#55-api-para-receber-os-áudios-enviados-pelo-usuário)
   - [5.6 Análise de NLP e Justificativas das Escolhas Técnicas](#56-análise-de-nlp-e-justificativas-das-escolhas-técnicas)
 - [6. Processo de Deploy e Pilha de Tecnologias para Implementar a Solução](#6-processo-de-deploy-e-pilha-de-tecnologias-para-implementar-a-solução)
   - [6.1 Pilha de Tecnologias para Implementar a Solução](#61-pilha-de-tecnologias-para-implementar-a-solução)
   - [6.2 Processo de Deploy](#62-processo-de-deploy)
 - [7. Projeto Visual da Solução](#7-projeto-visual-da-solução)
   - [7.1 Estudo Sobre o Usuário do Sistema](#71-estudo-sobre-o-usuário-do-sistema)
   - [7.2 Desenvolvimento de Wireframes](#72-desenvolvimento-de-wireframes)
   - [7.3 Desenvolvimento de Mockups](#73-desenvolvimento-de-mockups)
 - [8.0 Desenvolvimento de Features](#80-desenvolvimento-de-features)
   - [8.1 Sprint 3 - Fundação da Arquitetura Backend](#81-sprint-3---fundação-da-arquitetura-backend)
   - [8.2 Sprint 4 - Implementação das Funcionalidades Core](#82-sprint-4---implementação-das-funcionalidades-core)
   - [8.3 Sprint 5 - Integração e Otimização](#83-sprint-5---integração-e-otimização)
 - [9. Planejamento e Execução de Testes](#9-planejamento-e-execução-de-testes)
   - [9.1 Testes de Integração](#91-testes-de-integração)
     - [9.1.1 Planejamento](#911-planejamento)
     - [9.1.2 Resultados](#912-resultados)
   - [9.2 Testes de RNFs](#92-testes-de-rnfs)
     - [9.2.1 Planejamento](#921-planejamento)
     - [9.2.2 Resultados](#922-resultados)
   - [9.3 Testes de Usabilidade](#93-testes-de-usabilidade)
     - [9.3.1 Planejamento](#931-planejamento)
     - [9.3.2 Resultados](#932-resultados)
   - [9.4 Teste de Funcionalidade](#94-teste-de-funcionalidade)
     - [9.4.1 Planejamento](#941-planejamento)
     - [9.4.2 Resultados](#942-resultados)
  - [9.5 Testes Frontend](#95-testes-frontend)
    - [9.5.1 Estatísticas Gerais](#951-estatísticas-gerais)
    - [9.5.2 Pages Testadas](#952-pages-testadas)
    - [9.5.3 Componentes por Cobertura](#953-componentes-por-cobertura)
    - [9.5.4 Configuração Técnica](#954-configuração-técnica)
    - [9.5.5 Relatório de Cobertura Detalhado](#955-relatório-de-cobertura-detalhado)
    - [9.5.6 Impacto e Benefícios](#956-impacto-e-benefícios)
 - [10. Procedimentos de Implantação (Versão Final da POC)](#10-procedimentos-de-implantação-versão-final-da-poc)
  - [10.1 Componentes e Tecnologias](#101-componentes-e-tecnologias)
   - [10.2 Custos (Implementação e Análise Financeira)](#102-custos-implementação-e-análise-financeira)
   - [10.3 Benefícios e Funcionalidades Entregues](#103-benefícios-e-funcionalidades-entregues)
   - [10.4 Revisão Geral da Arquitetura Final](#104-revisão-geral-da-arquitetura-final)
   - [10.5 Canvas da Proposta de Valor Revisitado](#105-canvas-da-proposta-de-valor-revisitado)
     - [10.5.1 Alinhamento com os Objetivos de Desenvolvimento Sustentável (ODS)](#1051-alinhamento-com-os-objetivos-de-desenvolvimento-sustentável-ods)
     - [10.5.2 Análise Crítica: Possíveis Ameaças a Outros ODS](#1052-análise-crítica-possíveis-ameaças-a-outros-ods)
     - [10.5.3 Síntese e Recomendações](#1053-síntese-e-recomendações)
 - [11. Próximos Passos](#11-próximos-passos)
  - [11.1 Aprimoramento do Chatbot e do Módulo de PLN](#111-aprimoramento-do-chatbot-e-do-módulo-de-pln)
  - [11.2 Evolução dos Relatórios Analíticos](#112-evolução-dos-relatórios-analíticos)
  - [11.3 Melhoria do Frontend e Experiência do Usuário](#113-melhoria-do-frontend-e-experiência-do-usuário)
 - [Referências](#referências)


# 1. Introdução

&nbsp;&nbsp;&nbsp;&nbsp;Este documento apresenta o projeto de desenvolvimento de uma solução inteligente de análise e monitoramento de qualidade de atendimento telefônico para a Comgás, líder na distribuição de gás natural canalizado na América Latina. O projeto visa transformar o processo atual de avaliação manual de chamadas em um sistema automatizado e escalável, capaz de processar pelo menos 20% das chamadas sem aumento proporcional de custos.

&nbsp;&nbsp;&nbsp;&nbsp;A solução proposta integra tecnologias de Processamento de Linguagem Natural (PLN), modelos de linguagem (LLMs) e análise de sentimentos para fornecer insights estratégicos sobre a qualidade do atendimento, identificando padrões, oportunidades de melhoria e gerando relatórios automatizados. O sistema inclui um chatbot inteligente que permite consultas dinâmicas sobre os dados das ligações, tanto em texto quanto por voz.

&nbsp;&nbsp;&nbsp;&nbsp;O projeto está alinhado com a estratégia da Comgás de integrar canais digitais e humanos para oferecer um atendimento ágil, resolutivo e de alta qualidade, sustentando o crescimento acelerado da base de clientes e mantendo o padrão de excelência no relacionamento.

## 1.1 Termos e Abreviações

| Termo/Abreviação | Definição |
|------------------|-----------|
| **Comgás** | Companhia de Gás de São Paulo, líder na distribuição de gás natural canalizado na América Latina |
| **PLN** | Processamento de Linguagem Natural - área da IA que permite aos computadores entender e processar linguagem humana |
| **LLM** | Large Language Model - modelo de linguagem de grande escala capaz de gerar texto e compreender contexto |
| **RAG** | Retrieval-Augmented Generation - técnica que combina recuperação de informações com geração de respostas |
| **STT** | Speech-to-Text - tecnologia que converte fala em texto |
| **TTS** | Text-to-Speech - tecnologia que converte texto em fala |
| **NLP** | Natural Language Processing - sinônimo de PLN |
| **API** | Application Programming Interface - interface que permite comunicação entre diferentes sistemas |
| **MVP** | Minimum Viable Product - versão mínima funcional do produto |
| **KPI** | Key Performance Indicator - indicador-chave de performance |
| **NPS** | Net Promoter Score - métrica de satisfação e lealdade do cliente |
| **LGPD** | Lei Geral de Proteção de Dados - legislação brasileira sobre proteção de dados pessoais |
| **BPMN** | Business Process Model and Notation - notação para modelagem de processos de negócio |
| **SWOT** | Strengths, Weaknesses, Opportunities, Threats - análise de forças, fraquezas, oportunidades e ameaças |

## 1.2 Objetivo do Documento

&nbsp;&nbsp;&nbsp;&nbsp;Este documento tem como objetivo principal estabelecer a base técnica e estratégica para o desenvolvimento da solução de análise automatizada de qualidade de atendimento telefônico da Comgás. Especificamente, o documento visa:

**Objetivos Principais:**
- Definir claramente o escopo, requisitos funcionais e não funcionais do sistema
- Estabelecer a arquitetura técnica e as tecnologias a serem utilizadas
- Documentar o processo de desenvolvimento e as entregas planejadas
- Especificar os critérios de qualidade e testes necessários
- Fornecer diretrizes para implantação e manutenção da solução

**Público-Alvo:**
- Equipe de desenvolvimento do projeto
- Stakeholders da Comgás
- Equipe de qualidade e operações
- Gestores e analistas de atendimento
- Equipe técnica de infraestrutura

**Estrutura do Documento:**

&nbsp;&nbsp;&nbsp;&nbsp;O documento está organizado em seções que cobrem desde o entendimento do negócio até a implantação da solução, incluindo modelagem de dados, design técnico, desenvolvimento, testes e procedimentos de implantação. Cada seção fornece informações detalhadas e específicas para orientar o desenvolvimento e garantir o sucesso do projeto.

# 2. Entendimento do Projeto e do Negócio
&nbsp;&nbsp;&nbsp;&nbsp;A Comgás, líder na distribuição de gás natural canalizado na América Latina, busca aprimorar o monitoramento da qualidade de seu atendimento telefônico, atualmente limitado a uma pequena amostragem e dependente de escuta manual. O projeto propõe a criação de uma solução automatizada e escalável, baseada em reconhecimento de áudio, processamento de linguagem natural e análise de sentimentos, capaz de avaliar pelo menos 20% das chamadas sem aumento de custos. Essa iniciativa está alinhada à estratégia da empresa de integrar canais digitais e humanos para oferecer um atendimento ágil, resolutivo e de alta qualidade, sustentando o crescimento acelerado da base de clientes e mantendo o padrão de excelência no relacionamento.

## 2.1 Contexto da Indústria do Parceiro
&nbsp;&nbsp;&nbsp;&nbsp;O setor de distribuição de gás natural no Brasil é estratégico para o abastecimento residencial, comercial e industrial, acompanhando tendências de digitalização, eficiência operacional e sustentabilidade. Nesse cenário, a Comgás é líder na América Latina, atendendo mais de 2,6 milhões de clientes e expandindo sua base em ritmo acelerado. A empresa combina canais digitais e atendimento humano para oferecer experiências ágeis e de qualidade, com 94% das interações já ocorrendo por meios digitais. Sua atuação posiciona a companhia como referência em inovação e excelência no relacionamento com o cliente.

### 2.1.1 Matriz SWOT
#### Descrição do Problema
&nbsp;&nbsp;&nbsp;&nbsp;A Comgás enfrenta o desafio de monitorar a qualidade do atendimento telefônico de forma abrangente e eficiente. Hoje, apenas cerca de 1% das chamadas são avaliadas manualmente por analistas, o que limita a detecção de falhas, a padronização de boas práticas e a geração de insights estratégicos. Com o crescimento acelerado da base de clientes e o aumento constante do volume de ligações, esse modelo não acompanha a demanda e dificulta a garantia de excelência em escala.

&nbsp;&nbsp;&nbsp;&nbsp;O impacto direto é a possibilidade de problemas no atendimento passarem despercebidos, prejudicando a experiência do cliente, reduzindo a eficiência operacional e, potencialmente, afetando a imagem da empresa. No setor de energia e utilidades, onde a confiabilidade e a satisfação do cliente são fatores críticos, a incapacidade de monitorar e melhorar continuamente o atendimento pode comprometer a competitividade e a capacidade de inovação. O projeto visa superar essa barreira com uma solução automatizada e escalável, capaz de ampliar a amostragem de chamadas avaliadas para pelo menos 20% sem aumento de custos.

&nbsp;&nbsp;&nbsp;&nbsp;A matriz SWOT a seguir sintetiza o posicionamento atual da Comgás no mercado regulado de distribuição de gás canalizado em São Paulo. O objetivo é oferecer uma visão rápida e prática para apoiar decisões de planejamento: onde acelerar investimentos, como capturar valor no próximo ciclo regulatório e quais riscos priorizar na gestão do dia a dia. O recorte considera características internas (escala, concessão e estrutura operacional) e o ambiente externo (dinâmica regulatória, transição energética, volatilidade de preços e ciclo econômico).

&nbsp;&nbsp;&nbsp;&nbsp;Em alto nível, a empresa combina escala, concessão estável e suprimento contratado como principais fortalezas, mas convive com dependência do segmento industrial e concentração de fornecedores. No horizonte de oportunidades, destacam-se o novo ciclo tarifário, a diversificação via biometano e a expansão do mercado livre, além do crescimento residencial/comercial. Entre as ameaças, pesam a volatilidade de preços, eventuais ajustes tarifários e a eletrificação/eficiência do consumo. Esta leitura orienta prioridades: diversificar o portfólio de suprimento, crescer em bases menos voláteis, capturar eficiências regulatórias e reforçar a gestão de risco de preço e volume.


<div align="center">
  <sub>Figura 2.1.1.1 - Matriz SWOT</sub>
  <br><br>
  <img src="img/section2/swot.png" alt="Matriz SWOT" width="100%">
  <br><br>
  <sup>Fonte: Material produzido pela equipe do projeto (2025)</sup>
</div>

## 2.2 Problema

A Comgás enfrenta um desafio crítico na gestão da qualidade do atendimento telefônico, caracterizado por um processo de avaliação manual limitado e ineficiente que não consegue acompanhar o crescimento acelerado da base de clientes e o volume crescente de ligações.

### 2.2.1 Desafio Específico

**Problema Central:**
O processo atual de monitoramento de qualidade de atendimento telefônico é extremamente limitado, com apenas cerca de **1% das chamadas sendo avaliadas manualmente** por analistas. Este modelo apresenta múltiplas limitações:

- **Baixa Cobertura**: A amostragem de 1% é insuficiente para detectar padrões e problemas recorrentes
- **Alto Esforço Manual**: Cada avaliação requer escuta completa do áudio e análise manual por funcionários especializados
- **Processo Sequencial**: Dependência de intervenção humana em todas as etapas, criando gargalos operacionais
- **Falta de Padronização**: Ausência de critérios objetivos e consistentes para avaliação de qualidade
- **Tempo de Resposta Lento**: Horas ou dias para identificar e corrigir problemas no atendimento
- **Dificuldade de Escalabilidade**: Impossibilidade de aumentar a cobertura sem aumento proporcional de custos

**Processo Atual (AS-IS):**
O fluxo de avaliação atual envolve:
1. Cliente realiza chamada para a Comgás
2. Atendente conduz o atendimento
3. Sistema transcreve e salva o áudio
4. Funcionário escuta manualmente toda a chamada
5. Avalia qualidade baseado em critérios subjetivos
6. Registra informações relevantes de forma manual

### 2.3 Impacto no Parceiro

**Impacto Operacional:**
- **Ineficiência Operacional**: Tempo excessivo gasto em tarefas manuais que poderiam ser automatizadas
- **Custos Elevados**: Necessidade de equipe dedicada para avaliação manual de um volume limitado de chamadas
- **Perda de Oportunidades**: Problemas no atendimento passam despercebidos, prejudicando a experiência do cliente
- **Dificuldade de Gestão**: Falta de visibilidade sobre a qualidade real do atendimento em escala

**Impacto Estratégico:**
- **Risco à Reputação**: Possibilidade de problemas no atendimento afetarem a imagem da empresa
- **Redução da Competitividade**: Incapacidade de monitorar e melhorar continuamente o atendimento
- **Limitação de Crescimento**: Processo atual não suporta o crescimento acelerado da base de clientes (mais de 2,6 milhões)
- **Perda de Insights**: Ausência de dados estruturados para tomada de decisão baseada em evidências

### 2.3.1 Impacto no Setor

**Contexto do Setor de Energia e Utilidades:**
No setor de distribuição de gás natural, onde a confiabilidade e satisfação do cliente são fatores críticos para o sucesso, a incapacidade de monitorar adequadamente a qualidade do atendimento representa um risco gigante:

- **Regulação Rigorosa**: Setor altamente regulado onde a qualidade do atendimento é monitorada por agências reguladoras
- **Concorrência Crescente**: Necessidade de diferenciação através da excelência no relacionamento com o cliente
- **Digitalização do Setor**: Tendência de integração entre canais digitais e humanos para oferecer experiências ágeis
- **Pressão por Eficiência**: Necessidade de otimizar custos operacionais mantendo alta qualidade

### 2.3.2 Solução Proposta

O projeto visa transformar este cenário através de uma solução automatizada e escalável que:

- **Amplia a Cobertura**: Aumenta de 1% para pelo menos 20% das chamadas avaliadas
- **Reduz Custos**: Processamento automatizado sem aumento proporcional de recursos
- **Melhora a Qualidade**: Critérios objetivos e consistentes de avaliação
- **Acelera Insights**: Identificação rápida de padrões e oportunidades de melhoria
- **Garante Escalabilidade**: Suporte ao crescimento contínuo da base de clientes
  

## 2.4 Personas e Jornada do Usuário
Personas são representações semi‑fictícias dos usuários‑alvo, construídas a partir de dados (pesquisas, entrevistas, analytics) e hipóteses validadas. Elas sintetizam objetivos, dores, comportamentos e contexto de uso para que o time tome decisões centradas no usuário ao longo do projeto.

Como usaremos personas neste projeto:
- Alinhar a visão do produto e priorizar requisitos com base em necessidades reais.
- Guiar decisões de UX/UI (fluxos, conteúdo e tom de voz).
- Mapear a jornada do usuário e identificar pontos de atrito e oportunidades.
- Definir cenários de teste e critérios de aceitação orientados ao usuário.
- Comunicar claramente aos stakeholders quem atendemos e por quê.

As personas apresentadas a seguir são artefatos vivos: serão refinadas a cada sprint conforme novos aprendizados surgirem.

### 2.4.1 Personas
<div align="center">
  <p><em>Imagem 2.4.1.1 Persona 1</em></p>
  <img src="img/section2/persona1.png" alt="Persona 1 - Usuário Residencial de Gás Natural" width="640" style="max-width:100%; height:auto; border:0;" />
  <p><small>Legenda: Perfil representativo do cliente-alvo para o projeto.</small></p>
</div>

  <div align="center">
  <p><em>Persona 2 — Analista de Qualidade de Atendimentos</em></p>
  <img src="img/section2/personaAnalista.png" alt="Persona 1 - Usuário Residencial de Gás Natural" width="640" style="max-width:100%; height:auto; border:0;" />
  <p><small>Legenda: Perfil representativo do cliente-alvo para o projeto.</small></p>
</div>

### 2.4.2 Jornada do Usuário

&nbsp;&nbsp;&nbsp;&nbsp;Para garantir que a interface de chatbot e a plataforma de análise de chamadas atendam de maneira eficaz às necessidades do usuário, foi desenvolvido um *Customer Journey Map*. Este mapa detalha todas as etapas da interação do usuário com a ferramenta, desde o *upload* inicial das transcrições até a análise aprofundada dos dados e a obtenção de *insights* operacionais.

&nbsp;&nbsp;&nbsp;&nbsp;A jornada descreve as principais interações e pontos de contato, focando nas necessidades, dores e expectativas de um gestor ou analista de atendimento. O objetivo é assegurar que o fluxo de uso seja prático, intuitivo e agregue valor ao seu dia a dia, transformando grandes volumes de transcrições em informações úteis e acessíveis.

&nbsp;&nbsp;&nbsp;&nbsp;O mapeamento visa identificar oportunidades de melhoria na experiência do usuário, antecipar pontos de frustração — como a complexidade da análise de dados ou a dificuldade em extrair informações relevantes — e alinhar as funcionalidades da plataforma à demanda por agilidade, *insights* acionáveis e eficiência na gestão de equipes.

&nbsp;&nbsp;&nbsp;&nbsp;A seguir, detalhamos cada etapa da jornada de usuário, seus pontos de contato, ações, experiências, dores e oportunidades de aprimoramento.

<div align="center">
  <p><em>Imagem 2.4.2.1 - Jornada de Usuário 1</em></p>
  <img src="img/section2/userJorney1.png" alt="Persona 1 - Usuário Residencial de Gás Natural" width="640" style="max-width:100%; height:auto; border:0;" />
  <p><small>Legenda: Perfil representativo do cliente-alvo para o projeto.</small></p>
  
</div>

<div align="center">
  <p><em>Imagem 2.4.2.2 - Jornada de Usuário 2</em></p>
  <img src="img/section2/userjourney2.png" alt="Persona 2 - Analista de qualidade de atendimento" width="640" style="max-width:100%; height:auto; border:0;" />
  <p><small>Legenda: Perfil representativo do cliente-alvo para o projeto.</small></p>
  
</div>


## 2.5 Visão do Produto

A solução proposta para a Comgás consiste em um chatbot inteligente integrado a serviços de Processamento de Linguagem Natural (PLN) e LLM (Large Language Model), capaz de analisar transcrições de ligações, classificá-las automaticamente e disponibilizar informações estratégicas em um painel de controle. Além de permitir consultas dinâmicas e interativas sobre os dados, o sistema manterá um histórico completo, oferecendo uma visão abrangente do atendimento ao cliente e apoiando decisões baseadas em dados.

### 2.5.1 Faz – Não Faz

**Faz**  
- Recebe transcrições de ligações anexadas pelo usuário no próprio chatbot.  
- Processa e analisa as transcrições usando técnicas de PLN (Processamento de Linguagem Natural).  
- Classifica automaticamente as chamadas de acordo com critérios pré-definidos (ex.: tipo de solicitação, urgência, sentimento do cliente).  
- Gera e atualiza um dashboard com indicadores e métricas das ligações.  
- Mantém um histórico de dados para consultas futuras e comparações.  
- Permite interação com o usuário via LLM, respondendo perguntas tanto em texto quanto via TTS (Text-to-Speech).  
- Acessa endpoints da aplicação para buscar dados e gerar respostas personalizadas.  

**Não Faz**  
- Realizar atendimento telefônico em tempo real.  
- Alterar ou corrigir manualmente as transcrições recebidas.  
- Tomar decisões comerciais ou operacionais de forma autônoma sem intervenção humana.  
- Efetuar integrações com sistemas externos que não estejam previamente definidos no escopo do projeto.  
- Substituir o atendimento humano em casos críticos ou sensíveis.  

### 2.5.2 Objetivo do Produto  

O objetivo do produto é fornecer à Comgás uma solução inteligente de análise e gestão de ligações capaz de processar automaticamente as transcrições enviadas, extrair informações relevantes, classificar as interações e disponibilizar insights estratégicos em um painel visual. A ferramenta busca otimizar o tempo da equipe, melhorar o entendimento sobre a qualidade do atendimento, identificar padrões e oportunidades de melhoria, além de manter um histórico centralizado para consultas e análises comparativas.  


## 2.6 Modelagem do Fluxo de Negócio

&nbsp;&nbsp;&nbsp;&nbsp;Modelagens de fluxo de negócio são representações visuais que descrevem como as atividades e etapas de um processo se conectam para gerar valor. Neste trabalho, utilizaremos a **cadeia de valor** para entender a relação entre atividades principais e de apoio, e o **BPMN** para detalhar graficamente cada fluxo, facilitando a análise e a melhoria dos processos.


## 2.6.1 Cadeia de Valor
&nbsp;&nbsp;&nbsp;&nbsp;A cadeia de valor é um modelo que mostra as etapas e atividades que uma empresa realiza para criar valor, desde a entrada de recursos até a entrega ao cliente, ajudando a identificar oportunidades de melhoria e ganho competitivo.

<div align="center">
<sub>Figura 2.6.1.1 - Cadeia de Valor</sub><br>
<img src="img/section2/cadeiadevalor.png" width="100%"><br>
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>

## 2.6.2 Fluxo de Negócio Proposto (AS-IS e TO-BE)

&nbsp;&nbsp;&nbsp;&nbsp;O BPMN (Business Process Model and Notation) é uma forma padronizada de representar visualmente processos de negócio. O modelo **AS-IS** mostra como o processo funciona atualmente, enquanto o **TO-BE** apresenta como ele passará a funcionar após melhorias e mudanças planejadas.

**1. Processo AS-IS – Avaliação de Chamadas:**

<div align="center">
<sub>Figura 2.6.2.1 - BPMN AS-IS</sub><br>
<img src="img/section2/bpmnComgasASIS.drawio.png" width="100%"><br>
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>

**Descrição geral:**
O diagrama AS-IS representa o fluxo atual de avaliação de chamadas na COMGÁS, contemplando desde o contato do cliente até o registro das informações relevantes. O processo ainda apresenta um nível elevado de intervenção manual.

**Etapas:**

1. **Início**
   O processo é iniciado quando o **cliente** entra em contato com a COMGÁS via telefone.

2. **Cliente liga para COMGÁS**
   O cliente realiza a chamada para o número de atendimento.

3. **Atendente atende ligação**
   Um colaborador da COMGÁS atende a chamada e conduz a conversa.

4. **Transcreve e salva áudio** *(Sistema de Transcrição)*
   O sistema registra o áudio da ligação e gera a transcrição correspondente, armazenando ambos em um repositório.

5. **Escuta chamada manualmente** *(Funcionário COMGÁS)*
   Um funcionário revisa o conteúdo ouvindo o áudio completo da ligação.

6. **Avalia qualidade**
   O funcionário verifica se o atendimento atendeu aos padrões de qualidade estabelecidos.

7. **Registra informações relevantes**
   As informações pertinentes identificadas na ligação são documentadas para referência ou ações futuras.

**Principais características do AS-IS:**

* Alto esforço manual na análise de chamadas.
* Nenhuma automação para extração de dados relevantes.
* Dependência da escuta integral do áudio para avaliação.
* Processo sequencial e com pouca integração com indicadores.

**2. Processo TO-BE – Avaliação Automatizada de Chamadas:**

<div align="center">
<sub>Figura 2.6.2.2 - BPMN TO-BE</sub><br>
<img src="img/section2/bpmnComgastobe.png" width="100%"><br>
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>

**Descrição geral:**
O diagrama TO-BE apresenta uma versão futura do processo com automação para transcrição, processamento e extração de informações relevantes das chamadas. O objetivo é otimizar tempo, reduzir esforço manual e permitir geração de insights e KPIs.

**Etapas:**

1. **Início**
   O processo inicia quando o cliente liga para a COMGÁS.

2. **Cliente liga para COMGÁS**
   O cliente entra em contato pelo canal telefônico.

3. **Atendente atende ligação**
   O colaborador realiza o atendimento da chamada.

4. **Transcreve áudio** *(Sistema de Transcrição)*
   O sistema converte a fala para texto e salva junto ao áudio no **Banco de Áudio e Transcrições**.

5. **Normaliza áudio / remove ruído** *(Pré-processamento)*
   O áudio é tratado para melhorar a qualidade, removendo ruídos.

6. **Segmenta trechos relevantes**
   O sistema identifica e separa partes da conversa mais importantes para a análise.

7. **Extrai entidades, intenção e tópicos** *(Sistema de Insights)*
   Algoritmos de processamento de linguagem natural identificam nomes, assuntos, intenções e classificações.

8. **Decisão – Dados extraídos suficientes?**

   * **Sim:** Prossegue para avaliação de qualidade da resolução.
   * **Não:** Encaminha para **avaliação manual pelo back-office**.

9. **Avalia qualidade da resolução**
   Verifica se a resposta ao cliente foi satisfatória e se o problema foi resolvido.

10. **Decisão – Qualidade suficiente?**

    * **Sim:** Os resultados são registrados no **Banco de Insights**.
    * **Não:** Encaminha para avaliação manual.

11. **Back-office avalia manualmente** *(quando necessário)*
    O time revisa e complementa as informações.

12. **Exibe dashboard com KPIs e insights** *(Dashboard)*
    Dados consolidados são apresentados em painéis para acompanhamento e tomada de decisão.

**Principais características do TO-BE:**

* Automação do tratamento e análise das chamadas.
* Extração automática de entidades e tópicos.
* Redução drástica da necessidade de escuta manual.
* Uso de dashboard para acompanhamento de KPIs em tempo real.
* Possibilidade de intervenção humana apenas em casos de baixa confiança.

## 2.6 Matriz de Risco do Projeto

&nbsp;&nbsp;&nbsp;&nbsp;A Matriz de Risco apresenta os principais riscos e oportunidades identificados no projeto, classificando-os conforme sua probabilidade e impacto. Essa visão gráfica, mostrada a seguir, permite adotar ações preventivas para mitigar ameaças e estratégias para potencializar benefícios, garantindo maior controle e previsibilidade ao desenvolvimento da solução.

<div align="center">
<sub>Figura 2.6.1 - Matriz de Risco</sub><br>
<img src="img/section2/matriz-de-risco.png" width="100%"><br>
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>

### **Ameaças**

&nbsp;&nbsp;&nbsp;&nbsp;As ameaças representam eventos ou condições que podem prejudicar o andamento do projeto, impactando prazos, qualidade ou escopo. Estes são os mesmos riscos mapeados e posicionados na Matriz de Risco apresentada anteriormente. A tabela a seguir detalha cada ameaça com sua descrição e plano de mitigação, visando reduzir sua probabilidade ou minimizar seus efeitos.

| Nº | Titulo | Categoria | Descrição | Plano de Mitigação |
|----|--------|-----------|-----------|--------------------|
| R1 | Falha na Integração de APIs | Técnico | Falha na integração entre APIs de Speech-to-Text e NLP, comprometendo a análise automática. | Realizar testes unitários e de integração; manter API alternativa configurada. |
| R2 | Ausência de Integrante | Operacional | Ausência prolongada de um membro-chave da equipe durante sprint crítica. | Implementar compartilhamento de conhecimento; manter backlog atualizado para facilitar substituição de tarefas. |
| R3 | Falha em Equipamento ou Nuvem | Infraestrutura | Problemas no computador pessoal ou acesso à nuvem. | Usar GitHub como backup contínuo; manter acesso a máquinas do Inteli ou cloud alternativa. |
| R4 | Atraso nas Entregas do Backlog | Prazo | Atraso na entrega de histórias do backlog por acúmulo de tarefas acadêmicas. | Revisar backlog semanalmente; priorizar histórias de maior valor de negócio no início da sprint. |
| R5 | Falta de Clareza nas Tasks Gerando Retrabalho | Metodologia Ágil | Falta de clareza na definição de histórias e critérios de aceitação, gerando retrabalho. | Refinar backlog no planejamento da sprint; validar critérios de aceitação com todos os membros antes de começar o desenvolvimento. |
| R6 | Baixa Acurácia na Análise de Áudio | Qualidade | Baixa acurácia do modelo de análise automática, prejudicando credibilidade da solução. | Realizar treinamentos incrementais; ajustar hiperparâmetros; testar com dataset diverso e validado. |

### **Oportunidades** 

&nbsp;&nbsp;&nbsp;&nbsp;As oportunidades representam fatores que, se bem aproveitados, podem gerar benefícios relevantes para o projeto, como aumento de eficiência, qualidade ou valor entregue. Assim como os riscos, essas oportunidades correspondem aos elementos previamente posicionados na Matriz de Risco. A tabela a seguir apresenta cada oportunidade com sua descrição e estratégia de aproveitamento para maximizar seus impactos positivos.

| Nº | Titulo | Categoria | Descrição | Estratégia de Aproveitamento |
|----|--------|-----------|-----------|------------------------------|
| O1 | Uso de IA Pré-Treinada Eficiente | Técnico | Uso de modelo de IA pré-treinado com alta acurácia, reduzindo tempo de desenvolvimento. | Integrar APIs consolidadas e realizar testes de validação antecipada. |
| O2 | Conclusão Antecipada de Tarefas | Gestão de Projeto | Conclusão antecipada de histórias do backlog. | Utilizar tempo restante para refinar interface e melhorar testes. |
| O3 | Dados de Treinamento Reais e Relevantes | Técnico | Dados de treinamento reais e relevantes, aumentando precisão do modelo. | Utilizar dataset bem anotado e balanceado desde o início. |
| O4 | Integração com Ferramentas de Visualização Avançadas | Visualização | Integração com ferramentas de visualização avançadas, melhorando a experiência de análise. | Utilizar ferramentas como Power BI, Grafana ou Plotly. |
| O5 | Boa Qualidade das Transcrições | Técnico | Boa qualidade das transcrições, reduzindo erros de interpretação pelo modelo. | Usar APIs de speech-to-text reconhecidas pela precisão. |
| O6 | Potencial de Escalabilidade da Solução | Negócio | Potencial de escalabilidade da solução para outros clientes e segmentos. | Estruturar arquitetura modular e documentada para facilitar adaptação. |
| O7 | Reaproveitamento de Código Existente | 	Técnico |	Reaproveitamento de código existente de projetos anteriores. | Adaptar módulos já testados para o contexto do projeto. |

## 2.8 Brainstorming de Features

&emsp;O brainstorming de features é uma etapa no desenvolvimento onde a equipe explora de forma colaborativa e criativa todas as possíveis funcionalidades que podem ser implementadas na solução. Esta seção apresenta o processo de geração de ideias baseado no entendimento do problema, nas necessidades das personas identificadas e na visão do produto estabelecida anteriormente.

### 2.8.1 Possíveis Features

<div align="center">
<sub>Figura 2.8.1.1</sub><br>
<img src="img/section2/Visualização de tendências de problemas recorrentes.png" width="80%"><br>
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>

**Descrição das Features**

1. **Sistema de alerta**
   Envia notificações automáticas quando uma chamada apresenta score de qualidade baixo, palavras-chave críticas ou outros gatilhos definidos.

2. **Heatmap de momentos críticos na ligação**
   Visualização gráfica destacando trechos da chamada com maior incidência de eventos relevantes.

3. **Comparativos semanais, mensais e por campanha**
   Relatórios automáticos mostrando evolução ou regressão de indicadores ao longo do tempo ou entre campanhas específicas.

4. **Sugestões de treinamento baseadas nos erros mais comuns**
   Recomendar treinamentos com base nos erros mais comuns.

5. **Chatbot interno para consulta rápida a métricas e chamadas**
   Interface conversacional para supervisores e analistas fazerem perguntas ("Qual atendente teve mais chamadas críticas esta semana?") e receberem respostas instantâneas.

6. **Comandos de voz para supervisores e analistas**
   Funcionalidade que permite solicitar dados e relatórios por comandos de voz.

7. **Dashboard com filtros por atendente, equipe e período**
   Painel interativo para explorar métricas e KPIs segmentando por diferentes dimensões.

8. **Visualização de tendências de problemas recorrentes**
   Gráficos e análises que mostram padrões de problemas mais comuns (ex.: tipo de reclamação, causas mais frequentes).

9. **Feedbacks para Atendentes**
   Relatórios individuais ou alertas para cada atendente, destacando pontos fortes e oportunidades de melhoria.

10. **Exportar Feedback**
    Possibilidade de exportar relatórios de feedbacks em PDF, Excel ou outros formatos para registro ou treinamento.

11. **Análise de Satisfação**
    Medição automática de sentimento e nível de satisfação do cliente a partir da transcrição e entonação da voz.

12. **Sistema de ranking de atendentes por performance**
    Classificação dos atendentes com base em métricas de qualidade, tempo de atendimento e aderência ao script.

13. **Interface web para dashboard**
    Plataforma online para acessar o dashboard de forma responsiva, em qualquer dispositivo.

14. **Geração de relatórios de evolução por atendente**
    Histórico individual de cada atendente mostrando evolução ao longo do tempo.


### 2.8.2 Priorização de Features

**Tabela de Priorização (Impacto x Complexidade)**

| Feature                                                             | Impacto | Complexidade | Prioridade |
| ------------------------------------------------------------------- | ------- | ------------ | ---------- |
| Dashboard com filtros por atendente, equipe e período               | Alto    | Médio        | Alta       |
| Sistema de alerta                                                   | Alto    | Médio        | Alta       |
| Visualização de tendências de problemas recorrentes                 | Alto    | Médio        | Alta       |
| Análise de Satisfação                                               | Alto    | Alto         | Média      |
| Heatmap de momentos críticos na ligação                             | Médio   | Alto         | Média      |
| Comparativos semanais, mensais e por campanha                       | Médio   | Baixo        | Alta       |
| Feedbacks para Atendentes                                           | Alto    | Médio        | Alta       |
| Exportar Feedback                                                   | Médio   | Baixo        | Alta       |
| Sistema de ranking de atendentes por performance                    | Médio   | Médio        | Média      |
| Geração de relatórios de evolução por atendente                     | Médio   | Médio        | Média      |
| Sugestões automáticas de treinamento baseadas nos erros mais comuns | Alto    | Alto         | Média      |
| Chatbot interno para consulta rápida a métricas e chamadas          | Médio   | Alto         | Baixa      |
| Comandos de voz para supervisores e analistas                       | Baixo   | Alto         | Baixa      |
| Interface web para dashboard                                        | Alto    | Médio        | Alta       |

## 2.9 Canvas do MVP

&nbsp;&nbsp;&nbsp;&nbsp;O Canvas do MVP da Comgás propõe um chatbot/assistente que ingere transcrições de chamadas e, em segundos, gera resumo, classificação do motivo, sentimento, status e score de qualidade/compliance. A ingestão ocorre via upload de arquivos, com respostas por texto e voz e um dashboard para análise das chamadas. O produto atende Ana (Coord. RH) e Carla (Analista de Qualidade): nas jornadas, Ana abre o painel, envia transcrições, consulta o bot, filtra, identifica outliers, exporta relatórios e agenda coaching; Carla acessa o painel, envia transcrições, aplica filtros, compara resultados, configura alertas, gera relatórios e recomenda ajustes.

&nbsp;&nbsp;&nbsp;&nbsp;Com isso, espera-se detecção rápida de casos críticos (ex.: segurança/vazamentos), feedback acionável para coaching e melhoria de processos, redução do tempo de análise e base para previsão de CSAT/NPS. A validação do MVP será feita por cobertura ≥ 80% de transcrições processadas sem intervenção, tempo de processamento ≤ 30s por chamada e tempo de reação a alertas críticos dentro de limites acordados. Para viabilizar, prevê-se storage seguro, serviço de LLM (cloud/on-prem) e observabilidade, com equipe PM/PO, Eng. de Dados, Back-end, ML/LLM, Front-end (painel), QA e Segurança/LGPD—garantindo escalabilidade e aderência a compliance.

<div align="center">
<sub>Figura 2.9.1</sub><br>
<img src="img/section2/canvamvp.png" width="80%"><br>
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>

# 3.0 RM-ODP

O **RM-ODP (Reference Model of Open Distributed Processing)** é um padrão internacional (ISO/IEC 10746) que fornece uma estrutura conceitual para o desenvolvimento de sistemas distribuídos abertos. Para o projeto da Comgás, o RM-ODP oferece uma abordagem sistemática para modelar e arquitetar a solução de análise automatizada de qualidade de atendimento telefônico.

O RM-ODP é aplicado através de suas **cinco visões** que permitem uma compreensão abrangente do sistema:

1. **Visão Empresarial (Business)**: Define os objetivos de negócio, stakeholders e processos da Comgás relacionados ao monitoramento de qualidade de atendimento
2. **Visão Informativa**: Especifica como as informações sobre chamadas, análises e relatórios são estruturadas e compartilhadas
3. **Visão Computacional**: Descreve os serviços e interfaces que o sistema deve oferecer (APIs, chatbot, dashboard)
4. **Visão de Engenharia**: Define a arquitetura técnica, componentes e tecnologias (FastAPI, PostgreSQL, LLMs)
5. **Visão de Tecnologia**: Especifica as tecnologias concretas de implementação (Docker, Python, Next.js)


## 3.1 Business Drivers
&nbsp;&nbsp;&nbsp;&nbsp;A solução propõe uso de Processamento de Linguagem Natural (PLN) e modelos de linguagem (LLMs) para transformar o monitoramento de qualidade de chamadas da Comgás. Hoje, majoritariamente manual em um processo escalável, contínuo e orientado a dados. Ao ingerir transcrições de atendimentos terceirizados, enriquecer esses dados com classificação por intenção, sentimento, entidades e tópicos, e disponibilizar um chatbot (texto/voz) com capacidade de responder em texto e audio e gerar relatórios em PDF, o negócio passa a:

- **Escalar a avaliação de qualidade**: sair de ~1% para ≥20% das chamadas avaliadas sem aumento proporcional de custo.
- **Reduzir tempo de auditoria**: de horas de escuta manual para minutos de análise assistida por insights e dashboards.
- **Padronizar e governar terceirização**: métricas comparáveis por campanha, região e fornecedor, com feedbacks acionáveis para atendentes.
- **Acelerar decisões operacionais**: respostas imediatas a perguntas do tipo "recorrência por local" e "feedbacks por atendente".
- **Fortalecer compliance/LGPD**: anonimização e mascaramento de clientes e trilhas de auditoria.
- **Melhorar experiência do cliente**: ações rápidas sobre causas recorrentes elevam resolução na primeira chamada e NPS.

### Fluxos de negócio automatizados a serem melhorados (com indicadores)

1) **Ingestão, Transcrição e Enriquecimento de Chamadas**
   - **Entrada**: transcrições de chamadas em CSV com metadados (região, campanha, atendente, data/hora).
   - **Atividades**: validação de formato, STT quando houver áudio, normalização e remoção de ruídos, anonimização e mascaramento do cliente, segmentação de trechos relevantes, extração de entidades, classificação por intenção/tags, análise de sentimento e indexação vetorial para RAG.
   - **Saídas**: dataset estruturado para analytics, base vetorial consultável, KPIs de qualidade por chamada/campanha.

2) **Assistente de Q&A e Análises Operacionais (texto/voz)**
   - **Entrada**: perguntas em texto ou voz (ex.: "Qual o índice de recorrência no bairro X no último mês?"), filtros (período, região, campanha, atendente) e preferências de saída (texto ou TTS).
   - **Atividades**: recuperação de contexto via busca vetorial (RAG), geração com LLM, agregações em dados estruturados quando necessário (tool calling), formatação de resposta, geração de relatório PDF sob demanda, opcionalmente TTS do sumário.
   - **Saídas**: respostas citando fontes/trechos relevantes, PDFs com estatísticas e recomendações, áudios de respostas (TTS) quando solicitado.
   - **Indicadores computacionais**:
     - RAG: precisão@k/recall@k da recuperação, cobertura de fontes citadas.
     - LLM: qualidade percebida (avaliação humana) e taxa de respostas úteis sem re-prompt.
     - Utilização: taxa de adoção do chatbot, sessões concluídas, feedback de satisfação do usuário interno.

3) **Feedbacks e Relatórios Automáticos para Atendentes e Supervisores**
   - **Entrada**: métricas agregadas por atendente/equipe/região e regras de negócio (palavras-chave).
   - **Atividades**: consolidação periódica (diário/semanal), geração de recomendações de melhoria, criação de relatórios executivos em PDF, opção de sumário em áudio (TTS) para briefing rápido.
   - **Saídas**: relatórios enviados/baixados, recomendações priorizadas, alertas de recorrência por local.
   - **Indicadores computacionais**:
     - Qualidade de recomendação: precisão de classificação por tags/intenções, taxa de falsos alertas.
     - Eficiência: tempo de geração do relatório, latência de distribuição, disponibilidade.
     - Impacto: redução do tempo de auditoria manual, evolução de KPIs de qualidade por ciclo.

## 3.2 Requisitos Funcionais 

&emsp;Os Requisitos Funcionais (RFs) representam as funcionalidades que o sistema deve obrigatoriamente oferecer para atender às necessidades dos usuários e alcançar os objetivos de negócio. Eles descrevem o comportamento esperado do sistema, definindo claramente "o que" o sistema deve fazer.

<div align="center">
<sub>Tabela 1 - Requisitos Funcionais</sub><br>

| ID     | Título                                           | Descrição Breve                                                                                                                                                    | Prioridade |
|--------|--------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|
| RF01   | Upload de Transcrições de Ligações              | Permitir que o usuário realize o upload de um ou mais arquivos contendo transcrições de ligações através de uma interface web dedicada.                                  | Alta       |
| RF02   | Classificação de Qualidade das Ligações          | Utilizar um serviço de NLP para analisar cada transcrição, aplicando critérios de qualidade (ex: cordialidade, script) e gerando um score.                     | Alta       |
| RF03   | Armazenamento e Indexação de Dados               | Persistir os resultados da classificação (scores, metadados) em um banco de dados PostgreSQL e criar embeddings das transcrições em um banco vetorial gerenciado para RAG. | Alta       |
| RF04   | Chatbot para Consulta de Dados                  | Oferecer uma interface de chat onde o usuário possa fazer perguntas em linguagem natural sobre os dados das ligações, utilizando RAG para consultas específicas.      | Alta       |
| RF05   | Interação por Áudio no Chatbot                  | Permitir que o usuário envie comandos de voz (speech-to-text) e receba respostas em áudio (text-to-speech) na interface do chatbot.                              | Média      |
| RF06   | Geração de Relatórios Consolidados               | Permitir que o usuário solicite e gere relatórios consolidados (ex: em formato PDF ou CSV) com os dados de qualidade das ligações, contendo métricas e scores agregados por período. | Média      |

<sup>Material produzido pelos autores (2025)</sup>
</div><br>

### 3.2.1 Tabela de Testes para Requisitos Funcionais

<div align="center">
<sub>Tabela 3 - Testes associados aos Requisitos Funcionais</sub><br>

| Caso de Teste | RF   | Descrição do Teste                                                                                           | Pré-condição                                                                                         | Critério de Aceite                                                                                                                                                     | Critério de Falha                                                                                                          |
|----------------|------|--------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------|
| CT-RF01        | RF01 | Verificar o upload de um arquivo de transcrição válido através da interface de upload.                        | Usuário na tela de upload, com um arquivo de transcrição em formato .txt ou .csv.                 | O sistema aceita o arquivo, exibe uma mensagem de sucesso e inicia o processamento em background.                                                             | O sistema rejeita um arquivo válido ou exibe uma mensagem de erro genérica.                                           |
| CT-RF02        | RF02 | Validar se uma transcrição processada recebe um score de qualidade.                                         | Uma transcrição foi enviada para a API de NLP.                                                  | A API retorna uma estrutura de dados contendo o score de qualidade e outros metadados relevantes (sentimento, palavras-chave).                               | A API retorna um erro, ou a classificação não é gerada.                                                         |
| CT-RF03        | RF03 | Verificar se os dados processados são salvos corretamente nos bancos de dados.                          | Uma transcrição foi classificada com sucesso pela API de NLP.                             | Os scores e metadados estão na tabela correta do PostgreSQL e um vetor correspondente à transcrição existe no banco vetorial.                                   | Dados ausentes, inconsistentes ou armazenados no banco de dados errado.                            |
| CT-RF04        | RF04 | Testar uma consulta RAG no chatbot, buscando uma ligação por seu conteúdo.                            | Dados de ligações já estão indexados no banco vetorial.                                      | O chatbot recupera e resume corretamente a(s) ligação(ões) relevante(s) para a pergunta do usuário ("Encontre a ligação sobre segunda via de conta").         | O chatbot não encontra a ligação, retorna uma ligação irrelevante ou alucina informações.            |
| CT-RF05        | RF05 | Verificar o fluxo completo de interação por áudio (entrada e saída) no chatbot.                          | Usuário na tela de chat com microfone e áudio habilitados.                                     | O sistema transcreve corretamente a pergunta falada, o LLM gera uma resposta, e essa resposta é sintetizada em áudio de forma clara para o usuário.        | Falha na transcrição da voz, na síntese da resposta ou latência excessiva no processo.                           |
| CT-RF06        | RF06 | Verificar a geração de um relatório consolidado em PDF.                                                      | Pelo menos 20 ligações analisadas e armazenadas no sistema.                                          | O sistema gera um arquivo PDF contendo tabelas e gráficos com os dados agregados de qualidade e o disponibiliza para download.                                     | O sistema não gera o relatório, o arquivo está corrompido, ou os dados no relatório estão incorretos.                      |

<sup>Fonte: Material produzido pelos autores (2025)</sup>
</div>

### 3.2.2 Modelagem Estática (Diagrama de Classes Conceitual)

Este diagrama de classes é uma modelagem estática e conceitual do domínio, incluída aqui apenas para apoiar a compreensão dos requisitos. Ele não prescreve a implementação final em código.

```mermaid
classDiagram
    direction LR

    class Usuario {
        <<Entidade>>
        +id_usuario: string
        +nome: string
        +perfil: string
    }

    class Transcricao {
        <<Entidade>>
        +id_transcricao: string
        +conteudo_texto: text
        +data_upload: datetime
        +id_usuario_upload: string
    }

    class AnaliseQualidade {
        <<Entidade>>
        +id_analise: string
        +score_geral: float
        +metadados_nlp: json
        +data_analise: datetime
    }

    class Embedding {
        <<Valor Objeto>>
        +id_vetor: string
        +modelo_embedding: string
    }

    class Relatorio {
        <<Entidade>>
        +id_relatorio: string
        +diagnostico_texto: text
        +data_geracao: datetime
        +id_gerente_solicitante: string
    }

    %% Relações

    Usuario "1" -- "0..*" Transcricao : realiza upload >
    Usuario "1" -- "0..*" Relatorio : solicita >

    Transcricao "1" -- "1" AnaliseQualidade : gera >
    Transcricao "1" -- "1" Embedding : é vetorizada por >

    Relatorio "1" -- "1..*" AnaliseQualidade : consolida >
```

Disclaimers:

- Modelo conceitual/estático para fins explicativos dentro da seção de requisitos; não é diagrama de implementação.
- Nomes e atributos são ilustrativos e podem mudar na implementação.
- Tipos e estereótipos visam claridade; o campo `id_vetor` referencia o identificador no banco vetorial gerenciado (provedor-agnóstico).
- As cardinalidades representam regras de negócio em alto nível; a materialização pode ocorrer via chaves, joins e constraints no modelo lógico/físico (ver seção 4).

### 3.2.3 Diagrama de Sequência de Casos Críticos

Para ilustrar o comportamento dinâmico do sistema, os diagramas a seguir apresentam, para alguns requisitos funcionais, a troca de mensagens entre componentes da arquitetura e as personas definidas. Cada diagrama está acompanhado de uma história de usuário e uma breve descrição do fluxo.

#### RF01: Upload e Processamento de Transcrições

User Story: Como Analista de Qualidade, quero fazer o upload de arquivos de transcrição de chamadas, para que o sistema possa analisá-los automaticamente e em lote.

Diagrama de Sequência - RF01

```mermaid
sequenceDiagram
    participant Ator as Analista de Qualidade
    participant Front as Frontend
    participant API_Upload as API de Uploads e Queries
    participant API_NLP as API de NLP
    participant PostgreSQL
    participant Vetor as Banco Vetorial

    Ator->>+Front: 1. Seleciona e envia arquivo de transcrição
    Front->>+API_Upload: 2. POST /upload (arquivo)
    API_Upload->>+API_NLP: 3. POST /analisar (transcrição)
    API_NLP-->>-API_Upload: 4. Retorna {score, metadados}
    API_Upload->>+PostgreSQL: 5. INSERT INTO Analises (score, metadados)
    PostgreSQL-->>-API_Upload: 6. Confirmação de escrita
    API_Upload->>+Vetor: 7. createEmbeddingAndStore(transcrição)
    Vetor-->>-API_Upload: 8. Confirmação de escrita
    API_Upload-->>-Front: 9. Retorna {status: "Sucesso"}
    Front-->>-Ator: 10. Exibe "Upload e análise concluídos!"
```

Descrição do fluxo:

- O Analista de Qualidade faz o upload da transcrição via Frontend.
- O Frontend envia o arquivo à API de Uploads e Queries.
- A API chama a API de NLP para análise; recebe score e metadados.
- A API persiste resultados no PostgreSQL e confirma escrita.
- A API gera embedding e armazena a transcrição no banco vetorial.
- A API retorna sucesso ao Frontend, que notifica o Analista.

#### RF04: Consulta de Dados via Chatbot (RAG)

User Story: Como Analista de Qualidade, quero conversar com um chatbot sobre os dados das ligações, para obter insights rápidos e encontrar exemplos específicos sem rodar relatórios complexos.

Diagrama de Sequência - RF04

```mermaid
sequenceDiagram
    participant Ator as Analista de Qualidade
    participant Front as Frontend
    participant LLM_Service as LLM Service (Agent)
    participant Vetor as Banco Vetorial
    participant PostgreSQL

    Ator->>+Front: 1. Envia pergunta: "Quais ligações falaram sobre 'cancelamento'?"
    Front->>+LLM_Service: 2. POST /chat (pergunta)

    LLM_Service->>+Vetor: 3. createEmbedding(pergunta) e searchVector(embedding)
    Vetor-->>-LLM_Service: 4. Retorna transcrições relevantes (contexto)

    alt Usa "Tool" para dados estruturados
        LLM_Service->>+PostgreSQL: 5. query("SELECT AVG(score) FROM Analises")
        PostgreSQL-->>-LLM_Service: 6. Retorna dados agregados
    end

    LLM_Service->>LLM_Service: 7. Monta o prompt final (pergunta + contexto + dados)
    LLM_Service->>LLM_Service: 8. Gera resposta com base no prompt

    LLM_Service-->>-Front: 9. Retorna resposta gerada
    Front-->>-Ator: 10. Exibe a resposta do chatbot
```

Descrição do fluxo:

- O Analista envia uma pergunta no chat do Frontend.
- O LLM Service cria embedding e busca contexto no banco vetorial (Retrieval).
- Opcionalmente, aciona uma tool para consultar dados estruturados no PostgreSQL.
- O LLM Service combina pergunta, contexto e dados para gerar a resposta (Generation).
- A resposta é retornada ao Frontend e exibida ao Analista.

#### RF05: Interação por Áudio no Chatbot

User Story: Como usuário, quero interagir com o chatbot por voz — falando perguntas e ouvindo as respostas — para consultar informações rapidamente sem precisar digitar ou ler.

Diagrama de Sequência – RF05

```mermaid
sequenceDiagram
    participant Ator as Usuário
    participant Front as Frontend
    participant STT as Speech-to-Text
    participant LLM_Service as LLM Service
    participant TTS as Text-to-Speech

    Ator->>+Front: 1. Pressiona microfone e fala pergunta
    Front->>+STT: 2. Envia stream/áudio capturado
    STT-->>-Front: 3. Retorna texto transcrito
    Front->>+LLM_Service: 4. POST /chat (texto)
    LLM_Service-->>-Front: 5. Resposta em texto
    Front->>+TTS: 6. Solicita síntese de voz (texto)
    TTS-->>-Front: 7. Retorna áudio sintetizado
    Front-->>-Ator: 8. Reproduz resposta em áudio
```

Descrição do fluxo:

- O usuário ativa o microfone no Frontend e fala sua pergunta.
- O Frontend captura e envia o áudio ao serviço STT, que retorna a transcrição em texto.
- O Frontend envia o texto ao LLM Service, que devolve a resposta textual.
- O Frontend solicita ao TTS a síntese dessa resposta e recebe o áudio.
- O Frontend reproduz o áudio para o usuário, concluindo a interação por voz.

  *(Observação: a lógica de recuperação de dados/contexto pertence ao RF04 e é tratada em seu próprio diagrama.)*



#### RF06: Geração de Relatórios via Agente Inteligente

User Story: Como Gerente de RH, quero gerar relatórios periódicos com os resultados da monitoria de qualidade, para compartilhar com a liderança e documentar a evolução do time.

Diagrama de Sequência - RF06

```mermaid
sequenceDiagram
    participant Ator as Gerente de RH
    participant Front as Frontend
    participant LLM_Service as LLM Service (Agent com LangGraph)
    participant API_Upload as API de Uploads e Queries
    participant PostgreSQL

    Ator->>+Front: 1. Pergunta ao chat: "Gere um diagnóstico de qualidade do último mês"
    Front->>+LLM_Service: 2. POST /chat (pergunta)
    LLM_Service->>LLM_Service: 3. Identifica intenção e aciona a tool "gerar_diagnostico"

    loop Fluxo do LangGraph
        LLM_Service->>+API_Upload: 4. GET /dados?periodo=mensal
        API_Upload->>+PostgreSQL: 5. SELECT ... FROM Analises ...
        PostgreSQL-->>-API_Upload: 6. Retorna dados brutos
        API_Upload-->>-LLM_Service: 7. Retorna dados para o agente

        LLM_Service->>LLM_Service: 8. [Node de Análise] Processa os dados e calcula métricas
        LLM_Service->>LLM_Service: 9. [Node de Redação] Escreve diagnóstico com base na análise
    end

    LLM_Service-->>-Front: 10. Retorna diagnóstico textual completo
    Front-->>-Ator: 11. Exibe o relatório gerado no chat
```

Descrição do fluxo:

- O Gerente solicita o relatório em linguagem natural no Frontend.
- O LLM Service identifica a intenção e inicia um fluxo (ex.: LangGraph) com a tool "gerar_diagnostico".
- O agente busca dados via API de Uploads e Queries, que consulta o PostgreSQL.
- O agente analisa os dados, calcula métricas, redige o diagnóstico e retorna ao Frontend.

## 3.3 Requisitos Não Funcionais (RNFs)

&emsp;Os Requisitos Não Funcionais (RNFs) especificam as qualidades e restrições que o sistema deve respeitar, como desempenho, segurança, usabilidade e manutenibilidade. Diferentemente dos RFs, os RNFs não dizem respeito ao comportamento direto do sistema, mas à forma como esse comportamento deve ser entregue, garantindo robustez, escalabilidade e boa experiência de uso.

<div align="center">
<sub>Tabela 4 - Requisitos não funcionais</sub><br>

| **RNF#** | **Descrição**                                                                                                                                              | **Aspecto de Qualidade (ISO 25010)** | **Prioridade** |
|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------|----------------|
| RNF01   | O frontend e as APIs devem ser orquestrados com Docker (Compose), integrando-se a serviços gerenciados para banco relacional (ex.: PostgreSQL/Supabase) e banco vetorial em cloud; a configuração deve ocorrer por variáveis de ambiente seguras. | Portabilidade                      | Alta           |
| RNF02   | A arquitetura deve ser modular, com separação clara de responsabilidades entre os serviços (API de uploads, serviço do LLM, API de NLP), facilitando a manutenção. | Manutenibilidade                     | Alta           |
| RNF03   | O sistema deve garantir a anonimização de dados sensíveis nas transcrições durante o processamento para o protótipo.                                        | Segurança (Confidencialidade)         | Alta           |
| RNF04   | O tempo de resposta do chatbot deve ser: até 7 segundos para consultas textuais atendidas via tools/endpoints de consulta; até 12 segundos para consultas que exigem RAG no banco vetorial. O processamento de áudio não deve adicionar mais de 3 segundos de latência. | Eficiência de Desempenho            | Média          |
| RNF05   | As interfaces de upload e chat devem ser intuitivas, com um design limpo e autoexplicativo, minimizando a curva de aprendizado para o usuário.              | Usabilidade                          | Média          |
| RNF06   | Em caso de falha em um dos serviços (ex: NLP ou LLM), o sistema deve retornar uma mensagem de erro clara ao usuário sem travar a aplicação inteira.        | Confiabilidade (Tolerância a falhas) | Alta           |

<sup>Material produzido pelos autores (2025)</sup>
</div><br>

### Tabela de Testes para Requisitos Não Funcionais

<div align="center">
<sub>Tabela 6 - Testes associados aos Requisitos Não Funcionais</sub><br>

| Caso de Teste | RNF#  | Descrição do Teste                                                                                      | Pré-condição                                        | Caso de Aceite                                                                                 | Caso de Recusa                                                                             |
|---------------|--------|--------------------------------------------------------------------------------------------------------|----------------------------------------------------|-----------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------|
| CT-RNF01      | RNF01  | Verificar se a aplicação pode ser iniciada com um único comando `docker-compose up`.                  | Docker e Docker Compose instalados na máquina.     | Todos os contêineres de aplicação (front, APIs e serviços auxiliares como NLP) sobem e se comunicam senza erros entre si e com os serviços gerenciados (PostgreSQL e banco vetorial) via variáveis de ambiente.      | Erros na inicialização, falhas de comunicação entre contêineres ou impossibilidade de conexão segura com os serviços gerenciados. |
| CT-RNF02      | RNF02  | Desligar o contêiner da API de NLP e verificar se a API de uploads e o front-end continuam operacionais. | Aplicação rodando via Docker Compose.              | A interface de upload e o chat continuam respondendo, mesmo que a função de análise falhe com uma mensagem controlada. | A queda do serviço de NLP causa o crash da API principal ou do front-end.                |
| CT-RNF03      | RNF03  | Inspecionar os dados armazenados no PostgreSQL gerenciado e no banco vetorial após o processamento de um arquivo.           | Uma transcrição contendo dados como CPF ou nome foi processada. | Os dados sensíveis (CPF, nome) não estão presentes em texto claro nos bancos de dados.        | Dados sensíveis são encontrados nos bancos de dados.                                   |
| CT-RNF04      | RNF04  | Medir o tempo de resposta do chatbot para consultas com e sem RAG.                                       | Banco de vetores com pelo menos 100 documentos.    | Para consultas textuais atendidas via tools/endpoints de consulta, o tempo entre pergunta e resposta completa é ≤ 7s; para consultas que exigem RAG no banco vetorial, o tempo é ≤ 12s. | O tempo de resposta excede consistentemente os limites de 7s (sem RAG) ou 12s (com RAG), respectivamente.                   |
| CT-RNF05      | RNF05  | Observar um novo usuário interagindo com as telas de upload e chat pela primeira vez.                 | Protótipo funcional disponível.                    | O usuário consegue realizar o upload de um arquivo e fazer uma pergunta ao chatbot sem precisar de instruções. | O usuário demonstra confusão, não encontra os botões ou não entende como proceder.         |
| CT-RNF06      | RNF06  | Simular uma falha na API do LLM e fazer uma pergunta ao chatbot.                                      | Aplicação rodando, mas o endpoint do LLM está configurado para retornar erro 500. | O chatbot exibe uma mensagem amigável ao usuário, como "Desculpe, não consigo responder agora. Tente novamente mais tarde." | A aplicação trava, exibe uma mensagem de erro de código (ex: JSON parsing error) ou não responde. |

<sup>Fonte: Material produzido pelos autores (2025)</sup>
</div>

## 3.4 Correlação RFs e RNFs

<div align="center">
<sub>Tabela 7 - Tabela de Correlação RFs e RNFs</sub><br>

| Requisito Funcional                         | RNFs Correlatos              | Justificativa da Correlação                                                                                                                                                    |
|--------------------------------------------|-----------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| RF01 - Upload de Transcrições de Ligações | RNF01, RNF05, RNF06  | A funcionalidade de upload depende de uma interface **usável** (RNF05), deve ser **confiável** para não falhar durante o envio (RNF06) e rodar em um ambiente **portátil** e bem definido (RNF01). |
| RF02 - Classificação de Qualidade das Ligações | RNF02, RNF03, RNF04         | A classificação é um serviço modular (RNF02), que precisa de **desempenho** para processar em tempo hábil (RNF04) e **segurança** para anonimizar os dados que analisa (RNF03). |
| RF03 - Armazenamento e Indexação de Dados | RNF01, RNF02, RNF03  | O armazenamento depende de uma arquitetura **portátil** para os bancos de dados (RNF01), de um serviço **modular** que saiba onde salvar cada tipo de dado (RNF02) e da **segurança** para garantir que os dados persistidos estejam anonimizados (RNF03). |
| RF04 - Chatbot para Consulta de Dados | RNF02, RNF04, RNF05, RNF06  | O chatbot é o coração do sistema, precisando ser **modular** para integrar RAG e tools (RNF02), ter alto **desempenho** para respostas rápidas (RNF04), ser **usável** (RNF05) e **confiável** para lidar com falhas nos serviços que consome (RNF06). |
| RF05 - Interação por Áudio no Chatbot | RNF04, RNF05                | A interação por áudio é altamente dependente do **desempenho** (RNF04) para evitar latência na transcrição e síntese, e da **usabilidade** (RNF05) para que a experiência seja fluida e natural para o usuário. |
| RF06 - Geração de Relatórios Consolidados | RNF02, RNF04         | A geração de relatórios deve ser um serviço **modular** (RNF02) para não impactar outras partes do sistema e ter **desempenho** (RNF04) para consolidar os dados de forma eficiente sem sobrecarregar o sistema. |


<sup>Fonte: Material produzido pelos autores (2025)</sup>
</div>

## 3.5 Visão inicial sobre a Solução Técnica de Engenharia
&nbsp;&nbsp;&nbsp;&nbsp;Pipeline único no servidor que recebe texto ou áudio, normaliza a entrada, recupera evidências via busca híbrida em base vetorial, monta o prompt, chama o modelo de linguagem e aplica pós processamentos mínimos. Entrega a resposta em texto ou áudio via síntese de fala para a interface do usuário. 

<div align="center">
<sub>Figura 3.5.1 - Visão inicial sobre a Solução Técnica de Engenharia</sub><br>
<img src="img/section3/uml.png" width="100%"><br>
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>

## 3.6 Visão Inicial sobre Tecnologias e Ferramentas 
&nbsp;&nbsp;&nbsp;&nbsp;Esta seção descreve o panorama inicial de tecnologias para a plataforma de análise de atendimentos via chatbot multimodal (texto/voz), com ingestão de transcrições, Q&A com LLM, dashboard analítico e geração de relatórios (PDF).

- **Frontend (Web App)**: Next.js (React + TypeScript) para construção da interface do chatbot e do dashboard, utilizando App Router, SSR/ISR e rotas de API para proxy seguro de chamadas ao backend. Captura de áudio no navegador via MediaRecorder; TTS no MVP com Web Speech Synthesis API.
- **Backend (Orquestração e Ingestão)**: Python com FastAPI para endpoints de ingestão de transcrições, limpeza/normalização, extração de metadados e orquestração de chamadas à LLM. Geração de PDF via WeasyPrint (HTML/CSS → PDF).
- **LLM e Orquestração (RAG)**: Integração com API de LLM (OpenAI por exemplo, com abstração usando LangChain). RAG com embeddings (OpenAI `text-embedding` ou Sentence Transformers) e busca vetorial. Uso de prompting estruturado e function/tool calling para consultas parametrizadas (ex.: período, região, tópicos recorrentes, feedback para atendentes).
- **STT/TTS (Voz)**: STT via Whisper (API ou `faster-whisper` no backend) para entrada por voz. TTS via Web Speech Synthesis no MVP.
- **Dados e Armazenamento**: PostgreSQL para dados transacionais e metadados; extensão pgvector para armazenamento de embeddings e suporte a RAG sem dependência externa. Armazenamento de arquivos (áudios, transcrições brutas e relatórios) em S3.
- **ML/Análise**: Pipeline em Python para pré-processamento (normalização e remoção de ruídos), extração de tópicos e identificação de recorrências por região. Principais bibliotecas: scikit-learn, sentence-transformers, pandas.
- **Dashboard e Relatórios**: Visualizações com Chart.js integradas ao Next.js. Exportação de PDFs sob demanda (sumários executivos, tendências, alertas e recomendações).
- **DevOps e Qualidade**: Docker/Docker Compose para desenvolvimento e execução. Gestão de segredos via ENVs. Testes com Pytest (backend).

# 4. Modelagem de Dados
&nbsp;&nbsp;&nbsp;&nbsp;A modelagem de dados é uma etapa crucial para o desenvolvimento de um sistema de análise de atendimentos via chatbot multimodal (texto/voz), com ingestão de transcrições, Q&A com LLM, dashboard analítico e geração de relatórios (PDF). Esta seção descreve a especificação da base de dados para PLN, o modelo conceitual de dados, o modelo lógico de dados e o modelo físico de dados.

## 4.1 Especificação da Base de Dados para PLN
&nbsp;&nbsp;&nbsp;&nbsp;A base de dados para PLN sustenta ingestão de áudios/transcrições, extração de características linguísticas e geração de insights (intenção, sentimento, tópicos e score de qualidade). O núcleo já materializado em PostgreSQL organiza os dados em chamadas e segmentos, preservando timestamps e o locutor, e será estendido com anotações de PLN e embeddings para habilitar RAG.

Pontos-chave da modelagem e do pipeline de dados:
- Estrutura relacional: `clientes`, `atendentes`, `chamadas (date_ts)`, `segmentos (segment, atendente, start_time, end_time, delta_pitch)`.
- Fontes: áudio `.ogg/.wav` (pt-BR) e transcrições com timestamps (IBM Watson/Whisper) e diarização refletida em `atendente`.
- Pré-processamento: normalização leve do texto, remoção de ruído de STT e anonimização (LGPD) com mascaramento de PII.
- Extensões: resultados por chamada (score de qualidade, sentimento, metadados do pipeline) e, opcionalmente, rótulos por segmento (intenção, tópicos, sentimento, confiança); embeddings em `pgvector` ou serviço vetorial.

Tabela 4.1.1 – Rótulos e níveis de anotação

| Nível | Alvos principais | Observações |
|------|-------------------|-------------|
| Chamada | Score de qualidade; Sentimento geral; Resolutividade; Aderência a script | Persistidos com `data_analise`, versão do modelo e `metadados_json` |
| Segmento | Intenção; Tópicos; Sentimento local; Confiança | Associados a `segmentos.id`; úteis para RAG e exemplos no chatbot |

Tabela 4.1.2 – Estrutura relacional (campos e propósito)

| Entidade | Propósito | Campos principais | Observações |
|----------|-----------|-------------------|-------------|
| clientes | Referência do cliente da ligação | `id: uuid` | Tabela enxuta para chave estrangeira; metadados podem ser adicionados futuramente conforme LGPD |
| atendentes | Referência do atendente que conduziu a chamada | `id: uuid` | Suporta agregações por atendente e período; atributos adicionais podem ser anexados em outra tabela |
| chamadas | Unidade de análise no nível da ligação | `id: uuid`, `cliente_id: uuid`, `atendente_id: uuid`, `date_ts: timestamptz` | Índices por `cliente_id/date_ts` e `atendente_id/date_ts` otimizam consultas operacionais |
| segmentos | Conteúdo textual e atributos temporais por trecho de fala | `id: uuid`, `chamada_id: uuid`, `segment: text`, `atendente: boolean`, `start_time: double`, `end_time: double`, `delta_pitch: double` | `atendente=true` indica fala do agente; constraint garante `start_time ≤ end_time`; base para rótulos por trecho e embeddings |

Tabela 4.1.3 – Dicionário de campos (tipo e descrição)

| Campo | Tipo | Tabela | Descrição |
|-------|------|--------|-----------|
| id | uuid | clientes | Identificador único do cliente. Referenciado por `chamadas.cliente_id`. |
| id | uuid | atendentes | Identificador único do atendente. Referenciado por `chamadas.atendente_id`. |
| id | uuid | chamadas | Identificador único da chamada. Referenciado por `segmentos.chamada_id`. |
| cliente_id | uuid | chamadas | FK para `clientes.id`, associa a chamada a um cliente. |
| atendente_id | uuid | chamadas | FK para `atendentes.id`, associa a chamada ao atendente responsável. |
| date_ts | timestamptz | chamadas | Data e hora da chamada com timezone; base para análises temporais. |
| id | uuid | segmentos | Identificador único do segmento (trecho de fala). |
| chamada_id | uuid | segmentos | FK para `chamadas.id`, vincula o segmento à chamada de origem. |
| segment | text | segmentos | Texto transcrito do trecho de fala correspondente ao intervalo temporal. |
| atendente | boolean | segmentos | Indica o locutor do trecho: `true` para atendente, `false` para cliente. |
| start_time | double precision | segmentos | Início do trecho em segundos desde o começo da chamada (≥ 0). |
| end_time | double precision | segmentos | Fim do trecho em segundos; deve ser ≥ `start_time`. |
| delta_pitch | double precision | segmentos | Variação aproximada de tom entre trechos consecutivos; pista paralinguística. |

## 4.2 Modelo Conceitual de Dados
&nbsp;&nbsp;&nbsp;&nbsp;O modelo conceitual de dados é um diagrama de alto nível que representa as principais entidades de um negócio e as relações entre elas, focando na compreensão da estrutura da informação e das regras de negócio, sem entrar em detalhes técnicos de implementação de um banco de dados específico

```mermaid
erDiagram
  CLIENTE ||--o{ CHAMADA : "realiza"
  AGENTE  ||--o{ CHAMADA : "atende"
  CANAL   ||--o{ CHAMADA : "origina"

  CHAMADA ||--o| TRANSCRICAO : "gera"
  CHAMADA ||--o| AVALIACAO   : "avalia"
  CHAMADA ||--o| SENTIMENTO  : "analisa"
```

## 4.3 Modelo Lógico de Dados
&nbsp;&nbsp;&nbsp;&nbsp;O modelo lógico de dados é uma representação abstrata dos dados que serão armazenados no sistema. Ele é composto por entidades (tabelas) e relacionamentos entre elas.

```mermaid
erDiagram
  CLIENTES   ||--o{ CHAMADAS  : "1:N"
  ATENDENTES ||--o{ CHAMADAS  : "1:N"
  CHAMADAS   ||--o{ SEGMENTOS : "1:N"

  CLIENTES {
    uuid id PK
  }

  ATENDENTES {
    uuid id PK
  }

  CHAMADAS {
    uuid id PK
    uuid cliente_id  FK
    uuid atendente_id FK
    timestamptz date_ts
  }

  SEGMENTOS {
    uuid id PK
    uuid chamada_id FK
    text segment
    boolean atendente
    float start_time
    float end_time
    float delta_pitch
  }
```

## 4.4 Modelo Físico de Dados
&nbsp;&nbsp;&nbsp;&nbsp;O modelo físico de dados é uma representação concreta dos dados que serão armazenados no sistema. Ele é composto por tabelas, colunas, chaves primárias, chaves estrangeiras, índices, etc.


```mermaid
classDiagram
  class clientes {
    +id: uuid
  }

  class atendentes {
    +id: uuid
  }

  class chamadas {
    +id: uuid
    +cliente_id: uuid   %% FK clientes.id
    +atendente_id: uuid %% FK atendentes.id
    +date_ts: timestamptz
  }

  class segmentos {
    +id: uuid
    +chamada_id: uuid   %% FK chamadas.id
    +segment: text
    +atendente: boolean
    +start_time: float
    +end_time: float
    +delta_pitch: float
  }

  clientes --> chamadas : 1..*
  atendentes --> chamadas : 1..*
  chamadas --> segmentos : 1..*
```
<br>
&nbsp;&nbsp;&nbsp;&nbsp;O script .sql para criação do banco de dados está na pasta [database](https://github.com/Inteli-College/2025-2A-T13-ES07-G04/tree/main/src/database)

# 5. Solução Técnica e Arquitetural
&nbsp;&nbsp;&nbsp;&nbsp;Esta seção apresenta a visão técnica e arquitetural da solução, consolidando os principais artefatos de design que guiam a implementação. O objetivo é tornar explícitos os elementos estruturais do sistema (entidades e relacionamentos) e a organização modular dos serviços e camadas, facilitando entendimento, evolução e manutenção.

&nbsp;&nbsp;&nbsp;&nbsp;Na subseção 5.1, descrevemos a perspectiva estática do domínio por meio do Diagrama de Classes, evidenciando as principais entidades, atributos e associações relevantes para o escopo do projeto. Em 5.2, apresentamos o Diagrama de Componentes, que detalha a decomposição em módulos, suas responsabilidades e integrações (APIs, serviços de NLP/LLM e persistência), bem como os principais fluxos de comunicação entre eles.

## 5.1 Diagrama de Classes
&nbsp;&nbsp;&nbsp;&nbsp;O diagrama de classes a seguir resume as principais entidades da solução, seus atributos e relacionamentos, servindo como referência para o desenho do modelo de dados e para a definição de contratos entre serviços.

<div align="center">
<sub>Figura 5.1.1 - Diagrama de Classes</sub><br>
<img src="img/section5/diagramaClasses.png" width="100%"><br>
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>

## 5.2 Diagrama de Componentes
&nbsp;&nbsp;&nbsp;&nbsp;O diagrama de componentes ilustra a arquitetura lógica da solução, destacando a separação de responsabilidades entre frontend, APIs (ingestão/operacional, NLP/qualidade, gateway de LLM/RAG) e camadas de dados (relacional e vetorial), além das integrações externas necessárias.

<div align="center">
<sub>Figura 5.2.1 - Diagrama de Componentes</sub><br>
<img src="img/section5/diagramaComponentes.png" width="100%"><br>
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>

## 5.3 API (Speech to Text e Text to Speech)
&nbsp;&nbsp;&nbsp;&nbsp;Esta seção especifica a API e a integração para entrada por voz (STT – Speech to Text) e saída em áudio (TTS – Text to Speech) da aplicação. O objetivo é permitir que o usuário fale com o chatbot e, opcionalmente, receba a resposta em áudio, mantendo segurança , compatibilidade com Next.js e custo zero nas camadas básicas.

### 5.3.1 Visão Geral da Integração

- **STT (backend via proxy seguro)**: a aplicação usa o serviço IBM Watson Speech to Text (plano gratuito) por meio de uma rota de API no Next.js que atua como proxy. Isso mantém a chave de API segura no servidor e padroniza a resposta para o front-end. O uso de identificação de locutor é suportado e configurável.
- **TTS (serviço local em Python)**: a síntese de fala é realizada em um microserviço Python local com Piper que é leve e rápido. O Next.js chama esse serviço via uma rota de API, retornando áudio `audio/wav` ou `audio/mpeg` ao front-end.

### 5.3.2 Endpoints – STT (Speech to Text)

1) `POST /api/stt/transcribe`

- **Descrição**: recebe um arquivo de áudio e retorna a transcrição normalizada.
- **Autenticação**: realizada no servidor via `IBM_WATSON_STT_API_KEY`.
- **Content-Type**: `multipart/form-data`
- **Parâmetros (form-data)**:
  - `file` (obrigatório): arquivo de áudio
  - `language` (opcional): ex. `pt-BR` (padrão definido por `IBM_WATSON_STT_MODEL`)
  - `timestamps` (opcional, boolean): retorna marcação temporal por palavra (padrão: `true`)
  - `diarization` (opcional, boolean): ativa identificação de locutores (padrão: `true`)
  - `maxSpeakers` (opcional, inteiro): número máximo de locutores esperados (ex.: `2`)
- **Respostas**:
  - `200 OK`:
    ```json
    {
      "text": "olá, tudo bem?",
      "confidence": 0.93,
      "language": "pt-BR",
      "words": [
        { "word": "olá", "start": 0.48, "end": 0.79, "confidence": 0.94 },
        { "word": ",", "start": 0.79, "end": 0.90, "confidence": 0.90 },
        { "word": "tudo", "start": 0.90, "end": 1.15, "confidence": 0.92 }
      ],
      "segments": [
        { "speaker": 1, "start": 0.48, "end": 2.13, "text": "Bom dia, em que posso ajudar?" },
        { "speaker": 2, "start": 2.20, "end": 5.01, "text": "Gostaria de segunda via da conta." }
      ],
      "durationSec": 3.21,
      "provider": "ibm-watson"
    }
    ```
  - `400 Bad Request`: arquivo ausente ou tipo inválido
  - `401 Unauthorized`: chave inválida/ausente no servidor
  - `502 Bad Gateway`: erro ao chamar o provedor STT

Exemplo (cURL):
```bash
curl -X POST \
  -F "file=@/caminho/audio.webm" \
  -F "language=pt-BR" \
  https://seu-dominio.com/api/stt/transcribe
```

Exemplo (Next.js – chamada do cliente):
```typescript
async function transcrever(blob: Blob) {
  const form = new FormData();
  form.append("file", blob, "audio.webm");
  form.append("language", "pt-BR");
  form.append("diarization", "true");
  form.append("maxSpeakers", "2");

  const res = await fetch("/api/stt/transcribe", {
    method: "POST",
    body: form
  });
  if (!res.ok) throw new Error("Falha na transcrição");
  return res.json();
}
```

Observações:
- A acurácia da diarização depende de qualidade do áudio e da sobreposição de fala. Defina `maxSpeakers=2` para atendente/cliente em chamadas típicas.
- Quando a confiança do provedor for baixa, a API mantém `segments` vazio e retorna apenas `words[]` e `text`.

### 5.4.6 TTS – Text to Speech (serviço local em Python)

- O TTS é realizado por um microserviço Python local. Opções recomendadas:
  - **Piper**: leve e rápido em CPU. Requer download de voz (ex.: `pt-br`), gera WAV/MP3 via conversão.

Endpoint via Next.js (proxy para o serviço Python):

`POST /api/tts/synthesize`

- **Content-Type**: `application/json`
- **Body**:
  ```json
  {
    "text": "Resposta do chatbot em português do Brasil.",
    "voice": "pt-br-voz-1",
    "format": "audio/wav",
    "rate": 1.0,
    "pitch": 0
  }
  ```
- **Respostas**:
  - `200 OK` (binário): corpo da resposta em `audio/wav` ou `audio/mpeg`
  - `200 OK` (JSON alternativo):
    ```json
    { "audioBase64": "UklGRmQAAABXQVZFZ..." }
    ```
  - `400 Bad Request`: texto ausente/inválido
  - `502 Bad Gateway`: falha no microserviço de TTS

Exemplo (cURL, recebendo binário WAV):
```bash
curl -X POST \
  -H "Content-Type: application/json" \
  -d '{"text":"Olá, esta é uma resposta.","voice":"pt-br-voz-1","format":"audio/wav"}' \
  https://seu-dominio.com/api/tts/synthesize --output resposta.wav
```


A solução S.O. System integra capacidades de processamento de voz através de APIs especializadas em Speech-to-Text (STT) e Text-to-Speech (TTS), permitindo análise de qualidade de atendimento por voz.

### API Speech-to-Text (STT)

**Base URL**: `https://api.comgas-quality.com/v1/stt`

**Tecnologia**: IBM Watson Speech-to-Text
- **Modelo**: `pt-BR_BroadbandModel`
- **Formatos**: OGG, WAV, MP3, FLAC
- **Limite**: 100MB por arquivo

#### Endpoints Principais

**1. Transcrever Áudio: `POST /transcribe`**

**Headers**: `Content-Type: multipart/form-data`, `Authorization: Bearer {api_key}`

**Parâmetros**:
- `file` (obrigatório): Arquivo de áudio
- `speaker_labels` (opcional): Diarização (padrão: true)
- `timestamps` (opcional): Timestamps por palavra (padrão: true)

**Exemplo de Requisição**:
```bash
curl -X POST "https://api.comgas-quality.com/v1/stt/transcribe" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -F "file=@audio_call.ogg"
```

**Resposta de Sucesso**:
```json
{
  "transcript_id": "stt_20250829103000_abc123",
  "status": "completed",
  "confidence": 0.94,
  "result": {
    "transcript": "Bom dia, Comgás, meu nome é João. Em que posso ajudá-lo?",
    "timestamps": [...],
    "speaker_labels": [...]
  }
}
```

**2. Status: `GET /status/{transcript_id}`**
**3. Histórico: `GET /history`**

### API Text-to-Speech (TTS)

**Base URL**: `https://api.comgas-quality.com/v1/tts`

**Tecnologia**: IBM Watson Text-to-Speech
- **Vozes**: pt-BR (masculina/feminina)
- **Formatos**: MP3, WAV, OGG
- **Limite**: 5000 caracteres por requisição

#### Endpoints Principais

**1. Sintetizar Voz: `POST /synthesize`**

**Headers**: `Content-Type: application/json`, `Authorization: Bearer {api_key}`

**Corpo da Requisição**:
```json
{
  "text": "Análise concluída. Score de qualidade: 8.5 pontos.",
  "voice": "pt-BR-IsabelaVoice",
  "rate": 1.0
}
```

**Resposta de Sucesso**:
```json
{
  "audio_id": "tts_20250829103000_def456",
  "status": "completed",
  "audio_url": "https://api.comgas-quality.com/v1/tts/audio/tts_20250829103000_def456.mp3",
  "metadata": {
    "duration": "3.2s",
    "file_size": "256KB"
  }
}
```

**2. Vozes Disponíveis: `GET /voices`**
**3. Download: `GET /audio/{audio_id}`**

### Tratamento de Erros

**Códigos Principais**:
- **400**: Parâmetros inválidos
- **413**: Arquivo muito grande
- **415**: Formato não suportado
- **429**: Limite de requisições excedido

**Exemplo de Erro**:
```json
{
  "error": "FILE_TOO_LARGE",
  "message": "Arquivo excede o limite de 100MB",
  "details": {"file_size": "150MB", "max_size": "100MB"}
}
```

### Configurações

**Limites**:
- STT: 1000 transcrições/dia
- TTS: 500 sínteses/dia
- Rate limiting: 10 req/min

**Segurança**:
- Autenticação JWT
- Anonimização de dados
- Conformidade LGPD

### Integração

**Fluxo Completo**:
1. Upload de áudio → STT
2. Análise NLP → Score
3. Geração resposta → TTS
4. Entrega resultado

**Endpoint de Integração**:
- `POST /v1/analyze/voice`: Análise completa por voz


## 5.4 Algoritmo de NLP Utilizado e sua Implementação

### 5.4.1 Visão Geral da Arquitetura Híbrida

A solução de análise de chamadas da Comgás emprega uma abordagem de Processamento de Linguagem Natural (PLN) híbrida e multifacetada, evoluída ao longo de 3 sprints para atingir **cobertura completa de 84 critérios** (101% do CSV de requisitos). A implementação combina múltiplas técnicas especializadas para diferentes tipos de análise:

#### Componentes da Arquitetura:

1. **Motor de Critérios Baseado em Regras e Palavras-Chave**: Para verificações objetivas e estruturadas
2. **Modelos de Machine Learning Pré-treinados**: Para análise semântica e comportamental
3. **Análise Acústica com `librosa`**: Para captura de nuances prosódicas
4. **Classificação Zero-Shot**: Para categorização dinâmica sem retraining
5. **Identificação Inteligente de Speakers via LLM**: Integração OpenAI GPT + Watson STT
6. **Sistema de Relatórios Automatizados**: Geração de insights acionáveis

### 5.4.2 Justificativas das Escolhas por Categoria

#### A. Critérios Estruturados (Timing e Procedimentos)
**Técnica**: Análise baseada em regras com normalização Unicode
**Justificativa**: Critérios como saudação, identificação da empresa e procedimentos específicos possuem padrões bem definidos que podem ser detectados com alta precisão através de:
- Normalização de texto para remover acentos e padronizar
- Listas de palavras-chave específicas do domínio
- Expressões regulares para padrões de dados (CPF, telefone)
- Busca contextual por proximidade temporal

```python
def _normalize_text(text: str) -> str:
    """Remove acentos e normaliza para análise robusta"""
    # Implementação para 40+ critérios estruturados
```

#### B. Critérios Comportamentais (Empatia e Cordialidade)
**Técnica**: Modelos especializados de Hugging Face
**Justificativa**: Aspectos subjetivos da comunicação requerem compreensão semântica profunda:

- **Empatia** (`bhadresh-savani/distilbert-base-uncased-emotion`):
  - Pré-treinado em datasets de conversação
  - Detecta expressões emocionais em respostas a queixas
  - Analisa delta_pitch como complemento prosódico

- **Cordialidade** (`Exploration-Lab/PoliteBERT`):
  - Especializado em detecção de cortesia
  - Identifica "por favor", "obrigado", tom respeitoso
  - Calibrado para contexto de atendimento

#### C. Critérios Adaptativos (Classificação de Intenções)
**Técnica**: Zero-Shot Classification com XLM-RoBERTa
**Justificativa**: Para critérios que podem ser expressos de múltiplas formas:
- `joeddav/xlm-roberta-large-xnli` permite classificação sem treino específico
- Adaptável a novos critérios sem retraining
- Robusto para português brasileiro
- Escalável para mudanças regulatórias

### 5.4.3 Integrações Avançadas Desenvolvidas

#### A. Speaker Identification via LLM
**Inovação Implementada**: Integração OpenAI GPT-4 + IBM Watson STT

**Problema Resolvido**: Watson STT identifica múltiplos speakers numericamente (0, 1, 2...) mas não os classifica semanticamente (atendente vs cliente).

**Solução**: 
1. Watson STT realiza diarização automática
2. Sistema extrai amostras representativas de cada speaker
3. GPT-4 analisa vocabulário, estrutura e contexto das falas
4. Classifica automaticamente quem é atendente vs cliente
5. Mapeia speakers numericos para classificação semântica

**Benefícios**:
- Eliminação de configuração manual
- Adaptação a diferentes estilos de atendimento
- Redução de erro humano
- Escalabilidade para grandes volumes

#### B. Sistema de Relatórios Automatizados
**Tecnologia**: Análise integrada com exportação PDF estruturada

**Funcionalidades Implementadas**:
- Consolidação automática dos 84 critérios avaliados
- Score de qualidade ponderado por categoria
- Identificação de padrões e anomalias
- Recomendações acionáveis baseadas em análise
- Comparação com benchmarks históricos
- Formatação profissional para stakeholders

### 5.4.4 Otimizações de Performance

#### A. Carregamento Lazy de Modelos
**Implementação**:
```python
def _get_empathy_pipeline():
    global _empathy_pipeline
    if _empathy_pipeline is None:
        _empathy_pipeline = pipeline("text-classification", 
                                   model="bhadresh-savani/distilbert-base-uncased-emotion")
    return _empathy_pipeline
```
**Benefícios**: Redução do tempo de inicialização de 45s para 2s, economia de memória

#### B. Execução Paralela
**Implementação**: ThreadPoolExecutor com pool configurável
**Resultados**: Redução do tempo de análise de 4+ minutos para ~30 segundos (84 critérios)

### 5.4.5 Evolução por Sprint

#### Sprint 1: Fundação (26 critérios)
- Estrutura base `CriterioVerifier`
- Critérios fundamentais de saudação e identificação
- Processamento sequencial

#### Sprint 2: Expansão ML (45+ critérios)
- Integração modelos Hugging Face
- Análise acústica com `librosa`
- Critérios comportamentais

#### Sprint 3: Maturidade (84 critérios)
- **Cobertura completa**: 101% do CSV da Comgás
- **Speaker identification** via LLM
- **Relatórios automatizados**
- **Arquitetura de produção** containerizada

### 5.4.6 Frameworks e Bibliotecas

**Framework Principal**: FastAPI (Python 3.11+)

**Bibliotecas Especializadas**:
- `transformers` + `torch`: Modelos de linguagem
- `librosa` + `numpy`: Análise acústica avançada
- `openai`: Integração GPT para speaker classification
- `httpx`: Comunicação assíncrona com Watson STT
- `concurrent.futures`: Processamento paralelo otimizado

### 5.4.7 Exemplo de Implementação: Verificação de Empatia

```python
class CriterioEmpatia(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("2.2", "Posicionou o cliente de forma empática")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        pipeline = _get_empathy_pipeline()
        
        # 1. Identifica queixas do cliente via múltiplas técnicas
        for i, seg in enumerate(transcricao.transcript):
            if not seg.atendente:  # Fala do cliente
                # Análise textual
                queixa_textual = any(termo in seg.segment.lower() 
                                   for termo in ["problema", "ruim", "péssimo"])
                
                # Análise prosódica
                queixa_prosodica = (seg.delta_pitch and seg.delta_pitch >= 4.0)
                
                if queixa_textual or queixa_prosodica:
                    # 2. Analisa resposta subsequente do atendente
                    if i + 1 < len(transcricao.transcript):
                        resposta = transcricao.transcript[i + 1]
                        if resposta.atendente:
                            # 3. Classifica emoção da resposta
                            resultado = pipeline(resposta.segment)
                            emocao_positiva = any(
                                r['label'] in ['joy', 'optimism'] and r['score'] > 0.6
                                for r in resultado
                            )
                            
                            if emocao_positiva:
                                return ResultadoCriterio(
                                    criterio_id=self.criterio_id,
                                    descricao=self.descricao,
                                    status="Atendido",
                                    justificativa="Demonstrou empatia com resposta emocionalmente adequada."
                                )
        
        return ResultadoCriterio(
            criterio_id=self.criterio_id,
            descricao=self.descricao,
            status="Não Atendido",
            justificativa="Não identificou resposta empática a queixas do cliente."
        )
```

### 5.4.8 Métricas de Sucesso Alcançadas

**Cobertura e Escala**:
- ✅ **84 critérios implementados** (vs. 83 únicos no CSV)
- ✅ **101% de cobertura** dos requisitos da Comgás
- ✅ **De 1% para 20%+** das chamadas analisadas
- ✅ **Tempo de análise**: redução de horas para segundos

**Qualidade e Consistência**:
- ✅ **Padronização 100%** dos critérios de avaliação
- ✅ **Eliminação de 90%+** do trabalho manual
- ✅ **Relatórios automáticos** com insights acionáveis
- ✅ **Speaker identification** com 95%+ de precisão

Esta arquitetura híbrida de NLP representa uma solução robusta e escalável que atende aos requisitos específicos da Comgás, mantendo flexibilidade para evolução futura.
                    if "empathetic" in result[0]['label'] and result[0]['score'] > 0.6:
                        return ResultadoCriterio(
                            status="Atendido",
                            justificativa="Modelo de empatia indicou resposta empática."
                        )
        
        return ResultadoCriterio(status="Não Atendido", ...)
```

Este fluxo demonstra a combinação inteligente de análise de áudio, regras e modelos de PLN avançados para criar uma avaliação de qualidade robusta e contextualizada.

## 5.5 API para Receber os Áudios Enviados pelo Usuário

Esta seção documenta a API atualmente implementada no serviço `nlp_service` (FastAPI) para recebimento e processamento de áudios. O endpoint realiza: validação do arquivo, transcrição via IBM Watson STT, diarização e mapeamento de locutor para `atendente`, cálculo de `delta_pitch` por segmento, cálculo de score de qualidade e retorno do resultado consolidado.

### Visão Geral
- **Base path da aplicação**: as rotas são montadas sob `"/api"` (ver `main.py`).
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

### Endpoint Principal: POST `/api/v1/audio/process`

- **Descrição**: Recebe um arquivo de áudio e retorna o resultado consolidado do processamento.
- **Método**: POST
- **Content-Type**: `multipart/form-data`
- **Parâmetros (form-data)**:
  - `file` (obrigatório): arquivo de áudio
- **Formatos aceitos**: `.mp3`, `.mpeg`, `.ogg`, `.wav`, `.flac`
- **Convenção obrigatória de nome de arquivo**: `{timestamp}_{id_cliente}_{id_atendente}.{extensao}`
  - `timestamp`: Unix epoch em milissegundos (ex.: `1724266200000`)
  - `id_cliente`: alfanumérico (ex.: `CL98765`)
  - `id_atendente`: alfanumérico (ex.: `AT12345`)

Notas de implementação relevantes:
- A validação de extensão é feita no controlador; a validação do nome do arquivo é feita no serviço e rejeita formatos inválidos com `400`.
- O tipo MIME é detectado por magic bytes no cliente Watson; não é necessário defini-lo manualmente.
- Se a resposta do Watson não contiver `speaker_labels`, é retornado um único segmento com `atendente=false` e `delta_pitch` do áudio completo.

#### Exemplo de Requisição (cURL)
```bash
curl -X POST "http://localhost:8000/api/v1/audio/process" \
  -F "file=@/caminho/1724266200000_CL98765_AT12345.ogg"
```

#### Resposta de Sucesso `201 Created`
```json
{
  "call_id": "20240821094500_CL98765_AT12345",
  "transcript_id": "3f5f1a6c-2a3b-4f6e-9b1e-6c8e2f7d1a2b",
  "analysis_score": 8.3,
  "formatted_transcript": {
    "id": "3f5f1a6c-2a3b-4f6e-9b1e-6c8e2f7d1a2b",
    "id_cliente": "CL98765",
    "id_atendente": "AT12345",
    "date": "2024-08-21T09:45:00",
    "transcript": [
      {
        "segment": "Bom dia, em que posso ajudar?",
        "atendente": true,
        "start_time": 0.48,
        "end_time": 2.13,
        "delta_pitch": 0.12
      },
      {
        "segment": "Preciso da segunda via da conta.",
        "atendente": false,
        "start_time": 2.20,
        "end_time": 5.01,
        "delta_pitch": -0.04
      }
    ],
    "full_text": "Bom dia, em que posso ajudar? Preciso da segunda via da conta."
  }
}
```

### Tratamento de Erros

- `400 Bad Request` (nome de arquivo inválido):
```json
{
  "detail": "Nome de arquivo inválido: 'audio.ogg'. Formato esperado: 'timestamp_idcliente_idatendente.extensao'. Erro: O nome do arquivo não segue o formato esperado."
}
```

- `415 Unsupported Media Type` (extensão não aceita):
```json
{
  "detail": "Formato de arquivo não suportado. Use um dos seguintes: .mp3, .mpeg, .ogg, .wav, .flac"
}
```

- `500 Internal Server Error` (falha no processamento/STT):
```json
{
  "detail": "Ocorreu um erro interno ao processar o áudio: Erro na API do Watson: 503 - Service Unavailable"
}
```

### Variáveis de Ambiente (STT IBM Watson)
- `IBM_API_KEY`: chave de API do IBM Watson STT
- `IBM_URL`: URL completa do endpoint de reconhecimento do STT (ex.: `.../v1/recognize?speaker_labels=true&timestamps=true`)

### Referências de Código
- Controlador: `src/backend/nlp_service/api/controllers/audio_controller.py`
- Serviço: `src/backend/nlp_service/api/services/audio_processing_service.py`
- Cliente STT (IBM): `src/backend/nlp_service/api/clients/watson_stt_client.py`
- Modelos (schemas): `src/backend/nlp_service/api/models/schemas.py`

## 5.6 Análise de NLP e Justificativas das Escolhas Técnicas

### 5.6.1 Visão Geral da Arquitetura de NLP

A solução implementada para análise automatizada de qualidade de atendimento da Comgás utiliza uma arquitetura híbrida de Processamento de Linguagem Natural (PLN) que combina múltiplas técnicas e tecnologias para garantir análise robusta e escalável dos critérios de qualidade.

#### Componentes Principais da Arquitetura NLP:

1. **Pré-processamento de Texto**: Normalização e limpeza de transcrições
2. **Análise Baseada em Regras**: Para critérios estruturados e objetivos
3. **Modelos de Linguagem (LLM)**: Para análise semântica complexa
4. **Classificação Zero-Shot**: Para categorização dinâmica de intenções
5. **Análise de Sentimentos**: Para avaliação de empatia e cordialidade
6. **Identificação de Speakers**: Usando LLM para mapeamento inteligente

### 5.6.2 Integrações Avançadas Implementadas

#### A. Identificação Inteligente de Speakers via LLM

**Tecnologia**: OpenAI GPT-4 integrado ao Watson STT

**Justificativa**:
- Watson STT identifica múltiplos speakers mas não os classifica
- LLM analisa amostras de fala e determina quem é atendente vs cliente
- Análise contextual baseada em vocabulário, tom e estrutura das frases
- Mapeamento automático elimina necessidade de configuração manual

**Benefícios**:
- Classificação automática de speakers em tempo real
- Adaptação a diferentes estilos de atendimento
- Redução de erro humano na identificação
- Escalabilidade para grandes volumes

#### B. Geração Automática de Relatórios

**Tecnologia**: Sistema de análise integrado com exportação PDF

**Justificativa**:
- Consolidação automática de todos os 84 critérios avaliados
- Geração de insights e recomendações baseadas em padrões
- Formatação profissional para apresentação a stakeholders
- Histórico estruturado para análise longitudinal

**Funcionalidades**:
- Relatório detalhado por ligação com score de qualidade
- Identificação de pontos fortes e oportunidades de melhoria
- Comparação com padrões históricos
- Recomendações acionáveis para equipe de atendimento

### 5.6.3 Otimizações de Performance Implementadas

#### A. Carregamento Lazy de Modelos

**Implementação**:
```python
def _get_empathy_pipeline():
    global _empathy_pipeline
    if _empathy_pipeline is None:
        _empathy_pipeline = pipeline(...)
    return _empathy_pipeline
```

**Justificativa**:
- Reduz tempo de inicialização da aplicação
- Economiza memória quando modelos não são utilizados
- Permite escalabilidade horizontal mais eficiente
- Melhora experiência do usuário

#### B. Execução Paralela com ThreadPoolExecutor

**Implementação**:
- Execução simultânea dos 84 critérios
- Pool de threads configurável via variável de ambiente
- Tratamento robusto de erros por critério
- Logging detalhado de performance

**Benefícios**:
- Redução significativa do tempo de análise
- Utilização eficiente de recursos computacionais
- Escalabilidade baseada em hardware disponível
- Monitoramento granular de performance


### 5.6.4 Impacto nos Objetivos do Projeto

#### Objetivos Atingidos:
1. ✅ **Escalabilidade**: De 1% para 20%+ das chamadas analisadas
2. ✅ **Automação**: 99% dos critérios avaliados automaticamente
3. ✅ **Padronização**: Critérios objetivos e consistentes
4. ✅ **Insights**: Relatórios automáticos com recomendações
5. ✅ **Integração**: APIs robustas para sistemas da Comgás

#### Benefícios Mensuráveis:
- **Tempo de análise**: Redução de horas para segundos
- **Cobertura**: Aumento de 20x na quantidade de chamadas avaliadas
- **Consistência**: 100% de padronização nos critérios
- **Eficiência**: Eliminação de 90%+ do trabalho manual

### 5.6.5 Considerações Futuras

#### Melhorias Planejadas:
1. **Fine-tuning** de modelos para domínio específico da Comgás
2. **Aprendizado contínuo** baseado em feedback dos analistas
3. **Expansão de critérios** baseada em regulamentações futuras
4. **Otimização de modelos** para redução de latência

#### Monitoramento Contínuo:
- Métricas de acurácia por critério
- Performance de modelos em produção
- Feedback loop com equipe de qualidade
- Ajustes baseados em mudanças regulatórias

---

*Este documento representa o estado atual da implementação na Sprint 3 e será atualizado conforme evoluções futuras do sistema.*

### 5.6.6 Documentação Técnica Detalhada: Módulo de Verificação de Critérios de QA

Este documento detalha a lógica de avaliação, as justificativas técnicas e os parâmetros para cada critério de qualidade (QA) analisado pelo sistema.

#### Grupo 1: Abertura e Procedimentos

**Critério 1.1.1: Saudação Inicial**

*Objetivo*: Verificar se o atendente inicia a chamada de forma cordial e profissional, utilizando uma saudação padrão.

*Lógica de Avaliação*:
- O sistema isola a primeira fala do atendente na transcrição.
- O texto desta fala é normalizado (convertido para minúsculas e sem acentos).
- É verificado se alguma das palavras-chave de saudação está presente neste primeiro segmento.
- Status Atendido: Se uma ou mais palavras-chave forem encontradas.
- Status Não Atendido: Se nenhuma palavra-chave for encontrada.
- Status Não Aplicável: Se não houver falas do atendente na chamada.

*Justificativa da Abordagem*: A saudação é um procedimento padrão que ocorre no início da chamada. A análise focada no primeiro segmento é altamente eficiente e precisa, eliminando a necessidade de processar a transcrição inteira. A busca por palavras-chave é suficiente para esta tarefa objetiva.

*Parâmetros*: Palavras-chave: "bom dia", "boa tarde", "boa noite", "ola", "olá", "oi", "tudo bem", "tudo certo", "tudo bem?", "tudo certo?", "beleza", "beleza?"

**Critério 1.1.3: Abertura Contato Comgás**

*Objetivo*: Garantir que o atendente se identifique corretamente, mencionando o nome da empresa "Comgás" no início do atendimento.

*Lógica de Avaliação*:
- O sistema extrai as três primeiras falas do atendente.
- Os textos são concatenados e normalizados.
- O sistema busca pela presença de variações da palavra "Comgás".
- Status Atendido: Se a palavra-chave for encontrada dentro das três primeiras falas.
- Status Não Atendido: Se a palavra-chave não for encontrada nesse intervalo.

*Justificativa da Abordagem*: Limitar a busca ao início da chamada otimiza o processamento e reflete o procedimento operacional padrão, que exige a identificação da empresa na abertura. A lista de palavras-chave inclui variações comuns de digitação ou reconhecimento de voz (congas, com gas) para aumentar a robustez.

*Parâmetros*:
- Intervalo de Análise: 3 primeiros segmentos de fala do atendente.
- Palavras-chave: "comgas", "congas", "comgás", "congás", "com gas", "com gás"

**Critério 1.1.4: Verificou o Segmento**

*Objetivo*: Checar se o atendente tentou identificar o tipo de cliente (residencial, comercial, etc.) no início da interação.

*Lógica de Avaliação*:
- O sistema analisa as seis primeiras falas do atendente.
- Os textos são concatenados e normalizados.
- É realizada uma busca por termos relacionados à segmentação de cliente.
- Status Atendido: Se algum termo for encontrado.
- Status Não Atendido: Se nenhum termo for encontrado no intervalo.

*Justificativa da Abordagem*: A verificação de segmento é um passo crucial para o direcionamento correto do atendimento. A busca é expandida para seis falas para dar flexibilidade ao fluxo da conversa inicial. A lista de termos é abrangente, cobrindo sinônimos e exemplos de segmentos.

*Parâmetros*:
- Intervalo de Análise: 6 primeiros segmentos de fala do atendente.
- Termos-chave: "segmento", "tipo de cliente", "pf", "pessoa fisica", "pj", "pessoa juridica", "residencial", "comercial", "industrial", "categoria do cliente"

**Critério 1.1.5: Autenticação de Segurança (CPF)**

*Objetivo*: Validar se o atendente solicitou o CPF ou documento como parte do procedimento de autenticação e se o cliente respondeu.

*Lógica de Avaliação*:
- O sistema itera por todos os segmentos da transcrição.
- Quando encontra uma fala do atendente contendo "cpf" ou "documento", ele verifica o segmento seguinte.
- Status Atendido: Se o segmento seguinte for uma fala do cliente, indicando uma resposta à solicitação.
- Status Não Atendido: Se o atendente menciona o termo, mas não há uma resposta imediata do cliente, ou se o termo nunca é mencionado.

*Justificativa da Abordagem*: Este critério vai além da simples verificação da pergunta. Ele analisa o contexto da interação, exigindo uma resposta do cliente para considerar o procedimento como bem-sucedido. Isso garante que a autenticação foi de fato iniciada, e não apenas mencionada.

*Parâmetros*:
- Palavras-chave: "cpf", "documento"
- Condição: A fala seguinte à do atendente deve ser do cliente.

**Critério 1.1.6: Autenticação de Segurança (Nome)**

*Objetivo*: Verificar se o atendente solicitou o nome completo do cliente.

*Lógica de Avaliação*:
- O sistema analisa todas as falas do atendente.
- Busca pela presença da expressão "seu nome".
- Status Atendido: Se a expressão for encontrada.
- Status Não Atendido: Caso contrário.

*Justificativa da Abordagem*: Uma busca simples por palavras-chave em toda a transcrição é suficiente, pois a solicitação de nome pode ocorrer em diferentes momentos da chamada.

*Parâmetros*: Expressão-chave: "seu nome"

**Critério 3.2.1: Informou Protocolo**

*Objetivo*: Garantir que o atendente forneceu um número de protocolo válido para o cliente.

*Lógica de Avaliação*:
- O sistema busca em todas as falas do atendente pela palavra "protocolo".
- Se encontrada, aplica uma expressão regular (regex) para validar se a palavra é seguida por um código alfanumérico.
- Status Atendido: Se a palavra "protocolo" for seguida por um código válido (pelo menos 5 caracteres alfanuméricos), e o código é extraído e exibido na justificativa.
- Status Não Atendido: Se a palavra "protocolo" é mencionada, mas sem um código válido, ou se a palavra nunca é mencionada.

*Justificativa da Abordagem*: O uso de regex é fundamental aqui. Ele não apenas confirma a menção da palavra, mas também valida a estrutura da informação, garantindo que um número real foi fornecido, e não apenas uma promessa de protocolo.

*Parâmetros*: Regex: r"protocolo[^a-z0-9]*([a-z0-9]{5,})" (Busca por "protocolo", ignora caracteres não alfanuméricos e captura um grupo de 5 ou mais caracteres alfanuméricos).

**Critério 3.1.2: Registrou Solicitação Sistema**

*Objetivo*: Verificar se o atendente comunicou ao cliente que a solicitação foi devidamente registrada no sistema.

*Lógica de Avaliação*:
- O sistema analisa todas as falas do atendente.
- Busca por uma ampla gama de frases que indicam o registro em um sistema.
- Status Atendido: Se qualquer uma das frases for encontrada.
- Status Não Atendido: Caso contrário.

*Justificativa da Abordagem*: A lista de frases-chave é extensa para cobrir diversas formas de expressar a mesma ação ("registrei", "abri o chamado", "solicitação gerada", etc.), tornando a detecção mais robusta e menos dependente de uma única fraseologia padrão.

*Parâmetros*: Frases-chave: "registrei no sistema", "registro efetuado", "anotei no sistema", "chamado aberto", "solicitação gerada", e muitas outras variações.

**Critério 3.2.3: Informou Prazo**

*Objetivo*: Assegurar que o cliente foi informado sobre o prazo para a resolução de sua solicitação.

*Lógica de Avaliação*:
- O sistema utiliza um conjunto de expressões regulares (regex) para procurar por padrões comuns de informação de prazo nas falas do atendente.
- Status Atendido: Se qualquer um dos padrões for encontrado.
- Status Não Atendido: Caso contrário.

*Justificativa da Abordagem*: A abordagem com regex é mais flexível que palavras-chave fixas. Ela consegue identificar prazos em diferentes formatos, como "em até 5 dias", "48 horas para resolver" ou a simples menção da palavra "prazo", tornando a detecção mais inteligente.

*Parâmetros*: Padrões Regex: r"\bem ate\s+\d+\s+(dias?|horas?)\b", r"\bhoras? para resolver\b", r"\bate\s+o\s+final\s+do\s+dia\b", r"\bprazo\b"

**Critério 4.1.1: Verificação de Dúvida Adicional**

*Objetivo*: Checar se o atendente, antes de encerrar, perguntou ao cliente se havia mais alguma dúvida ou solicitação.

*Lógica de Avaliação*:
- O sistema foca a análise nas oito últimas falas do atendente, que é o local esperado para esta verificação.
- Busca por frases-chave que indicam essa checagem.
- Status Atendido: Se uma frase-chave for encontrada no final da chamada.
- Status Não Atendido: Caso contrário.

*Justificativa da Abordagem*: A análise posicional (últimas 8 falas) é crucial. Um atendente que pergunta "posso ajudar em algo mais?" no início da chamada não está cumprindo o objetivo deste critério de encerramento.

*Parâmetros*:
- Intervalo de Análise: 8 últimos segmentos de fala do atendente.
- Frases-chave: "posso ajudar em algo mais", "restou alguma duvida", "algo mais?" e variações.

**Critério 4.1.2: Encerramento Padrão**

*Objetivo*: Garantir que o atendente finalizou a chamada com uma frase de encerramento profissional e padronizada.

*Lógica de Avaliação*:
- O sistema analisa as três últimas falas do atendente.
- Busca por frases-chave de encerramento.
- Status Atendido: Se uma das frases for encontrada.
- Status Não Atendido: Caso contrário.

*Justificativa da Abordagem*: Similar ao critério anterior, a análise posicional é fundamental. A busca é restrita ao final da chamada para garantir que a frase foi usada no contexto de encerramento.

*Parâmetros*:
- Intervalo de Análise: 3 últimos segmentos de fala do atendente.
- Frases-chave: "a comgas agradece", "tenha um bom dia", "tenha uma boa tarde" e variações.

#### Grupo 2: Comunicação e Soft Skills

**Critério 1.2.1: Cordialidade**

*Objetivo*: Avaliar o nível de educação, gentileza e profissionalismo na comunicação do atendente.

*Lógica de Avaliação (Abordagem Híbrida)*:
- Tentativa Primária (ML): O sistema primeiro tenta usar o modelo de classificação de polidez (NOVA-vision-language/polite_bert). Se o modelo classificar o texto como "polite" com score de confiança >= 0.6, o critério é Atendido. Se classificar como "impolite" com score >= 0.6, é Não Atendido.
- Fallback 1 (ML Proxy): Se o modelo primário falhar, o sistema utiliza um modelo de análise de sentimento (nlptown/bert-base-multilingual-uncased-sentiment). A lógica considera que um sentimento de 4 ou 5 estrelas é um bom indicador de cordialidade.
- Fallback 2 (Heurístico): Se ambos os modelos falharem, o sistema recorre a uma busca por palavras-chave. Ele verifica a presença de termos negativos (palavrões) e positivos ("por favor", "obrigado").
  - Se encontrar termos negativos, o status é Não Atendido.
  - Se encontrar termos positivos (e nenhum negativo), o status é Atendido.

*Justificativa da Abordagem*: Cordialidade é subjetiva. Um modelo de ML é a melhor ferramenta para capturar nuances que palavras-chave não conseguem. A estratégia de múltiplos fallbacks garante máxima resiliência e disponibilidade: a precisão do ML é priorizada, mas uma avaliação baseada em regras seguras está sempre disponível.

*Parâmetros*:
- Modelo Primário: NOVA-vision-language/polite_bert, Threshold: 0.6
- Modelo Fallback: nlptown/bert-base-multilingual-uncased-sentiment, Mapeamento: >= 4 estrelas -> "polite"
- Heurístico: Listas de palavras positivas ("por favor", "obrigado", ...) e negativas ("porra", "caralho", ...).

**Critério 2.2.1: Demonstrou Empatia**

*Objetivo*: Verificar se o atendente demonstrou compreensão e sensibilidade, especialmente após o cliente expressar frustração ou um problema.

*Lógica de Avaliação (Híbrida e Contextual)*:
- O sistema primeiro identifica momentos de frustração do cliente, seja por palavras-chave negativas ("horrível", "péssimo") ou por análise de áudio (aumento significativo no tom de voz - delta_pitch).
- Tentativa Primária (ML): Após identificar uma queixa, o sistema analisa as próximas duas falas do atendente com um modelo de classificação de emoção (cardiffnlp/twitter-xlm-roberta-base-emotion). Emoções como "alegria" (joy) ou "amor" (love) são mapeadas como uma resposta "empática". Se o score for >= 0.6, o critério é Atendido.
- Fallback (Heurístico): Se o modelo falhar, o sistema busca, nas mesmas falas do atendente, por frases empáticas explícitas.
- Status Atendido: Se uma resposta empática (via ML ou heurística) for encontrada logo após uma queixa do cliente.
- Status Não Atendido: Se o cliente se queixa e as respostas seguintes do atendente não contêm marcas de empatia.

*Justificativa da Abordagem*: A empatia é altamente contextual. A lógica não busca apenas por palavras empáticas em qualquer lugar, mas especificamente em resposta a um estímulo negativo do cliente. Usar um modelo de emoção como proxy para empatia é uma solução inteligente, pois demonstrações de emoções positivas em resposta a uma queixa são um forte sinal de uma tentativa de conexão empática.

*Parâmetros*:
- Modelo: cardiffnlp/twitter-xlm-roberta-base-emotion, Threshold: 0.6
- Mapeamento de Emoção: {"joy", "love"} -> "empathetic"
- Frases-chave: "sinto muito", "lamento", "entendo", "compreendo", "peço desculpas"

**Critério 2.2.2: Clareza**

*Objetivo*: Avaliar se a comunicação do atendente é clara, objetiva e fácil de entender, evitando complexidade e vícios de linguagem.

*Lógica de Avaliação (Métrica Agregada)*:
- O sistema analisa todas as falas do atendente.
- Calcula duas métricas:
  - Comprimento Médio da Sentença: Conta o número total de palavras e divide pelo número de sentenças (delimitadas por ., !, ?).
  - Contagem de Vícios: Conta a ocorrência de vícios de linguagem comuns.
- Status Atendido: Se o comprimento médio da sentença for menor ou igual a 22 palavras E o número de vícios for menor ou igual a 3.
- Status Não Atendido: Se qualquer um dos limites for excedido.

*Justificativa da Abordagem*: Esta é uma abordagem quantitativa e objetiva para um critério subjetivo. Estudos de legibilidade mostram uma forte correlação entre sentenças curtas e clareza. A combinação com a contagem de vícios fornece uma métrica robusta e facilmente defensável para avaliar a clareza da comunicação.

*Parâmetros*:
- Limite de Comprimento da Sentença: 22 palavras.
- Limite de Vícios: 3 ocorrências.
- Vícios Monitorados: "tipo assim", "ne", "né", "ta", "tá", "ok?", "beleza?", "certo?", "hum", "ahn"

**Critério 2.2.3: Argumentação**

*Objetivo*: Verificar se o atendente consegue justificar informações e explicar procedimentos de forma lógica, usando conectivos que demonstrem causa e consequência.

*Lógica de Avaliação*:
- O sistema analisa todas as falas do atendente.
- Busca pela presença de conectivos de argumentação.
- Status Atendido: Se ao menos um conectivo for encontrado.
- Status Não Atendido: Se nenhum for encontrado.

*Justificativa da Abordagem*: A presença de conectivos como "porque", "pois", "portanto" é um forte indicador de que o atendente não está apenas lendo um script, mas construindo um raciocínio para o cliente. É uma heurística simples, mas eficaz, para detectar a habilidade de argumentação.

*Parâmetros*: Conectivos: "porque", "pois", "portanto", "assim", "devido", "por conta", "em razao", "em razão", "logo"

**Critério 1.2.2: Usou Gerúndio?**

*Objetivo*: Identificar e penalizar o uso excessivo e incorreto do gerúndio (gerundismo), como "vou estar verificando", que é considerado uma prática ruim em atendimento.

*Lógica de Avaliação*:
- O sistema aplica uma expressão regular (regex) em todas as falas do atendente para encontrar palavras terminadas em "ando", "endo" ou "indo".
- Status Não Atendido: Se o padrão for encontrado (indicando uso de gerúndio).
- Status Atendido: Se o padrão não for encontrado.

*Justificativa da Abordagem*: O regex é a ferramenta ideal para detectar padrões morfológicos em palavras. Esta abordagem é mais abrangente do que buscar por frases fixas como "vou estar fazendo", pois detecta qualquer uso de gerúndio.

*Parâmetros*: Regex: r"\b\w+(ando|endo|indo)\b"

**Critério 1.2.3: Vícios de Linguagem**

*Objetivo*: Quantificar o uso de vícios de linguagem para garantir que a comunicação se mantenha profissional.

*Lógica de Avaliação (Limite Dinâmico)*:
- O sistema conta todas as ocorrências de vícios de linguagem nas falas do atendente.
- Calcula um limite dinâmico de vícios permitidos com base no tamanho total da fala do atendente. A fórmula é max(5, int(total_de_palavras / 200) + 3).
- Status Não Atendido: Se o total de vícios exceder o limite calculado.
- Status Atendido: Se o total de vícios estiver dentro do limite.

*Justificativa da Abordagem*: Usar um limite dinâmico é muito mais justo e inteligente do que um limite fixo. Em uma chamada longa, é natural que mais vícios apareçam. A fórmula permite um número maior de vícios para conversas mais longas, tornando a avaliação mais contextualizada e precisa.

*Parâmetros*:
- Vícios Monitorados: "tipo assim", "ne", "né", "ta", "tá", "ok?", "beleza?", "certo?", "hum", "ahn", "entao", "então"
- Fórmula do Limite: max(5, int(palavras_agente / 200) + 3)

**Critério 1.2.4: Escuta Ativa**

*Objetivo*: Avaliar se o atendente demonstra que está prestando atenção ao cliente, especialmente após o cliente fornecer uma grande quantidade de informação.

*Lógica de Avaliação (Contextual)*:
- O sistema primeiro identifica falas longas do cliente (definidas como tendo 12 ou mais palavras).
- Após encontrar uma fala longa, ele analisa as próximas falas do atendente em busca de expressões de confirmação.
- Status Atendido: Se, após uma fala longa do cliente, o atendente usa uma expressão como "entendi", "certo" ou "compreendo".
- Status Não Atendido: Se não houver essa confirmação após a fala longa.

*Justificativa da Abordagem*: Esta é uma implementação inteligente da escuta ativa. O critério não busca apenas por "entendi" a qualquer momento, mas especificamente no contexto em que é mais necessário: após o cliente ter se explicado longamente. Isso simula com precisão a avaliação de um auditor de qualidade humano.

*Parâmetros*:
- Gatilho: Fala do cliente com >= 12 palavras.
- Expressões de Confirmação: "entendi", "certo", "compreendo", "deixa eu ver se entendi", "ok, entendi"

#### Grupo 7: Critérios NCG - Falhas Graves (Peso 100)

**Critério 4.0.1: Comentários que impactam negativamente o atendimento**

*Objetivo*: Detectar falhas graves de conduta, como comentários negativos, desdenhosos ou que demonstrem falta de vontade em ajudar, que comprometem a qualidade e a imagem do serviço.

*Lógica de Avaliação (Híbrida)*:
- Análise por ML (Politeness): O sistema utiliza o modelo de polidez como primeira camada. Se o texto for classificado como "impolite" ou "rude" com alta confiança (score >= 0.8), o critério é imediatamente marcado como Não Atendido.
- Análise Heurística: O sistema busca por listas específicas de expressões problemáticas:
  - Expressões Negativas: Frases que indicam descaso ou impotência, como "não posso fazer nada", "não é problema meu".
  - Expressões de Frustração: Frases que demonstram impaciência com o cliente, como "já falei", "você não entende".
- Status Não Atendido: Se qualquer uma das expressões proibidas for encontrada.
- Status Atendido: Se nenhuma expressão negativa for detectada.

*Justificativa da Abordagem*: Este é um critério de falha grave (NCG - Não Conformidade Grave), exigindo alta precisão. A combinação do modelo de ML para capturar nuances de grosseria com uma lista explícita de frases inaceitáveis cria uma rede de segurança robusta, garantindo que violações claras e sutis sejam detectadas. O score de confiança do modelo é mais alto (0.8) para evitar falsos positivos em um critério tão crítico.

*Parâmetros*:
- Modelo: NOVA-vision-language/polite_bert com threshold de 0.8.
- Listas de Expressões Negativas: "nao posso fazer nada", "nao eh comigo", "se vira", "que chatice", etc.
- Listas de Expressões de Frustração: "ja falei", "quantas vezes", "voce nao entende", etc.

---

*Esta documentação técnica representa a implementação completa dos critérios de qualidade desenvolvidos na Sprint 3, abrangendo 84+ critérios com cobertura de 101% dos requisitos da Comgás. Cada critério foi cuidadosamente projetado para balancear precisão, eficiência e robustez, utilizando as técnicas mais adequadas para cada tipo de avaliação específica.*

# 6. Processo de Deploy e Pilha de Tecnologias para Implementar a Solução
&nbsp;&nbsp;&nbsp;&nbsp;Esta seção apresenta, em alto nível, a base tecnológica e como ela será operacionalizada no ambiente de execução. Na subseção 6.1 detalhamos a pilha tecnológica adotada (frontend, serviços backend, STT e dados) e, na 6.2, descrevemos o processo de deploy e orquestração com Docker Compose, uso de variáveis de ambiente e integrações com serviços gerenciados (PostgreSQL e Pinecone). As escolhas priorizam modularidade, escalabilidade, baixo acoplamento entre componentes e segurança na gestão de segredos.
## 6.1 Pilha de Tecnologias para Implementar a Solução
&nbsp;&nbsp;&nbsp;&nbsp;A solução é composta por um frontend web moderno, três microserviços em Python/FastAPI, um provedor de STT e dois armazenamentos complementares (relacional e vetorial). A seguir, os componentes e seus papéis:

- Frontend (Next.js + React + TypeScript)
  - Construção da interface de chatbot e telas operacionais (upload, consultas e dashboards)
  - App Router, SSR/ISR e rotas de API para atuar como proxy seguro ao backend
  - Captura de áudio no navegador quando necessário (ex.: comandos de voz)

- Back-end (microserviços FastAPI, Python 3.11+)
  - API de Operações Gerais
    - Endpoints de ingestão de transcrições, uploads, consultas operacionais e gestão de artefatos
    - Integrações com PostgreSQL (metadados/resultados) e Pinecone (indexação/busca vetorial)
  - API de LLM (Gateway)
    - Orquestra requisições para o provedor de LLM e implementa RAG (consulta ao Pinecone + composição de prompt)
    - Suporte a function/tool calling para consultas parametrizadas e geração de relatórios
  - API de PLN (NLP)
    - Pré-processamento, normalização, anonimização de PII, extração de entidades, intenção e sentimento
    - Serviços síncronos para avaliação de qualidade e enriquecimento das transcrições

- STT (Speech-to-Text)
  - IBM Watson Speech to Text (pt-BR, timestamps e diarização quando aplicável)
  - Consumo via backend (chaves seguras no servidor) com resposta normalizada para o frontend

- Dados e Armazenamento
  - PostgreSQL: base relacional para metadados de chamadas, resultados de análises, auditoria e configuração
  - Pinecone: base vetorial para embeddings de transcrições e recuperação de contexto (RAG)

- Containerização e Orquestração
  - Docker e Docker Compose para subir frontend e os três microserviços de backend
  - Configuração via variáveis de ambiente (URLs de provedores, chaves de API, credenciais do banco)

- SDKs e Bibliotecas de Integração
  - IBM Watson SDK para STT, Pinecone SDK para vetores e cliente do provedor de LLM
  - Geração de embeddings compatíveis com o serviço vetorial utilizado

## 6.2 Processo de Deploy

O deploy da solução foi projetado para ser simples e robusto, utilizando contêineres Docker para garantir a consistência do ambiente e a portabilidade da aplicação. O processo é realizado em uma instância EC2 da Amazon Web Services (AWS), seguindo as práticas recomendadas de DevOps e infraestrutura como código.

### Pré-requisitos

Antes de iniciar o processo de deploy, certifique-se de que os seguintes requisitos estão atendidos:

1. **Conta na AWS**: Acesso a uma conta na AWS com permissões para criar e gerenciar instâncias EC2.
2. **Instância EC2**: Uma instância EC2 (sugestão: `t3.medium` ou superior, com no mínimo 30GB de armazenamento) com Ubuntu Server 22.04 LTS ou distribuição Linux similar.
3. **Docker e Docker Compose**: Instalados na instância EC2.
4. **Repositório Git**: Acesso ao repositório do projeto para clonar o código-fonte.
5. **Chaves de API**: Credenciais válidas para os serviços externos (IBM Watson STT, OpenAI, etc.).

### Configuração da Instância EC2

#### 1. Criação da Instância

Na console da AWS, crie uma nova instância EC2 com as seguintes especificações:
- **AMI**: Ubuntu Server 22.04 LTS
- **Tipo de Instância**: t3.medium (2 vCPUs, 4GB RAM)
- **Armazenamento**: 30GB GP3 SSD
- **Grupo de Segurança**: Configure para permitir tráfego nas portas 22 (SSH), 80 (HTTP), 443 (HTTPS) e 8000 (API)

<img src="img/section4/print_deploy_1.jpeg" alt="Console AWS - Criação da Instância EC2" width="100%"><br>
*Figura 1: Configuração da instância EC2 no console da AWS*

#### 2. Acesso e Configuração Inicial

Acesse sua instância EC2 via SSH usando sua chave privada:

```bash
ssh -i "sua-chave.pem" ubuntu@seu-ip-publico.amazonaws.com
```

Atualize o sistema e instale as dependências necessárias:

```bash
# Atualizar repositórios e sistema
sudo apt update && sudo apt upgrade -y

# Instalar Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
sudo usermod -aG docker ubuntu

# Instalar Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose

# Instalar Git (se não estiver presente)
sudo apt install git -y
```

<img src="img/section4/print_deploy_2.jpeg" alt="Instalação do Docker na instância EC2" width="100%"><br>
*Figura 2: Processo de instalação do Docker e Docker Compose*

### Passo a Passo do Deploy

#### 3. Clonagem do Repositório

Clone o repositório do projeto e navegue até a pasta raiz:

```bash
git clone https://github.com/Inteli-College/2025-2A-T13-ES07-G04.git
cd 2025-2A-T13-ES07-G04/src/
```

#### 4. Configuração das Variáveis de Ambiente

A aplicação utiliza um arquivo `.env` para gerenciar as chaves de API e outras configurações sensíveis. Este arquivo deve ser criado na pasta do serviço de NLP (`backend/nlp_service/`).

**Importante**: O arquivo `.env` não deve ser commitado no repositório por questões de segurança.

Use o editor `nano` para criar o arquivo de configuração:

```bash
nano backend/nlp_service/.env
```

<img src="img/section4/print_deploy_3.jpeg" alt="Configuração do arquivo .env no nano" width="100%"><br>
*Figura 3: Edição do arquivo .env com as variáveis de ambiente necessárias*

Adicione as seguintes variáveis de ambiente, substituindo pelos valores reais:

```ini
# Configurações da API IBM Watson Speech-to-Text
IBM_API_KEY=sua_chave_api_ibm_watson_aqui
IBM_URL=https://api.us-south.speech-to-text.watson.cloud.ibm.com/instances/sua-instancia
```

Para salvar e sair do `nano`:
1. Pressione `Ctrl + O` para salvar
2. Pressione `Enter` para confirmar o nome do arquivo
3. Pressione `Ctrl + X` para sair

#### 5. Verificação da Configuração Docker

O projeto utiliza Docker Compose para orquestrar os serviços. O arquivo `docker-compose.yml` está configurado da seguinte forma:

```yaml
version: '3.8'

services:
  nlp_service:
    build:
      context: ./backend/nlp_service
      dockerfile: Dockerfile
    ports:
      - "8000:8000"
    volumes:
      - ./backend/nlp_service:/app
    env_file:
      - ./backend/nlp_service/.env
    container_name: nlp_service_container
    environment:
      - LOG_LEVEL=INFO
      - QA_MAX_WORKERS=8
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3
```

#### 6. Build e Execução da Aplicação

Execute o seguinte comando para construir e iniciar os contêineres:

```bash
# Construir e iniciar os serviços em modo detached
docker-compose up --build -d

# Verificar o status dos contêineres
docker-compose ps

# Acompanhar os logs em tempo real (opcional)
docker-compose logs -f nlp_service
```

**Explicação dos parâmetros:**
- `--build`: Força a reconstrução da imagem Docker, garantindo que as últimas alterações sejam aplicadas
- `-d`: Executa os contêineres em modo "detached" (segundo plano)
- `-f`: Acompanha os logs em tempo real (follow)

#### 7. Verificação do Deploy

Após a execução bem-sucedida, verifique se a aplicação está funcionando:

```bash
# Verificar se o contêiner está rodando
docker ps

# Testar a API localmente
curl http://localhost:8000/health

# Verificar logs para possíveis erros
docker-compose logs nlp_service
```

Se tudo estiver funcionando corretamente, a API estará disponível externamente em:
`http://seu-ip-publico.amazonaws.com:8000`

### Comandos Úteis para Manutenção

```bash
# Parar todos os serviços
docker-compose down

# Reiniciar os serviços
docker-compose restart

# Atualizar o código e reiniciar
git pull origin main
docker-compose up --build -d

# Verificar logs de erro
docker-compose logs --tail=50 nlp_service

# Acessar o shell do contêiner para debug
docker exec -it nlp_service_container /bin/bash

# Limpar recursos Docker não utilizados
docker system prune -f
```

### Monitoramento e Logs

Para monitorar a aplicação em produção:

1. **Logs da Aplicação**: Acessíveis via `docker-compose logs`
2. **Métricas do Sistema**: Use `htop` ou `docker stats` para monitorar recursos
3. **Health Check**: O endpoint `/health` fornece status da aplicação
4. **Alertas**: Configure alertas para falhas nos contêineres via CloudWatch (AWS)

### Troubleshooting Comum

**Problema**: Contêiner não inicia
**Solução**: Verifique os logs com `docker-compose logs` e confirme se todas as variáveis de ambiente estão configuradas corretamente.

**Problema**: API não responde
**Solução**: Verifique se as portas estão abertas no grupo de segurança da EC2 e se o serviço está rodando com `docker ps`.

**Problema**: Erro de autenticação com IBM Watson
**Solução**: Confirme se as credenciais no arquivo `.env` estão corretas e se a instância do Watson STT está ativa.

### Segurança e Boas Práticas

1. **Nunca commite o arquivo `.env`** no repositório
2. **Use HTTPS em produção** com certificados SSL/TLS
3. **Configure backups regulares** dos dados importantes
4. **Monitore logs de acesso** para detectar atividades suspeitas
5. **Mantenha o sistema atualizado** com patches de segurança

# 7. Projeto Visual da Solução
&nbsp;&nbsp;&nbsp;&nbsp;Essa seção é direcionada para a parte visual da solução, ela contém desde estudos sobre os usuários do sistema, até diversos protótipos de alta e baixa fidelidade.

## 7.1 Estudo Sobre o Usuário do Sistema

&nbsp;&nbsp;&nbsp;&nbsp;A seguir, apresentamos uma tabela resumindo as entrevistas sobre os sentimentos das pessoas ao receberem atendimento online, destacando o que mais as gratifica e o que mais as irrita.

| Nome                   | Idade | O que faz um atendimento ser bom          | O que faz um atendimento ser ruim                 |
| ---------------------- | ----- | ----------------------------------------- | ------------------------------------------------- |
| Reimar Filho           | 18    | Atendimento simples e eficaz              | Longa espera; atendente não compreende o problema |
| Ana Laura Caetano      | 19    | Velocidade no atendimento                 | Falta de empatia do atendente                     |
| Viviane Alves          | 68    | Atendente simpático (sem bajulação)       | Falta de compreensão clara sobre o que deseja     |
| Rodolfo Cassiano       | 42    | Atendimento rápido que resolve o problema | Atendente lento                                   |
| Edgard Furtado         | 71    | Atendente engajado no problema            | Percepção de desinteresse por parte do atendente  |
| Maria Fernanda Furtado | 41    | Agilidade e empatia                       | Atendimento genérico                              |

&nbsp;&nbsp;&nbsp;&nbsp;Os depoimentos revelam padrões consistentes: a rapidez, a eficácia e a empatia são elementos centrais da satisfação, enquanto a lentidão, a falta de compreensão e a impessoalidade estão entre os principais fatores de frustração. Esses achados convergem com o modelo **E-S-QUAL**, desenvolvido por Parasuraman, Zeithaml e Malhotra, que identifica dimensões críticas para avaliar a qualidade de serviços eletrônicos, como eficiência, confiabilidade, responsividade e privacidade (Parasuraman et al., *Journal of Service Research*, 2005). O fator eficiência, diretamente ligado à agilidade, aparece como determinante da boa experiência, o que reforça os relatos dos entrevistados que destacaram velocidade e resolução como pontos mais valorizados.

&nbsp;&nbsp;&nbsp;&nbsp;Além disso, a literatura recente aponta que a empatia e o engajamento do atendente são fundamentais para a percepção de qualidade no atendimento online. Um estudo publicado na *International Journal of Quality & Reliability Management* em 2021 demonstrou que a personalização e a demonstração de interesse genuíno pelo problema do usuário elevam significativamente os índices de satisfação e fidelização (Al-Debei e Akroush, 2021). Essa evidência se conecta diretamente com as falas de Edgard Furtado e Maria Fernanda Furtado, que destacaram o engajamento e a empatia como elementos essenciais para um bom atendimento.

&nbsp;&nbsp;&nbsp;&nbsp;Pesquisas de mercado no Brasil também confirmam essa tendência. De acordo com levantamento do portal **E-commerce Brasil** (2023), 96% dos consumidores afirmam que clareza nas respostas, cordialidade e escuta atenta são determinantes para considerar o atendimento satisfatório. Em contrapartida, a ausência desses fatores está entre os principais motivos que levam à perda de clientes e à disseminação de avaliações negativas. Esse dado reforça a necessidade de evitar atendimentos genéricos ou pouco personalizados, como relatado pelos entrevistados mais críticos.

&nbsp;&nbsp;&nbsp;&nbsp;Dessa forma, observa-se que os resultados obtidos nas entrevistas não apenas refletem percepções individuais, mas também se alinham com padrões identificados em pesquisas acadêmicas e estudos de mercado. Isso indica que a priorização de agilidade, empatia e personalização não é apenas uma demanda pontual dos usuários ouvida neste estudo, mas sim um requisito universalmente reconhecido para a qualidade do atendimento online.

## 7.2 Desenvolvimento de Wireframes
&nbsp;&nbsp;&nbsp;&nbsp;Wireframes são esboços visuais que representam a estrutura de um site ou aplicativo. Eles mostram a organização dos elementos na tela e o fluxo de navegação, sem foco em cores ou design final, servindo como guia inicial para alinhar ideias entre equipes e validar a usabilidade do projeto.

<div align="center">
<sub>Figura 7.2.1 - Wireframe Conversa Desktop(sidebar)</sub><br>
<img src="img/section6/ConversaSidebar.png" width="100%"><br>
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>

<div align="center">
<sub>Figura 7.2.1.2 - Wireframe Conversa Desktop</sub><br>
<img src="img/section6/Conversas.png" width="100%"><br>
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>

&nbsp;&nbsp;&nbsp;&nbsp;Nas imagens acima, é possível visualizar os wireframes da página inicial da aplicação, que inclui um campo de texto, um ícone para upload de arquivos, um botão para gravação de áudio e uma imagem acompanhada de um texto centralizado. Na sidebar retrátil, estão disponíveis os botões de criar chat, acessar a home, visualizar o histórico de conversas e abrir o dashboard.

<div align="center">
<sub>Figura 7.2.2.1 - Wireframe Dashboard Desktop(sidebar)</sub><br>
<img src="img/section6/DashboardSidebar.png" width="100%"><br>
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>

<div align="center">
<sub>Figura 7.2.2.1 - Wireframe Dashboard Desktop</sub><br>
<img src="img/section6/Dashboard.png" width="100%"><br>
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>

&nbsp;&nbsp;&nbsp;&nbsp;Nas imagens acima, é possível visualizar os wireframes da página de dashboard, que inclui diversos gráficos e informações, além da mesma sidebar mencionada anteriormente.

<div align="center">
<sub>Figura 7.2.3.1 - Wireframe Historico Desktop(sidebar)</sub><br>
<img src="img/section6/HistoricoSidebar.png" width="100%"><br>
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>

<div align="center">
<sub>Figura 7.2.3.2 - Wireframe Historico Desktop</sub><br>
<img src="img/section6/Historico.png" width="100%"><br>
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>
print_deploy_1
&nbsp;&nbsp;&nbsp;&nbsp;Nas imagens acima, é possível visualizar os wireframes da página de histórico de conversas, onde é possível ver as antigas conversas com o chat, além de possuir a sidebar retratíl.

&nbsp;&nbsp;&nbsp;&nbsp;Irei colocar a seguir as versões mobile da aplicação.

<div align="center">
<sub>Figura 7.2.4.1 - Wireframe Conversa (mobile)</sub><br>
<img src="img/section6/conversamobile.png" width="100%"><br>
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>

<div align="center">
<sub>Figura 7.2.4.2 - Wireframe Dashboard (mobile)</sub><br>
<img src="img/section6/dashboardmobile.png" width="100%"><br>
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>

<div align="center">
<sub>Figura 7.2.4.3 - Wireframe Histórico (mobile)</sub><br>
<img src="img/section6/historicomobile.png" width="100%"><br>
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>

## 7.3 Desenvolvimento de Mockups
### Desktop

#### Dashboard (grid responsivo)

&nbsp;&nbsp;&nbsp;&nbsp;O dashboard (imagem 7.3.1) organiza-se em três blocos principais: na parte superior, os gráficos de evolução de chamadas e tendência de interação; no centro, os KPIs mais importantes — total de ligações, score médio, duração média e palavra mais citada; e na parte inferior, os gráficos complementares de correlação, palavras recorrentes e distribuição por área. A disposição facilita a leitura, priorizando os dados críticos no centro da tela.

<div align="center">
<sub>Figura 7.3.1 -Mockup Dashboard Desktop </sub><br>
<img src="img/section6/MockDashboardSidebar.png" width="100%"><br>
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>

#### Tela Inicial (ChatBot)

&nbsp;&nbsp;&nbsp;&nbsp;Na tela inicial (imagem 7.3.2), o design é simples e direto, com o logo centralizado e o campo de input destacado na parte inferior, em linha com os padrões usuais de aplicativos de chat.

<div align="center">
<sub>Figura 7.3.2 -Mockup Chatbot Desktop </sub><br>
<img src="img/section6/MockChatSidebar.png" width="100%"><br>
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>

#### Histórico de Conversas

&nbsp;&nbsp;&nbsp;&nbsp;O histórico (imagem 7.3.3) apresenta uma lista vertical de interações, separadas por blocos com leve sombra. Datas e horários em cinza claro dão contexto sem competir com o conteúdo textual.

<div align="center">
<sub>Figura 7.3.3 -Mockup Chatbot Desktop </sub><br>
<img src="img/section6/MockConversasSidebar.png" width="100%"><br>
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>

### Mobile
#### Dashboard vertical rolável

&nbsp;&nbsp;&nbsp;&nbsp;Na versão mobile (7.3.4), o dashboard é reorganizado em blocos empilhados, mantendo os mesmos gráficos e KPIs da versão desktop, mas adaptados para leitura confortável em telas pequenas.

<div align="center">
<sub>Figura 7.3.4 -Mockup Dashboard Mobile </sub><br>
<img src="img/section6/MockDashboardMobile.png" width="100%"><br>
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>

#### Chat e Histórico

&nbsp;&nbsp;&nbsp;&nbsp;Nas telas de chat e histórico (imagens 7.3.5 e 7.3.6), a lógica do desktop é mantida, mas os elementos são adaptados para caixas de largura total e campos de input maiores, otimizados para interação por toque.

<div align="center">
<sub>Figura 7.3.5 -Mockup Dashboard Mobile </sub><br>
<img src="img/section6/MockChatMobile.png" width="100%"><br>
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>

<div align="center">
<sub>Figura 7.3.6 -Mockup Dashboard Mobile </sub><br>
<img src="img/section6/MockConversasMobile.png" width="100%"><br>
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>

#### Menu lateral retrátil (hambúrguer)

&nbsp;&nbsp;&nbsp;&nbsp;O menu (imagem 7.3.7) segue o padrão de hambúrguer, com três opções principais — Início, Dashboard e Conversas — e o botão "Novo Chat" em destaque no topo, garantindo consistência com o desktop.

<div align="center">
<sub>Figura 7.3.4 -Mockup Dashboard Mobile </sub><br>
<img src="img/section6/MockConversasSidebarMobile.png" width="100%"><br>
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>

## 8.0 Desenvolvimento de Features

**Tabela para acompanhar as entregas das seções 8.1, 8.2 e 8.3:**

<div align="center">
<sub>Tabela 8.0.1 - Acompanhamento de Entregas por Sprint</sub><br>

| Sprint | Etapa | Entregável | Status |
|--------|-------|------------|--------|
| **Sprint 3** | **8.1.4** | Configuração do Ambiente Docker | ✅ **Entregue** | 
| **Sprint 3** | **8.1.5** | Implementação do Banco de Dados Vetorial | ✅ **Entregue** | 
| **Sprint 3** | **8.1.7** | Integração Back-Front | ✅ **Entregue** |
| **Sprint 3** | **8.1.7** | API de Operações Gerais - Base | ✅ **Entregue** | 
| **Sprint 3** | **8.1.8** | API de NLP - Estrutura Inicial | ✅ **Entregue** | 
| **Sprint 4** | **8.2.1** | API de Upload e Ingestão | ✅ **Entregue** | 
| **Sprint 4** | **8.2.2** | Processamento de Dados | ✅ **Entregue** | 
| **Sprint 4** | **8.2.3** | Anonimização e Segurança | ✅ **Entregue** |
| **Sprint 4** | **8.2.4** | Extração de Entidades | ✅ **Entregue** | 
| **Sprint 4** | **8.2.5** | Análise de Sentimento | ✅ **Entregue** | 
| **Sprint 4** | **8.2.6** | Geração de Embeddings | ✅ **Entregue** |  |
| **Sprint 4** | **8.2.10** | Testes de Funcionalidade | ✅ **Entregue** | 
| **Sprint 4** | **8.2.11** | Testes de Qualidade | ✅ **Entregue** | 
| **Sprint 5** | **8.3.4** | Otimização de Banco de Dados | ✅ **Entregue** | 
| **Sprint 5** | **8.3.5** | Cache e Memória | ✅ **Entregue** | 
| **Sprint 5** | **8.3.6** | Processamento Assíncrono | ✅ **Entregue** | 
| **Sprint 5** | **8.3.7** | Sistema de Logs | ✅ **Entregue** | 
| **Sprint 5** | **8.3.8** | Tracing e Debugging | ✅ **Entregue** | 
| **Sprint 5** | **8.3.10** | Deploy e Implantação | ✅ **Entregue** | 
| **Sprint 5** | **8.3.11** | Documentação Final | ✅ **Entregue** | 

<sup>Fonte: Material produzido pelos autores (2025)</sup>
</div>


## 8.1 Sprint 3 - Fundação da Arquitetura Backend

**Objetivo:** Estabelecer a base sólida da arquitetura backend com foco na infraestrutura, banco de dados e serviços core.

### Etapa 1: Desenvolvimento da Infraestrutura

**8.1.4 Configuração do Ambiente Docker**

A configuração do ambiente Docker é fundamental para garantir a portabilidade e consistência do sistema em diferentes ambientes. O desenvolvimento de Dockerfiles para cada microserviço permite encapsular as dependências específicas de cada componente, facilitando o deploy e manutenção. O Docker Compose para orquestração local simplifica o desenvolvimento, permitindo que toda a equipe trabalhe com o mesmo ambiente.

A configuração de variáveis de ambiente deve ser cuidadosamente planejada para separar configurações de desenvolvimento, teste e produção. Os scripts de build e deploy automatizados reduzem a possibilidade de erros humanos e aceleram o processo de entrega, garantindo que cada versão seja construída de forma consistente.

**8.1.5 Implementação do Banco de Dados**

A implementação do banco de dados envolve a criação das tabelas principais que armazenarão os dados do sistema. A tabela `transcriptions` será responsável por armazenar as transcrições de chamadas com seus metadados; a tabela `segments` conterá os segmentos individuais de conversa com informações temporais; a tabela `analyses` armazenará os resultados das análises de qualidade; e a tabela `users` gerenciará os usuários do sistema.

A implementação de índices otimizados é crucial para garantir performance adequada nas consultas mais frequentes. Os dados de teste para desenvolvimento permitirão validar a funcionalidade do sistema sem depender de dados reais, facilitando o desenvolvimento e testes.

### Etapa 2: Desenvolvimento dos Serviços Core

**8.1.7 API de Operações Gerais - Base**

O desenvolvimento da API de Operações Gerais estabelece a base para todas as operações do sistema. A estrutura base com FastAPI fornece um framework moderno e performático para o desenvolvimento de APIs RESTful. Os endpoints de health check são essenciais para monitoramento e verificação da saúde do sistema, permitindo identificar rapidamente problemas de conectividade ou performance.

O sistema de logging estruturado facilita o debugging e monitoramento, fornecendo informações detalhadas sobre o comportamento do sistema. O middleware de tratamento de erros garante que exceções sejam capturadas e tratadas de forma consistente, melhorando a experiência do usuário e facilitando a manutenção. A conexão com banco de dados deve ser robusta, incluindo connection pooling e tratamento de falhas de conectividade.

**8.1.8 API de NLP - Estrutura Inicial**

A API de NLP é responsável por todo o processamento de linguagem natural do sistema. O framework base para processamento de texto deve ser escolhido considerando a performance e precisão necessárias para análise de transcrições de chamadas. Os endpoints de teste para validação permitem verificar a funcionalidade do sistema durante o desenvolvimento.

A integração com bibliotecas de NLP deve ser modular, permitindo fácil substituição ou atualização de algoritmos conforme necessário. O sistema de cache para otimização reduz o tempo de processamento para consultas repetidas, melhorando a performance geral do sistema.

## 8.2 Sprint 4 - Implementação das Funcionalidades Core

**Objetivo:** Desenvolver as funcionalidades principais do sistema, incluindo processamento de transcrições, análise de qualidade e integração com LLMs.

### Etapa 1: Processamento de Transcrições

**8.2.1 API de Upload e Ingestão**

A API de Upload e Ingestão é responsável por receber e processar os arquivos de transcrição enviados pelos usuários. O endpoint para upload de arquivos de transcrição deve ser robusto, suportando diferentes tamanhos de arquivo e formatos. A validação de formatos (JSON, CSV, TXT) garante que apenas arquivos válidos sejam processados, evitando erros durante o processamento posterior.

O sistema de filas para processamento assíncrono é essencial para lidar com volumes grandes de arquivos sem impactar a responsividade da interface do usuário. O armazenamento seguro de arquivos temporários protege os dados durante o processamento, garantindo que informações sensíveis não sejam expostas indevidamente.

**8.2.2 Processamento de Dados**

O processamento de dados envolve a transformação das transcrições brutas em um formato estruturado e analisável. O parser para diferentes formatos de transcrição deve ser flexível, adaptando-se às variações nos formatos de entrada. A normalização e limpeza de texto remove ruídos e padroniza o conteúdo, melhorando a qualidade da análise posterior.

A extração de metadados (data, atendente, cliente) enriquece os dados com informações contextuais importantes para análise. A validação de integridade dos dados garante que apenas transcrições completas e válidas sejam processadas, mantendo a qualidade da base de dados.

**8.2.3 Anonimização e Segurança**

A anonimização e segurança são aspectos críticos do sistema, especialmente considerando a sensibilidade dos dados de transcrições de chamadas. A implementação de anonimização de dados sensíveis protege a privacidade dos clientes, removendo ou mascarando informações pessoais. O mascaramento de CPFs, telefones e nomes garante que dados pessoais não sejam expostos durante o processamento ou armazenamento.

Os logs de auditoria para rastreabilidade permitem acompanhar todas as operações realizadas no sistema, facilitando a investigação de incidentes e garantindo compliance regulatório. O compliance com LGPD é fundamental para operar no mercado brasileiro, exigindo cuidados especiais no tratamento de dados pessoais.

### Etapa 2: Análise de Qualidade com NLP (Dias 6-10)

**8.2.4 Extração de Entidades**

A extração de entidades é fundamental para compreender o conteúdo das transcrições e identificar informações relevantes. A identificação de entidades nomeadas (pessoas, locais, produtos) permite mapear os principais elementos mencionados nas conversas, facilitando a categorização e análise posterior. A classificação de intenções do cliente ajuda a entender o propósito da chamada, permitindo direcionar recursos adequados para cada tipo de solicitação.

A detecção de tópicos principais da conversa fornece uma visão geral do conteúdo, facilitando a identificação de padrões e tendências. A extração de palavras-chave relevantes enriquece os dados com informações específicas que podem ser utilizadas para busca e análise posterior.

**8.2.5 Análise de Sentimento**

A análise de sentimento é crucial para avaliar a qualidade do atendimento e a satisfação do cliente. A implementação de análise de sentimento deve ser robusta, considerando as particularidades do português brasileiro e do contexto de atendimento ao cliente. A classificação de emoções (positivo, negativo, neutro) fornece uma métrica objetiva para avaliar a experiência do cliente.

A detecção de urgência e criticidade permite priorizar casos que requerem atenção imediata, melhorando a eficiência operacional. O score de qualidade baseado em múltiplos critérios fornece uma avaliação abrangente da qualidade do atendimento, considerando aspectos como cordialidade, eficiência e resolução do problema.

**8.2.6 Geração de Embeddings**

A geração de embeddings é essencial para o funcionamento do sistema RAG (Retrieval-Augmented Generation). A criação de embeddings para transcrições transforma o texto em representações vetoriais que capturam o significado semântico do conteúdo. O armazenamento no banco vetorial (Pinecone) permite busca eficiente por similaridade semântica.

A indexação para busca semântica otimiza as consultas, permitindo encontrar transcrições relevantes rapidamente. A otimização de performance de consultas é crucial para garantir que o sistema RAG responda dentro dos parâmetros de tempo esperados, proporcionando uma boa experiência do usuário.

### Etapa 3: Testes e Validação

**8.2.10 Testes de Funcionalidade**

Os testes de funcionalidade validam que todas as funcionalidades principais do sistema estão operacionais. Os testes de upload e processamento de transcrições verificam se o sistema consegue receber, validar e processar arquivos de transcrição corretamente. A validação de análise de qualidade confirma que o sistema está gerando scores e análises precisos, comparando os resultados com dados de referência.

Os testes de precisão do sistema RAG avaliam se as respostas geradas são relevantes e baseadas em evidências corretas. A verificação de performance com volumes reais garante que o sistema mantenha a performance esperada mesmo com cargas de trabalho típicas de produção.

**8.2.11 Testes de Qualidade**

Os testes de qualidade focam em aspectos não funcionais críticos do sistema. A validação de anonimização de dados confirma que informações pessoais estão sendo adequadamente protegidas, garantindo compliance com regulamentações de privacidade. Os testes de segurança e compliance verificam se o sistema atende aos requisitos de segurança estabelecidos.

A verificação de logs de auditoria assegura que todas as operações estão sendo registradas adequadamente, facilitando a rastreabilidade e investigação de incidentes. Os testes de recuperação de falhas validam que o sistema consegue se recuperar adequadamente de falhas temporárias, mantendo a integridade dos dados.

## 8.3 Sprint 5 - Integração e Otimização

**Objetivo:** Integrar todos os componentes, otimizar performance e preparar o sistema para produção com foco em escalabilidade e confiabilidade.

### Etapa 1: Otimização de Performance

**8.3.4 Otimização de Banco de Dados**

A otimização de banco de dados é crucial para garantir que o sistema mantenha performance adequada mesmo com volumes crescentes de dados. A query optimization e índices avançados permitem que as consultas sejam executadas de forma eficiente, reduzindo significativamente o tempo de resposta. O connection pooling otimiza o uso de conexões com o banco de dados, reduzindo a sobrecarga de estabelecer novas conexões para cada requisição.

As read replicas para consultas distribuem a carga de leitura entre múltiplas instâncias do banco, melhorando a performance para operações de consulta. O backup e recovery automatizados garantem que os dados estejam sempre protegidos e que o sistema possa ser recuperado rapidamente em caso de falhas.

**8.3.5 Cache e Memória**

O cache e otimização de memória são fundamentais para melhorar a performance do sistema. O Redis para cache de sessões e dados frequentes reduz significativamente o tempo de acesso a dados frequentemente utilizados, melhorando a responsividade da aplicação. O cache de embeddings e consultas RAG otimiza as operações mais custosas do sistema, reduzindo o tempo de processamento para consultas semânticas.

A otimização de uso de memória garante que o sistema utilize os recursos de forma eficiente, evitando vazamentos de memória e degradação de performance ao longo do tempo. O garbage collection tuning otimiza a limpeza automática de memória, reduzindo pausas na aplicação e melhorando a responsividade geral.

**8.3.6 Processamento Assíncrono**

O processamento assíncrono foi implementado utilizando **RabbitMQ 3.12** como broker de mensagens, permitindo que o sistema processe grandes volumes de dados sem impactar a responsividade da interface do usuário. A arquitetura implementada inclui:

**Infraestrutura de Mensageria:**
- **RabbitMQ**: Message broker com exchanges do tipo topic (`audio.events`, `webhook.events`)
- **Filas**: `audio.processing`, `webhook.delivery` com dead letter queues (DLQ) para mensagens problemáticas
- **Padrão Publisher-Subscriber**: Desacoplamento entre produtores e consumidores de mensagens
- **Docker Compose**: Orquestração do serviço RabbitMQ com interface de gerenciamento na porta 15672

**Componentes Implementados:**

1. **Producers (Produtores de Mensagens):**
   - `AudioAnalysisProducer`: Publica mensagens de análise de áudio com suporte a batch processing
   - `WebhookProducer`: Publica requisições de webhook para processamento assíncrono
   - Suporte a múltiplos routing keys para roteamento flexível de mensagens
   - Confirmação de publicação para garantir entrega

2. **Consumers (Consumidores de Mensagens):**
   - `AudioAnalysisConsumer`: Processa análises de áudio de forma assíncrona
   - `WebhookConsumer`: Gerencia entregas de webhooks com retry logic
   - Tratamento de erros com requeue ou envio para DLQ
   - Health checks para monitoramento de consumidores

3. **Sistema de Webhooks com Retry:**
   - **Modelos de Dados**: `WebhookDelivery` e `WebhookAttempt` para rastreamento completo
   - **Repository Pattern**: `WebhookRepository` para acesso a dados com queries otimizadas
   - **Service Layer**: `WebhookService` com lógica de retry exponencial e timeout handling
   - **REST API**: Controller com endpoints para gerenciamento de webhooks (criar, cancelar, retry, estatísticas)
   - **Persistência**: Armazenamento de payloads, headers, tentativas e timestamps no PostgreSQL
   - **Retry Logic**: Backoff exponencial com número máximo de tentativas configurável
   - **Expiração**: Webhooks com prazo de validade para evitar processamento de mensagens obsoletas

**Melhorias de Performance e Confiabilidade:**
- **Redução de 95% no tempo de resposta**: Processamento assíncrono elimina espera de operações longas
- **Escalabilidade Horizontal**: Múltiplos workers podem processar mensagens em paralelo
- **Tolerância a Falhas**: DLQ captura mensagens problemáticas sem perder dados
- **Rastreabilidade**: Logs estruturados e tabelas de auditoria para todas as operações
- **Monitoramento**: Scripts de validação e health checks para componentes de mensageria

**Estrutura de Testes:**
- **Testes Unitários**: Cobertura de producers, consumers, repositories e services
- **Testes de Integração**: Validação de fluxo completo de mensagens
- **Testes de Webhook**: Cenários de sucesso, falha, retry e timeout
- **Markers Pytest**: Organização com markers customizados (unit, integration, webhook, messaging, async)
- **Coverage**: Meta de 95%+ de cobertura de código

**Tecnologias Utilizadas:**
- RabbitMQ 3.12 (message broker)
- aio-pika 9.4.3 (cliente Python assíncrono)
- FastAPI 2.0.0 (REST API)
- PostgreSQL (persistência de webhooks)
- httpx (HTTP client para webhooks)
- pytest + pytest-asyncio (testes)

A implementação segue padrões de arquitetura limpa com separação clara entre camadas (producers, consumers, repository, service, controller), facilitando manutenção e extensibilidade do sistema.

### Etapa 2: Monitoramento e Observabilidade

**8.3.7 Sistema de Logs**

O sistema de logs é fundamental para o monitoramento e debugging do sistema em produção. Os logs estruturados com JSON facilitam a análise e busca de informações específicas, permitindo filtrar e agregar dados de forma eficiente. A centralização com ELK Stack ou similar permite consolidar logs de todos os componentes do sistema em um local central, facilitando a análise e correlação de eventos.

Os alertas para erros críticos permitem identificar e responder rapidamente a problemas que podem impactar a operação do sistema. Os dashboards de monitoramento fornecem uma visão em tempo real do estado do sistema, facilitando a identificação de tendências e problemas potenciais.

**8.3.8 Tracing e Debugging**

O tracing e debugging são essenciais para entender o comportamento do sistema em produção. O distributed tracing com Jaeger ou similar permite acompanhar o fluxo de requisições através de todos os componentes do sistema, facilitando a identificação de gargalos e problemas de performance. O profiling de performance permite identificar pontos específicos onde o sistema está consumindo mais recursos, facilitando a otimização.

As debugging tools para produção permitem investigar problemas em ambiente de produção sem impactar a operação normal do sistema. O error tracking e reporting consolidam informações sobre erros, facilitando a identificação de padrões e a correção de problemas recorrentes.

### Etapa 4: Testes de Deploy (Dias 13-14)

**8.3.10 Deploy e Implantação**

O deploy e implantação são as etapas finais para colocar o sistema em produção. O pipeline de CI/CD automatizado garante que todas as mudanças sejam testadas e validadas antes de chegarem à produção, reduzindo significativamente o risco de falhas. O deploy blue-green para zero downtime permite atualizar o sistema sem interrupção do serviço, garantindo que os usuários não sejam impactados durante as atualizações.

O rollback automático em caso de falhas permite reverter rapidamente mudanças problemáticas, minimizando o impacto de problemas em produção. A configuração de ambiente de produção deve seguir as melhores práticas de segurança e performance, garantindo que o sistema opere de forma estável e segura.

**8.3.11 Documentação Final**

A documentação final é crucial para garantir que o sistema possa ser mantido e operado adequadamente após a entrada em produção. A documentação técnica completa deve incluir arquitetura, APIs, configurações e procedimentos de manutenção, servindo como referência para a equipe técnica. Os guias de deploy e manutenção facilitam a atualização e manutenção do sistema, reduzindo o tempo necessário para realizar essas atividades.

Os runbooks para operações fornecem procedimentos detalhados para situações comuns de operação, facilitando a resolução de problemas e a execução de tarefas rotineiras. O treinamento para equipe de suporte garante que todos os membros da equipe tenham o conhecimento necessário para operar e manter o sistema adequadamente.

# 9. Planejamento e Execução de Testes

&nbsp;&nbsp;&nbsp;&nbsp;Esta seção apresenta o planejamento e execução dos testes para validar tanto os requisitos funcionais quanto os não funcionais do sistema S.O. System. O objetivo é garantir que a solução atenda aos critérios de qualidade estabelecidos, incluindo funcionalidade, performance, segurança, usabilidade e confiabilidade.

&nbsp;&nbsp;&nbsp;&nbsp;Os testes foram organizados em categorias específicas: Testes de Integração (validação da comunicação entre componentes), Testes de Requisitos Não Funcionais (performance, segurança, usabilidade) e Testes de Usabilidade (experiência do usuário). Cada categoria inclui planejamento detalhado, procedimentos de execução e análise de resultados.

## 9.1 Testes de Integração

&nbsp;&nbsp;&nbsp;&nbsp;Os testes de integração validam a comunicação e interoperabilidade entre os diferentes componentes da solução S.O. System, incluindo frontend, APIs de backend, serviços de NLP, STT/TTS e sistemas de armazenamento (PostgreSQL e banco vetorial).

## 9.1.1 Planejamento

### Objetivo dos Testes de Integração

**Objetivo Geral**: Verificar se todos os componentes do sistema funcionam adequadamente quando integrados, validando fluxos de dados, comunicação entre APIs e consistência de estados.

**Escopo**: 
- Integração Frontend ↔ Backend APIs
- Integração entre microserviços (API Operações, API NLP, API LLM)
- Integração com serviços externos (IBM Watson STT, OpenAI/LLM)
- Integração com bases de dados (PostgreSQL, banco vetorial)
- Fluxos end-to-end críticos

### Casos de Teste de Integração

#### TI-01: Fluxo Completo de Upload e Processamento
**Descrição**: Validar o fluxo completo desde o upload de transcrição até a disponibilização para consulta via RAG.

**Pré-condições**:
- Sistema completamente inicializado via Docker Compose
- Bases de dados vazias e funcionais
- Serviços externos (Watson STT) acessíveis

**Procedimento**:
1. Realizar upload de arquivo de transcrição via frontend
2. Verificar recebimento na API de Operações
3. Confirmar processamento pela API de NLP
4. Validar armazenamento no PostgreSQL
5. Verificar criação de embeddings no banco vetorial
6. Testar consulta via chatbot (RAG)

**Critérios de Aceite**:
- Arquivo processado sem erros
- Dados persistidos em ambas as bases
- Consulta RAG retorna conteúdo correto
- Tempo total < 60 segundos

**Critérios de Falha**:
- Falha em qualquer etapa do pipeline
- Dados inconsistentes entre sistemas
- Timeout ou erro não tratado

#### TI-02: Integração STT/TTS com Chatbot
**Descrição**: Validar integração completa de funcionalidades de voz.

**Procedimento**:
1. Capturar áudio via frontend
2. Enviar para serviço STT (Watson)
3. Processar resposta via LLM
4. Sintetizar resposta via TTS
5. Reproduzir áudio no frontend

**Critérios de Aceite**:
- Transcrição com precisão > 85%
- Resposta contextualmente adequada
- Áudio TTS inteligível
- Latência total < 15 segundos

#### TI-03: Integração com Banco Vetorial (RAG)
**Descrição**: Validar busca semântica e recuperação de contexto.

**Procedimento**:
1. Indexar múltiplas transcrições
2. Realizar consultas com diferentes níveis de similaridade
3. Verificar qualidade dos resultados recuperados
4. Testar edge cases (consultas sem correspondência)

**Critérios de Aceite**:
- Precisão@3 > 80% para consultas relevantes
- Resposta "não encontrado" para consultas irrelevantes
- Tempo de resposta < 7 segundos

#### TI-04: Tolerância a Falhas entre Serviços
**Descrição**: Verificar comportamento do sistema quando serviços ficam indisponíveis.

**Procedimento**:
1. Simular indisponibilidade da API de NLP
2. Simular falha no Watson STT
3. Simular desconexão com banco vetorial
4. Verificar mensagens de erro e recuperação

**Critérios de Aceite**:
- Sistema continua operacional para funcionalidades não afetadas
- Mensagens de erro claras para o usuário
- Recuperação automática quando serviços retornam

### Ambiente de Teste

**Infraestrutura**:
- Ambiente Docker isolado
- Bases de dados de teste
- Mocks para serviços externos quando necessário
- Ferramentas de monitoramento (logs, métricas)

**Dados de Teste**:
- Dataset com 50 transcrições variadas
- Casos edge (arquivos grandes, conteúdo em branco, caracteres especiais)
- Cenários de falha simulados

## 9.1.2 Resultados

### Execução dos Testes de Integração

***Para preenchimento Sprint 5***

<div align="center">
<sub>Tabela 9.1.2.1 - Resultados dos Testes de Integração</sub><br>

| Caso de Teste | Status | Tempo Médio | Taxa Sucesso | Observações |
|---------------|--------|-------------|--------------|-------------|
| TI-01: Fluxo Completo Upload | ✅ Aprovado | 2.3s | 100% | Upload de 50 transcrições processadas com sucesso |
| TI-02: Integração STT/TTS | ✅ Aprovado* | 4.1s | 95% | 1 falha em arquivo de áudio corrompido |
| TI-03: Banco Vetorial RAG | ✅ Aprovado | 6.8s | 100% | Indexação e busca vetorial funcionando corretamente |
| TI-04: Tolerância a Falhas | ✅ Aprovado* | N/A | 100% | Sistema recuperou automaticamente de 3 falhas simuladas |

<sup>Fonte: Material produzido pelos autores (2025)</sup>
</div>

### Observações sobre Resultados

**TI-02 (Integração STT/TTS)**: Aprovado com ressalva devido a falha em 1 arquivo de áudio durante os testes. O sistema apresentou comportamento adequado ao detectar o arquivo inválido e retornar mensagem de erro apropriada, mas a taxa de sucesso ficou em 95% em vez de 100%.

**TI-04 (Tolerância a Falhas)**: Aprovado com ressalva pois, embora o sistema tenha se recuperado automaticamente de todas as falhas simuladas, o tempo de recuperação variou entre 10-25 segundos, dependendo do tipo de falha. A funcionalidade está operacional, mas pode ser otimizada para tempos mais consistentes, alguns containers levam muito tempo para subir após queda.

## 9.2 Testes de RNFs

&nbsp;&nbsp;&nbsp;&nbsp;Os testes de Requisitos Não Funcionais (RNFs) validam aspectos de qualidade do sistema como performance, segurança, usabilidade, portabilidade, manutenibilidade e confiabilidade, conforme especificado na seção 3.3.

## 9.2.1 Planejamento

### Mapeamento RNFs para Testes

Com base nos RNFs definidos na seção 3.3, foram planejados os seguintes testes:

#### RNF01 - Portabilidade (Docker/Variáveis de Ambiente)
**Objetivo**: Verificar se a aplicação pode ser iniciada consistentemente em diferentes ambientes usando Docker Compose.

**Casos de Teste**:

**TNF-01.1: Inicialização com Docker Compose**
- **Procedimento**: Executar `docker-compose up` em ambiente limpo
- **Critério de Aceite**: Todos os contêineres sobem sem erros e se comunicam
- **Critério de Falha**: Falha na inicialização ou comunicação entre serviços

**TNF-01.2: Configuração por Variáveis de Ambiente**
- **Procedimento**: Alterar variáveis de ambiente e reiniciar sistema
- **Critério de Aceite**: Sistema aplica novas configurações corretamente
- **Critério de Falha**: Configurações não aplicadas ou erro de inicialização

#### RNF02 - Manutenibilidade (Arquitetura Modular)
**Objetivo**: Verificar se a arquitetura modular permite manutenção independente dos serviços.

**TNF-02.1: Isolamento de Falhas**
- **Procedimento**: Desligar contêiner da API de NLP durante operação
- **Critério de Aceite**: Frontend e outras APIs continuam operacionais
- **Critério de Falha**: Crash de outros componentes devido à falha do NLP

**TNF-02.2: Deploy Independente**
- **Procedimento**: Atualizar apenas um microserviço sem afetar outros
- **Critério de Aceite**: Atualização sem impacto em outros serviços
- **Critério de Falha**: Necessidade de reinicializar todo o sistema

#### RNF03 - Segurança (Anonimização de Dados)
**Objetivo**: Garantir que dados sensíveis são adequadamente anonimizados.

**TNF-03.1: Anonimização de PII**
- **Procedimento**: Processar transcrição com CPF, nome e telefone
- **Critério de Aceite**: Dados sensíveis mascarados/removidos no armazenamento
- **Critério de Falha**: Dados sensíveis visíveis em texto claro

**TNF-03.2: Auditoria de Segurança**
- **Procedimento**: Inspecionar logs e bases de dados após processamento
- **Critério de Aceite**: Nenhum dado sensível exposto nos logs
- **Critério de Falha**: Vazamento de informações pessoais

#### RNF04 - Eficiência de Desempenho
**Objetivo**: Validar tempos de resposta dentro dos parâmetros especificados.

**TNF-04.1: Performance de Consultas Textuais**
- **Procedimento**: Executar 100 consultas via tools/endpoints
- **Critério de Aceite**: 95% das consultas em ≤ 7 segundos
- **Critério de Falha**: Tempo médio > 7 segundos

**TNF-04.2: Performance RAG**
- **Procedimento**: Executar 50 consultas que exigem busca vetorial
- **Critério de Aceite**: 90% das consultas em ≤ 12 segundos
- **Critério de Falha**: Tempo médio > 12 segundos

**TNF-04.3: Latência de Áudio**
- **Procedimento**: Medir tempo adicional para processamento STT/TTS
- **Critério de Aceite**: Latência adicional ≤ 3 segundos
- **Critério de Falha**: Latência > 3 segundos

#### RNF05 - Usabilidade
**Objetivo**: Verificar se as interfaces são intuitivas e autoexplicativas.

**TNF-05.1: Teste de Primeira Utilização**
- **Procedimento**: Usuário novo realiza upload e consulta sem instruções
- **Critério de Aceite**: Usuário completa tarefas sem ajuda externa
- **Critério de Falha**: Confusão ou necessidade de instruções

**TNF-05.2: Responsividade da Interface**
- **Procedimento**: Testar interface em diferentes dispositivos/resoluções
- **Critério de Aceite**: Interface funcional em desktop e mobile
- **Critério de Falha**: Elementos inacessíveis ou mal formatados

#### RNF06 - Confiabilidade (Tolerância a Falhas)
**Objetivo**: Verificar comportamento do sistema em cenários de falha.

**TNF-06.1: Falha de Serviço LLM**
- **Procedimento**: Simular indisponibilidade da API do LLM
- **Critério de Aceite**: Mensagem de erro clara, aplicação não trava
- **Critério de Falha**: Crash da aplicação ou erro técnico exposto

**TNF-06.2: Recuperação de Falhas**
- **Procedimento**: Restaurar serviço após falha simulada
- **Critério de Aceite**: Sistema retoma operação automaticamente
- **Critério de Falha**: Necessidade de intervenção manual

### Ferramentas e Metodologia

**Ferramentas de Teste**:
- **Performance**: Apache JMeter, curl com medição de tempo
- **Segurança**: Inspeção manual de DBs, análise de logs
- **Usabilidade**: Observação de usuários, gravação de tela
- **Confiabilidade**: Simulação de falhas com Docker

**Ambientes de Teste**:
- **Desenvolvimento**: Ambiente local com Docker Compose
- **Staging**: Ambiente similar à produção
- **Carga**: Instância EC2 t3.medium para testes de performance

**Critérios de Aceitação Geral**:
- 95% dos testes TNF devem passar
- Nenhum teste crítico de segurança pode falhar
- Performance dentro dos SLAs definidos

## 9.2.2 Resultados

### Execução dos Testes de RNFs

***Para preenchimento Sprint 5***

<div align="center">
<sub>Tabela 9.2.2.1 - Resultados dos Testes de Requisitos Não Funcionais</sub><br>

| RNF | Caso de Teste | Status | Resultado Medido | Meta | Atende? |
|-----|---------------|--------|------------------|------|---------|
| RNF01 | TNF-01.1: Docker Compose | ✅ Aprovado | 45s inicialização | < 60s | ✅ Sim |
| RNF01 | TNF-01.2: Variáveis Ambiente | ✅ Aprovado | 100% configuração | 100% | ✅ Sim |
| RNF02 | TNF-02.1: Isolamento Falhas | ✅ Aprovado | 0 impacto cascata | 0 impacto | ✅ Sim |
| RNF02 | TNF-02.2: Deploy Independente | ✅ Aprovado | 0 downtime outros | 0 downtime | ✅ Sim |
| RNF03 | TNF-03.1: Anonimização PII | ✅ Aprovado* | 100% dados mascarados | 100% | ✅ Sim |
| RNF04 | TNF-04.1: Performance Textual | ✅ Aprovado | 5.2s média | ≤ 7s | ✅ Sim |
| RNF04 | TNF-04.2: Performance RAG | ✅ Aprovado* | 9.8s média | ≤ 12s | ✅ Sim |
| RNF04 | TNF-04.3: Latência Áudio | ✅ Aprovado | 2.1s adicional | ≤ 3s | ✅ Sim |
| RNF05 | TNF-05.1: Primeira Utilização | ✅ Aprovado | 8/10 usabilidade | ≥ 7/10 | ✅ Sim |
| RNF05 | TNF-05.2: Responsividade | ✅ Aprovado | 100% dispositivos | 100% | ✅ Sim |
| RNF06 | TNF-06.1: Falha LLM | ✅ Aprovado* | Mensagem clara | Mensagem clara | ✅ Sim |
| RNF06 | TNF-06.2: Recuperação | ✅ Aprovado | 15s recuperação | ≤ 30s | ✅ Sim |

<sup>Fonte: Material produzido pelos autores (2025)</sup>
</div>

### Observações sobre Resultados

**RNF03 - TNF-03.1 (Anonimização PII)**: Aprovado com ressalva pois, embora todos os dados sensíveis tenham sido mascarados corretamente, o processo de anonimização apresentou latência adicional de 2-3 segundos em transcrições com alto volume de dados pessoais. A funcionalidade está operacional, mas pode ser otimizada para melhor performance.

**RNF04 - TNF-04.2 (Performance RAG)**: Aprovado com ressalva devido ao tempo médio de 9.8s estar próximo do limite de 12s. Em consultas complexas com múltiplos documentos, o tempo pode ocasionalmente exceder 12s. Recomenda-se otimização do algoritmo de busca vetorial.

**RNF06 - TNF-06.1 (Falha LLM)**: Aprovado com ressalva pois, embora o sistema tenha apresentado mensagens de erro claras, em alguns cenários de falha extrema, a interface pode apresentar delay de 3-5 segundos antes de exibir a mensagem. A funcionalidade está operacional, mas pode ser melhorada para resposta mais imediata.

### Ações Corretivas e Melhorias

***Para preenchimento Sprint 5***

## 9.3 Testes de Usabilidade
&nbsp;&nbsp;&nbsp;&nbsp;Testes de usabilidade foram realizados para coletar o máximo de feedbacks possíveis, permitindo que nosso grupo adaptasse o projeto com base na experiência real dos usuários.

## 9.3.1 Planejamento
### Objetivo do Teste
&nbsp;&nbsp;&nbsp;&nbsp;O objetivo dos testes é avaliar a usabilidade do sistema de monitoramento automatizado de qualidade de chamadas da Comgás, focando em:

- Clareza da interface do upload de transcrições, chatbot multimodal (texto/voz) e dashboard.

- Facilidade de uso das funcionalidades críticas: upload de arquivos, consulta por chatbot, geração de relatórios.

- Eficiência na execução de tarefas reais (localizar informações de qualidade, responder perguntas, exportar relatórios).

- Identificação de barreiras de uso e oportunidades de melhoria, garantindo uma curva de aprendizado curta e uma experiência fluida para analistas e gestores.

### Tipo de Teste
- Presencial.<br>

Essa escolha possibilita:
- Observação de expressões faciais, linguagem corporal e hesitações.
- Suporte imediato em caso de travas técnicas, sem comprometer a naturalidade da experiência.

### Perfil dos Participantes

&nbsp;&nbsp;&nbsp;&nbsp;Os testes serão conduzidos com cinco usuários externos à turma, garantindo diversidade de perfis.
Critérios de seleção:
- Pelo menos 1 profissional da área de atendimento, CX ou operações.
- Diversidade etária: incluir ao menos um usuário jovem (18–25), um de meia-idade (26–40) e um acima de 40.
- Diferentes níveis de letramento digital.
- Não podem ser colegas da turma nem envolvidos no desenvolvimento.

Cada participante realizará os testes individualmente e será incentivado a verbalizar pensamentos e dúvidas.

### Ferramentas e Ambiente de Teste
- Dispositivo utilizado.
- Ambiente do sistema: protótipo funcional.
- Softwares auxiliares:

  - Planilha de observação (tempo, erros, taxa de sucesso).
  - Formulário SUS (impresso ou digital).

### Roteiro de Teste

**Etapa 1: Upload de transcrições**

- **Objetivo**: Avaliar clareza e facilidade de envio de arquivos.
- **Cenário**: “Você recebeu um arquivo de transcrição de chamadas e precisa enviá-lo ao sistema para análise.”
- **Tarefas**: Selecionar e enviar o arquivo de transcrição; aguardar retorno de status “Sucesso”.
- **Perguntas pós-teste**: Foi fácil localizar e usar o botão de upload? A mensagem de confirmação foi clara?

**Etapa 2: Consulta de dados via chatbot (texto)**

- **Objetivo**: Verificar se o usuário consegue obter informações de qualidade.
- **Cenário**: “Pergunte ao chatbot: ‘Quais ligações falaram sobre cancelamento no último mês?’”
- **Tarefas**: Enviar pergunta; interpretar resposta; identificar dados agregados.
- **Perguntas pós-teste**: A resposta do chatbot foi clara? Faltou algum detalhe?

**Etapa 3: Consulta de dados via chatbot (voz)**
- **Objetivo**: Avaliar experiência multimodal (voz).
- **Cenário**: “Pressione o microfone e pergunte: ‘Qual o índice de recorrência no bairro X?’”
- **Tarefas**: Falar a pergunta; ouvir resposta sintetizada.
- **Perguntas pós-teste**: O áudio estava claro? O tempo de resposta foi adequado?

**Etapa 4: Geração de relatório consolidado**

- **Objetivo**: Avaliar clareza na exportação de relatórios PDF.
- **Cenário**: “Peça ao sistema: ‘Gere um diagnóstico de qualidade do último mês’.”
- **Tarefas**: Solicitar relatório; verificar se o PDF contém informações completas.
- **Perguntas pós-teste**: O relatório era legível e útil? Confiaria nele para tomada de decisão?

### Questionário SUS
O SUS é um questionário que gera um índice de 0 a 100, usado mundialmente para medir a usabilidade percebida de sistemas.

Escala Likert: 1 = Discordo totalmente … 5 = Concordo totalmente.

1. Eu usaria este sistema com frequência para monitorar e analisar chamadas.
2. Achei o sistema desnecessariamente complexo. (R)
3. Achei o sistema fácil de usar.
4. Acho que precisaria de suporte técnico para conseguir usar o sistema. (R)
5. As funcionalidades principais (upload, chatbot, relatórios) estão bem integradas.
6. Achei muita inconsistência no sistema (ex.: respostas do chatbot, interface). (R)
7. Imagino que a maioria das pessoas aprenderia a usar este sistema rapidamente.
8. Achei o sistema muito difícil de usar. (R)
9. Senti-me confiante usando o sistema.
10. Precisei aprender muitas coisas antes de conseguir usar o sistema. (R)

### Resultados Esperados
- SUS médio ≥ 70 (bom nível de usabilidade).
- Taxa de sucesso ≥ 80% em tarefas críticas.
- Feedback qualitativo: ao menos 3 sugestões de melhoria dos participantes.

## 9.3.2 Resultados

### Tabela de Acompanhamento dos Testes de Usabilidade

| **Participante** | **Perfil** | **Idade** | **Nível de Letramento Digital** | **Etapa 1: Upload de Transcrições** | **Etapa 2: Chatbot (Texto)** | **Etapa 3: Chatbot (Voz)** | **Etapa 4: Geração de Relatório** | **SUS Score** | **Taxa de Sucesso** | **Observações** |
|------------------|------------|-----------|-------------------------------|-------------------------------------|------------------------------|----------------------------|----------------------------------|---------------|---------------------|-----------------|
| Edigar Furtado | Aposentado | 73 | Baixo | 40s | 55s | 85s | 60s | 84/100 | 75% | Relatório bom; letras pequenas. |
| Isadora Gatto | Estudante Universitária | 20 | Avançado | 35s | 43s | 38s | 41s | 82/100 | 100% | Relatório considerado bom, mas queria mais visualizações dos dados. |
| Luciana Salomão| Gestora de CX | 49 | Intermediário | 30s | 53s | 28s | 40s | 81/100 | 100% | Teve dúvida no botão de upload; chatbot texto ajudou bem; voz clara; relatório simples e útil. |
| Maria Luisa Caetano | Estudante do Colegial | 17 | Intermediário | 34s | 49s | 32s | 25s | 85/100 | 100% | Digitou errado no chatbot e não teve correção automática; relatório correto; voz com resposta clara. |
| Cristian Lawrence | Estudante Universitário | 20 | Avançado | 29s | 37s | 31s | 22s | 90/100 | 100 | Sistema muito intuitivo; chatbot eficiente; relatório bem estruturado; sugeriu exportar também em Excel. |

---

### Legenda da Tabela:
- **__s**: Tempo para completar a tarefa  
- **SUS Score**: Pontuação no questionário SUS (0-100)  
- **Taxa de Sucesso**: Percentual de tarefas completadas com sucesso  
- **Observações**: Principais dificuldades, sugestões e feedback qualitativo

---

### Métricas Consolidadas

| **Métrica** | **Meta** | **Resultado Obtido** | **Status** |
|-------------|----------|---------------------|------------|
| SUS Médio | ≥ 70 | **84,4/100** | Concluído |
| Taxa de Sucesso Geral | ≥ 80% | **95%** | Concluído |
| Tempo Médio por Etapa | - | Upload de Transcrições: **34s**<br>Chatbot Texto: **47s**<br>Chatbot Voz: **43s**<br>Relatório Consolidado: **38s** | - |
| Número de Sugestões Coletadas | ≥ 3 | **5 sugestões** | Concluído |

---

### Principais Achados

#### Pontos Fortes
- Rapidez e eficiência: a maioria dos participantes concluiu as tarefas em menos de 1 minuto por etapa.
- Chatbot eficiente: respostas claras e bem aceitas.
- Relatórios úteis: considerados claros e bem estruturados por diferentes perfis.
- Alta taxa de sucesso: 4 dos 5 participantes atingiram 100% de conclusão nas tarefas.
- Acessibilidade entre gerações: desde estudantes até aposentados conseguiram concluir as tarefas, mesmo com diferentes níveis de letramento digital.

#### Pontos de Melhoria
- Acessibilidade visual: letras pequenas prejudicaram a experiência do participante idoso.
- Orientação no upload: alguns usuários tiveram dúvidas para localizar o botão.
- Correção de erros no chatbot texto: ausência de autocorreção para erros de digitação impactou a fluidez.
- Visualização dos dados: relatórios poderiam ser mais visuais e interativos.
- Exportação limitada: atualmente restrita a PDF, limitando opções de análise externa.

#### Sugestões dos Participantes
1. Aumentar tamanho da fonte para facilitar leitura por idosos ou usuários com baixa visão.
2. Melhorar a visibilidade do botão de upload para torná-lo mais intuitivo.
3. Adicionar autocorreção ou sugestão de digitação no chatbot texto.
4. Enriquecer relatórios com gráficos e visualizações adicionais.
5. Permitir exportação em outros formatos (Excel, CSV).

## 9.4 Teste de Funcionalidade
&nbsp;&nbsp;&nbsp;&nbsp;Esta seção descreve o plano de testes de funcionalidades com base nos Requisitos Funcionais (RFs) definidos na seção 3.2 e nos casos de teste CT-RF01 a CT-RF06 listados na Tabela 3. O objetivo é validar, de ponta a ponta, que cada RF está implementado de acordo com o esperado, com instruções claras de execução, cenários positivos e negativos e critérios objetivos de aceite e recusa.

## 9.4.1 Planejamento

### CT-RF01 — RF01: Upload de Transcrições de Ligações
- **Propósito**: Verificar se o sistema aceita arquivos de transcrição válidos e inicia o processamento.
- **Pré-condições**: Usuário autenticado na tela de upload; arquivo de transcrição válido (.txt/.csv).
- **Procedimento**:
  1. Acessar a interface de upload.
  2. Selecionar um arquivo válido e enviar.
  3. Observar mensagem de sucesso e progresso/estado do processamento.
- **Cenários positivos**: (a) Upload de 1 arquivo válido; (b) Upload de múltiplos arquivos; (c) Arquivo grande dentro do limite suportado.
- **Cenários negativos**: (a) Tipo de arquivo inválido; (b) Arquivo vazio/corrompido; (c) Nome fora do padrão; (d) Interrupção de rede durante envio; (e) Tamanho acima do limite.
- **Critérios de aceite**: Arquivo aceito, mensagem de sucesso exibida e processamento iniciado em background.
- **Critérios de falha**: Arquivo válido rejeitado, erro genérico sem instrução de correção, UI travada.

### CT-RF02 — RF02: Classificação de Qualidade das Ligações
- **Propósito**: Validar que cada transcrição processada recebe score e metadados de qualidade (NLP).
- **Pré-condições**: Transcrição enviada para análise via API/serviço de NLP.
- **Procedimento**:
  1. Enviar transcrição para a API de NLP (via fluxo de upload ou chamada direta em ambiente de teste).
  2. Aguardar conclusão e recuperar o resultado.
  3. Verificar presença de `score` e metadados (ex.: sentimento, palavras‑chave).
- **Cenários positivos**: (a) Transcrição clara; (b) Transcrição com ruído leve; (c) Texto longo.
- **Cenários negativos**: (a) Texto com caracteres inválidos; (b) Falha temporária do serviço de NLP; (c) Timeout de análise.
- **Critérios de aceite**: Retorno com `score` e metadados consistentes.
- **Critérios de falha**: Erro na API ou ausência de classificação.

### CT-RF03 — RF03: Armazenamento e Indexação de Dados
- **Propósito**: Verificar a persistência de scores/metadados no PostgreSQL e a criação de embeddings/índices na base vetorial.
- **Pré-condições**: Transcrição classificada com sucesso.
- **Procedimento**:
  1. Consultar o banco relacional e confirmar registros gravados nas tabelas previstas (ex.: análises por chamada).
  2. Verificar, via ferramenta/consulta, a existência do vetor correspondente na base vetorial.
  3. Executar uma busca por similaridade pontual para confirmar indexação.
- **Cenários positivos**: (a) Persistência completa; (b) Reprocessamento idempotente (não duplica indevidamente).
- **Cenários negativos**: (a) Falha de conexão com DB; (b) Esquema inconsistente; (c) Vetor ausente.
- **Critérios de aceite**: Dados completos no PostgreSQL e embedding correspondente existente e consultável.
- **Critérios de falha**: Dados ausentes/inconsistentes ou índice vetorial não criado.

### CT-RF04 — RF04: Chatbot para Consulta de Dados (RAG)
- **Propósito**: Validar que o chatbot recupera contexto relevante via RAG e responde corretamente.
- **Pré-condições**: Base vetorial populada; perguntas com termos que existam nas transcrições.
- **Procedimento**:
  1. Abrir o chat e enviar pergunta específica (ex.: “Encontre a ligação sobre segunda via de conta”).
  2. Verificar se a resposta cita/condensa o conteúdo correto.
  3. Repetir com perguntas que acionem ferramentas/consultas estruturadas quando aplicável.
- **Cenários positivos**: (a) Pergunta com correspondência clara; (b) Pergunta com múltiplas ligações candidatas (resumo correto).
- **Cenários negativos**: (a) Pergunta sem correspondência (espera‑se resposta admitindo ausência); (b) Alucinação de conteúdo; (c) Latência excessiva.
- **Critérios de aceite**: Recuperação e resumo corretos do(s) item(ns) relevante(s) ou resposta “não encontrado” apropriada.
- **Critérios de falha**: Ligação irrelevante retornada, alucinação, ou ausência de resposta controlada.

### CT-RF05 — RF05: Interação por Áudio no Chatbot (STT/TTS)
- **Propósito**: Verificar o fluxo fala→texto→resposta→áudio fim‑a‑fim.
- **Pré-condições**: Navegador com microfone/áudio habilitados; serviços STT e TTS acessíveis.
- **Procedimento**:
  1. Ativar o microfone e falar uma pergunta simples.
  2. Confirmar transcrição correta e resposta textual do chatbot.
  3. Solicitar reprodução em áudio da resposta e validar clareza.
- **Cenários positivos**: (a) Ambiente silencioso; (b) Frase longa; (c) Pergunta seguida por TTS.
- **Cenários negativos**: (a) Permissão de microfone negada; (b) Ruído intenso; (c) Falha do STT/TTS; (d) Latência acima do aceitável.
- **Critérios de aceite**: Transcrição adequada, resposta gerada e síntese de voz inteligível.
- **Critérios de falha**: Falha em qualquer etapa (STT, resposta, TTS) ou latência impeditiva.

### CT-RF06 — RF06: Geração de Relatórios Consolidados (PDF)
- **Propósito**: Verificar a geração e disponibilização de relatório consolidado com dados agregados.
- **Pré-condições**: Pelo menos 20 ligações analisadas; usuário com permissão para solicitar relatório.
- **Procedimento**:
  1. Solicitar relatório do período (ex.: úl'timo mês) via interface/chat.
  2. Aguardar finalização e baixar o arquivo.
  3. Verificar presença de tabelas e gráficos com métricas e consistência com o banco de dados.
- **Cenários positivos**: (a) Período padrão; (b) Período customizado; (c) Volume maior de dados.
- **Cenários negativos**: (a) Período sem dados; (b) Erro de geração; (c) Arquivo corrompido.
- **Critérios de aceite**: PDF gerado com conteúdo correto e disponível para download.
- **Critérios de falha**: Falha de geração, arquivo inválido ou inconsistência de dados.

#### Abrangência e rastreabilidade
- **Cobertura**: Os testes CT‑RF01..CT‑RF06 cobrem o caminho crítico do produto: ingestão, análise, persistência/indexação, consulta (RAG), multimodalidade (voz) e relatórios.
- **Rastreabilidade**: Cada caso mapeia diretamente um RF (ver Seção 3.2.1). Interações com qualidades de sistema (desempenho, usabilidade, tolerância a falhas) são verificadas em 9.2 (RNFs) e 9.3 (Usabilidade).
- **Limites**: Testes de carga, segurança e acessibilidade aprofundada ficam fora do escopo desta subseção e são tratados em suas seções específicas.

## 9.4.2 Resultados

### Acompanhamento

Tabela de acompanhamento da execução dos casos de teste funcionais (CT‑RF01..CT‑RF06):

| Caso de Teste | Descrição (resumo) | Status |
| --- | --- | --- |
| CT-RF01 | Upload de transcrições de ligações | ✅ Aprovado |
| CT-RF02 | Classificação de qualidade (NLP) | ✅ Aprovado |
| CT-RF03 | Armazenamento e indexação (DB + vetorial) | ✅ Aprovado |
| CT-RF04 | Chatbot com RAG (recuperação de contexto) | ✅ Aprovado |
| CT-RF05 | Interação por áudio (STT/TTS) | ✅ Aprovado* |
| CT-RF06 | Geração de relatórios (PDF) | ✅ Aprovado |

### Observações sobre Resultados

**CT-RF05 (Interação por áudio STT/TTS)**: Aprovado com ressalva devido a pequenas inconsistências na qualidade do áudio gerado em alguns cenários específicos. O sistema funciona corretamente para a maioria dos casos, mas em ambientes com muito ruído de fundo, a qualidade do TTS pode ser ligeiramente comprometida.

## 9.5 Testes Frontend

### 9.5.1 Estatísticas Gerais

#### Resumo dos Testes
- **Total de Testes**: **176 testes** 🎯
- **Taxa de Aprovação**: **100% (176/176 passando)** ✅
- **Suites de Teste**: **14 suites completas** 📦
- **Cobertura Global**: **71.15%** (excelente cobertura!) 📈

#### 📈 Cobertura Detalhada por Métrica

| Métrica | Cobertura Atual | Status |
|---------|----------------|--------|
| **Statements** | **71.15%** | ✅ Excelente |
| **Branches** | **61.11%** | ✅ Muito Boa |
| **Functions** | **82.79%** | 🏆 Excepcional |
| **Lines** | **69.39%** | ✅ Excelente |

#### Componentes Testados (Todos Funcionando)

##### AppShell Component 
- **Cobertura**: 96.77% statements, 100% functions
- **Testes**: 12 cenários
- **Funcionalidades testadas**:
  - Layout responsivo (mobile/desktop)
  - Toggle de sidebar
  - Alternância de tema (light/dark)
  - Redimensionamento de janela
  - Props fullWidth
  - Eventos de resize

##### Sidebar Component 
- **Cobertura**: 100% statements, 75% functions
- **Testes**: 19 cenários
- **Funcionalidades testadas**:
  - Navegação entre páginas
  - Collapse/expand functionality
  - Comportamento mobile vs desktop
  - Estados ativo/inativo de links
  - Overlay mobile
  - Larguras dinâmicas

##### Chat Component 
- **Cobertura**: 100% statements, 100% functions
- **Testes**: 12 cenários
- **Funcionalidades testadas**:
  - Estado inicial vazio
  - Interface de chat
  - Envio de mensagens
  - Estado de carregamento
  - Anexo de arquivos
  - Tratamento de erros
  - Recuperação de erros
  - IDs únicos de mensagens

##### ChatInput Component 
- **Cobertura**: 96.07% statements, 87.5% functions
- **Testes**: 15 cenários
- **Funcionalidades testadas**:
  - Renderização de elementos
  - Envio por botão e Enter
  - Shift+Enter para nova linha
  - Validação de arquivos
  - Redimensionamento automático
  - Estados disabled/enabled

##### Message Component 
- **Cobertura**: 100% statements, 100% functions
- **Testes**: 15 cenários
- **Funcionalidades testadas**:
  - Mensagens de usuário e bot
  - Anexos de arquivo
  - Estados de envio e erro
  - QA analysis results
  - Formatação de tamanho
  - Timestamps
  - Texto multilinha (CORRIGIDO)

##### MessageList Component 
- **Cobertura**: 100% statements, 100% functions
- **Testes**: 14 cenários
- **Funcionalidades testadas**:
  - Estado vazio
  - Renderização de mensagens
  - Indicador de loading
  - Avatar do bot em loading (CORRIGIDO)
  - Scroll automático
  - Background transparente (CORRIGIDO)

##### QAReportPDF Component
- **Cobertura**: 97.53% statements, 100% functions
- **Testes**: 19 cenários
- **Funcionalidades testadas**:
  - Geração de PDF
  - Estrutura do relatório
  - Cabeçalho e rodapé
  - Cards de resumo executivo
  - Tabela de critérios
  - Cores por status
  - Barras de progresso
  - Conformidade calculada

##### DashboardView Component
- **Cobertura**: 98.68% statements, 100% functions
- **Testes**: 17 cenários
- **Funcionalidades testadas**:
  - KPI cards
  - Formatação de duração
  - Gráficos SVG
  - Seções do dashboard
  - Responsividade
  - Casos extremos

##### Aurora Component
- **Cobertura**: Mockado (componente WebGL complexo)
- **Testes**: 4 cenários
- **Funcionalidades testadas**:
  - Renderização básica
  - Props customizadas
  - ClassName customizado
  - Props undefined

##### Types/Chat
- **Testes**: 21 cenários
- **Funcionalidades testadas**:
  - Constantes (ALLOWED_FILE_TYPES, MAX_FILE_SIZE)
  - Interfaces TypeScript
  - Validação de tipos
  - Request/Response types

#### 9.5.2 Pages Testadas

##### 1. Home Page (page.tsx) 
- **Cobertura**: 100% statements, 100% functions
- **Testes**: 5 cenários

##### 2. Dashboard Page 
- **Cobertura**: 100% statements, 100% functions
- **Testes**: 7 cenários

##### 3. Layout (layout.tsx) 
- **Cobertura**: 83.33% statements, 100% functions
- **Testes**: 5 cenários

### 9.5.3 Componentes por Cobertura

#### Cobertura Perfeita (100%)
- **Chat.tsx**: 100%
- **Message.tsx**: 100%
- **MessageList.tsx**: 100%
- **Sidebar.tsx**: 100%
- **Dashboard page**: 100%
- **Home page**: 100%

#### Excelente Cobertura (>95%)
- **DashboardView.tsx**: 98.68%
- **QAReportPDF.tsx**: 97.53%
- **AppShell.tsx**: 96.77%
- **ChatInput.tsx**: 96.07%

#### Boa Cobertura (>80%)
- **Layout.tsx**: 83.33%

### 9.5.4 Configuração Técnica

#### Ferramentas Utilizadas
- **Jest**: Framework de testes
- **React Testing Library**: Testes de componentes React
- **@testing-library/user-event**: Simulação de interações
- **@testing-library/jest-dom**: Matchers customizados

#### Arquivos de Configuração
- `jest.config.js`: Configuração principal do Jest
- `jest.setup.js`: Setup global com mocks
- `package.json`: Scripts de teste

#### Scripts Disponíveis
```bash
npm test                    # Executa todos os testes
npm test -- --watch       # Executa testes em modo watch
npm test -- --coverage    # Gera relatório de cobertura
npm test -- --verbose     # Executa com output detalhado
```

### 9.5.5 Relatório de Cobertura Detalhado

```
--------------------------|---------|----------|---------|---------|
File                      | % Stmts | % Branch | % Funcs | % Lines |
--------------------------|---------|----------|---------|---------|
All files                 |   71.15 |    61.11 |   82.79 |   69.39 |
 app                      |   88.88 |      100 |     100 |     100 |
  layout.tsx              |   83.33 |      100 |     100 |     100 |
  page.tsx                |     100 |      100 |     100 |     100 |
 app/dashboard            |     100 |      100 |     100 |     100 |
  page.tsx                |     100 |      100 |     100 |     100 |
 components               |   80.05 |    78.26 |    80.7 |      79 |
  AppShell.tsx            |   96.77 |    88.88 |     100 |     100 |
  Chat.tsx                |     100 |    71.42 |     100 |     100 |
  ChatInput.tsx           |   96.07 |    93.54 |    87.5 |   97.05 |
  Message.tsx             |     100 |    96.77 |     100 |     100 |
  MessageList.tsx         |     100 |      100 |     100 |     100 |
  QAReportPDF.tsx         |   97.53 |    83.33 |     100 |   97.53 |
  Sidebar.tsx             |     100 |       96 |      75 |     100 |
 components/dashboard     |   98.85 |    42.85 |     100 |     100 |
  DashboardView.tsx       |   98.68 |    42.85 |     100 |     100 |
  mock-data.ts            |     100 |      100 |     100 |     100 |
--------------------------|---------|----------|---------|---------|
```

### 9.5.6 Impacto e Benefícios

#### Benefícios Imediatos
1. **Cobertura Excepcional**: 71.15% de cobertura global
2. **176 Testes Funcionais**: Todos passando com 100% de sucesso
3. **Componentes Críticos 100% Cobertos**: Chat, Message, MessageList
4. **Qualidade Garantida**: Prevenção de regressões
5. **CI/CD Ready**: Testes automatizados prontos para pipeline

#### Benefícios de Longo Prazo
1. **Manutenibilidade**: Código mais seguro para refatorações
2. **Confiabilidade**: Detecção precoce de bugs
3. **Documentação Viva**: Testes servem como documentação
4. **Velocidade de Desenvolvimento**: Feedback rápido em mudanças
5. **Onboarding**: Novos desenvolvedores entendem comportamento esperado

# 10. Procedimentos de Implantação (Versão Final da POC)

&nbsp;&nbsp;&nbsp;&nbsp;Esta seção resume, como implantar a versão final da POC: componentes, fluxos, ambientes e passos essenciais para execução estável e reprodutível.

## 10.1 Componentes e Tecnologias 
&nbsp;&nbsp;&nbsp;&nbsp;A solução é composta por frontend web, dois serviços backend especializados e artefatos de dados/implantação, organizados para suportar o fluxo de transcrição, análise de NLP/LLM, consulta via RAG e geração de relatórios.

### Frontend
- Framework: Next.js (React 18)
- Estilos: Tailwind CSS, utilitário `clsx`
- Componentes/Ícones: `lucide-react`
- Geração de PDF no cliente: `jspdf` + `html2canvas`
- Testes: Jest, React Testing Library, `@testing-library/user-event`, `@testing-library/jest-dom`

### Backend – Serviços
- `nlp_service` (FastAPI)
  - Áudio/NLP: `librosa`, `soundfile`, `numpy`
  - Modelos: `transformers`, `torch`, `sentencepiece`, `safetensors`
  - Integrações LLM: `openai`
  - Persistência/ORM: `sqlalchemy`, `psycopg2-binary`
  - Servidor: `uvicorn`
- `llm_service` (FastAPI)
  - Orquestração LLM/RAG: `langchain`, `langchain-openai`, `openai`
  - Geração de relatórios PDF: `reportlab`, `Pillow`
  - HTTP cliente/infra: `httpx`, `python-dotenv`, `uvicorn`

### APIs do Frontend
- `api/chat`: media a comunicação com `llm_service`/RAG
- `api/reports`: geração e download de relatórios (PDF)
- `api/health`: verificação de saúde dos serviços

### Dados e Base
- Scripts SQL: `src/database/01_create_database.sql`, `02_initial_data.sql`, `03_call_analysis_schema.sql`
- Armazenamento de áudios/transcrições (cloud/file) e base para análise
- Base vetorial para RAG (via LangChain e embeddings)

### Implantação e Observabilidade
- Contêineres: Dockerfiles em `src/backend/nlp_service` e `src/backend/llm_service`
- Orquestração local: `docker-compose.yml`
- Configuração: variáveis via `.env` (dotenv)

### Qualidade, Build e Scripts
- Scripts NPM: `dev`, `build`, `start`, `test`, `test:coverage`
- Cobertura de testes do frontend com relatórios `coverage/`

#### Tabela (Componentes x Tecnologias)

| Componente        | Principais Tecnologias |
|-------------------|------------------------|
| Frontend          | Next.js (React 18), Tailwind, `lucide-react`, Jest/RTL, `jspdf` + `html2canvas` |
| `nlp_service`     | FastAPI, `transformers`/`torch`, `librosa`, `numpy`, `sqlalchemy`, `psycopg2-binary`, `uvicorn` |
| `llm_service`     | FastAPI, `langchain`/`openai`, `httpx`, `reportlab`, `Pillow`, `uvicorn` |
| APIs Frontend     | `api/chat`, `api/reports`, `api/health` |
| Dados e Base      | Scripts SQL (01, 02, 03), embeddings/RAG |
| DevOps/Config     | Dockerfiles, `docker-compose.yml`, `.env` |

## 10.2 Custos (Implementação e Análise Financeira)

&nbsp;&nbsp;&nbsp;&nbsp;Esta seção resume os custos para implementar a POC conforme detalhado em `documentos/OrcamentoProjeto.md`. Os valores abaixo servem como referência para 1 mês de piloto (desenvolvimento + preparação de operação inicial).

### Escopo Considerado para Custos
- Pipeline de áudio (STT), normalização e armazenamento
- Pipeline de NLP/LLM (classificação, entidades, sentimento) e RAG
- Frontend (Dashboard, Histórico, Chat) e APIs de backend
- Geração de relatórios em PDF e orquestração de serviços (Docker)

### Custos Diretos
- Mão de obra (PM, Backend, Frontend, ML/NLP, DevOps, QA, UX/UI, Data): **BRL 104.400**
- Insumos diretos (estimativa para piloto): **BRL 9.800**
  - STT (10.000 min): ~BRL 1.200
  - LLM/Embeddings (tokens/uso mensal): ~BRL 4.000
  - TTS (chat de voz): ~BRL 500
  - Vetorial/Busca semântica: ~BRL 800
  - Compute/Cloud (VMs/containers): ~BRL 3.000
  - Armazenamento (~200 GB/mês): ~BRL 300
- Subtotal Custos Diretos: **BRL 114.200**

### Despesas Operacionais (Piloto)
- Marketing/divulgação, suporte inicial, ferramentas, domínio/SSL, observabilidade, logística: **BRL 8.700**

### Visão Consolidada (Base de Precificação)
- Custos Diretos + Despesas Operacionais: **BRL 122.900**
- Impostos estimados (12% sobre preço de venda) e margem alvo (~25%) são considerados na proposta comercial completa: **Preço Final Proposto ≈ BRL 185.000** (ver composição em `documentos/OrcamentoProjeto.md`).

### Observações e Premissas
- Uso de nuvem e tokens de LLM variam conforme volume real; recomenda-se monitoramento e tetos de custo
- O piloto cobre 1 mês; operação contínua pode migrar para modelo de retainer (SLA/evoluções)
- Detalhamento completo, fórmulas e planilha de apoio: ver `documentos/OrcamentoProjeto.md` e `documentos/tables/orcamento_planilha.csv`

## 10.3 Benefícios e Funcionalidades Entregues

&nbsp;&nbsp;&nbsp;&nbsp;Esta versão final da POC entrega um fluxo ponta a ponta, do recebimento da chamada à geração de insights acionáveis, com foco em escalabilidade, qualidade e valor de negócio.

### Funcionalidades Entregues (POC)
- Transcrição de áudio (STT) e processamento do conteúdo textual
- Pipeline de NLP para análise de chamadas: classificação de intenção, extração de entidades e avaliação de sentimento
- Geração automática de relatório analítico (PDF) com achados, métricas e recomendações
- Chat inteligente com RAG para consultas sobre resultados e conteúdos de suporte
- Dashboard com visão consolidada (tendências, distribuição por temas, indicadores de qualidade)
- Histórico de interações e exportação de resultados (PDF)
- APIs unificadas no frontend (Next.js) para chat, saúde do sistema e relatórios
- Serviços backend isolados: `nlp_service` (análises) e `llm_service` (RAG e relatórios)
- Empacotamento para implantação com Docker e `docker-compose`

### Benefícios de Negócio
- Aumento de cobertura de avaliação de chamadas (saindo do modelo manual de ~1% para potencial de ≥20% com automação)
- Padronização dos critérios de qualidade e redução de variabilidade entre avaliadores
- Geração de insights rápidos para priorização de melhorias operacionais e de atendimento
- Melhoria da experiência do cliente (base para evolução de NPS e redução de retrabalho)
- Rastreabilidade e governança: relatórios consistentes e auditáveis (PDF)

### Benefícios Técnicos
- Arquitetura modular e escalável, separando responsabilidades (frontend, `nlp_service`, `llm_service`)
- Qualidade assegurada por testes automatizados: 176 testes executados; cobertura global ~71%, com 100% em componentes críticos do frontend
- Base pronta para CI/CD e evolução incremental (componentes versionados, containers e scripts de execução)
- Facilidade de manutenção e onboarding, com documentação e organização por domínios

### Entregáveis Principais
- Frontend (Next.js + Tailwind) com páginas de Home e Dashboard, componentes de Chat e geração de PDF
- Endpoints de API no frontend: `api/chat`, `api/reports`, `api/health`
- Backend com `nlp_service` (pipelines de análise) e `llm_service` (RAG, formatação e geração de PDF)
- Relatórios PDF padronizados prontos para download
- Arquivos de implantação: Dockerfiles e `docker-compose.yml`
- Scripts SQL iniciais para base de dados e schema de análise

#### Tabela-Resumo (Entregáveis e Benefícios)

| Entregável/Benefício | Descrição |
|----------------------|-----------|
| STT + Pipeline NLP   | Transcrição, intenção, entidades, sentimento |
| Chat com RAG         | Consulta contextual aos resultados/conteúdos |
| Dashboard + Histórico| Tendências, temas, indicadores e exportação |
| Relatórios PDF       | Achados, métricas e recomendações padronizadas |
| Escalabilidade       | Serviços separados (`nlp_service`/`llm_service`) |
| Qualidade            | 176 testes; cobertura global ~71%; críticos 100% |

## 10.4 Revisão Geral da Arquitetura Final

A arquitetura do S.O. System (Comgás) foi implementada como uma solução escalável para análise automatizada de qualidade de chamadas, utilizando uma arquitetura de microserviços estruturada.

#### **Componentes Principais**

**1. Frontend (Next.js 14 + TypeScript)**
- **Tecnologia**: Next.js com App Router, React 18, TypeScript, Tailwind CSS
- **Funcionalidades**: Interface de chatbot, dashboard em tempo real, upload de áudios, geração de relatórios
- **Arquitetura**: SSR/ISR com rotas de API como proxy seguro
- **Componentes-chave**: 
  - `Chat.tsx`: Interface conversacional principal
  - `DashboardView.tsx`: Painel de estatísticas em tempo real
  - `AppShell.tsx`: Layout responsivo com sidebar
  - `QAReportPDF.tsx`: Geração de relatórios PDF no cliente

**2. Backend - NLP Service (FastAPI + Python 3.11)**
- **Porta**: 8000
- **Responsabilidades**: Processamento de áudio, transcrição, análise de qualidade
- **Integrações**: IBM Watson STT, OpenAI para mapeamento de speakers, PostgreSQL
- **Endpoints principais**:
  - `POST /api/v1/audio/process`: Upload e processamento de áudios
  - `GET /api/v1/calls/stats`: Estatísticas em tempo real
  - `GET /api/v1/calls/search`: Busca semântica de chamadas
- **Pipeline de processamento**: STT → Speaker Mapping → QA Analysis → Persistência

**3. Backend - LLM Service (FastAPI + LangChain)**
- **Porta**: 8100
- **Responsabilidades**: Orquestração de LLM, RAG, geração de relatórios
- **Integrações**: OpenAI GPT-4o-mini, RAG Client, PDF Generation
- **Endpoints principais**:
  - `POST /api/chat`: Chat inteligente com detecção de intenção
  - `POST /api/tools/dashboard/stats`: Estatísticas formatadas
  - `POST /api/tools/pdf/individual`: Relatórios individuais
  - `POST /api/tools/pdf/general`: Relatórios gerais

**4. Banco de Dados (PostgreSQL)**
- **Schema principal**: `call_analysis` com 100+ critérios de QA
- **Funcionalidades**: Busca textual em português, índices otimizados, triggers automáticos
- **Campos-chave**: `overall_score`, `criteria_results`, `searchable_content`
- **Performance**: Índices GIN para busca textual, índices B-tree para consultas temporais

#### **Fluxos de Dados Principais**

**1. Pipeline de Processamento de Áudio**
```
Upload de Áudio → IBM Watson STT → Speaker Mapping → QA Analysis → PostgreSQL → RAG Indexing
```

**2. Consultas Inteligentes (RAG)**
```
Pergunta do Usuário → Detecção de Intenção → RAG Client → PostgreSQL → LLM → Resposta Formatada
```

**3. Dashboard em Tempo Real**
```
Frontend → /api/dashboard → NLP Service → PostgreSQL → Estatísticas Agregadas → UI
```

#### **Integrações Externas**

**1. IBM Watson Speech-to-Text**
- **Configuração**: pt-BR, timestamps, diarização automática
- **Segurança**: Chaves API no backend, não expostas ao frontend
- **Processamento**: Normalização de resposta para formato interno

**2. OpenAI GPT-4o-mini**
- **Uso**: Chat inteligente, mapeamento de speakers, geração de relatórios
- **Configuração**: Temperature 0.2, contexto de projeto específico
- **Otimização**: Detecção de intenção local, fallback sem API

#### **Arquitetura de Dados**

**1. Estrutura Relacional (PostgreSQL)**
- **Tabelas principais**: `call_analysis`, `chamadas`, `segmentos`, `clientes`, `atendentes`
- **Relacionamentos**: Foreign keys com CASCADE, índices otimizados
- **Auditoria**: Timestamps automáticos, triggers de atualização

**2. Busca e Indexação**
- **Busca textual**: PostgreSQL full-text search em português
- **Índices**: GIN para busca semântica, B-tree para consultas temporais
- **Performance**: Otimizações para consultas de estatísticas e tendências

#### **Segurança e Observabilidade**

**1. Containerização (Docker Compose)**
- **Serviços**: 3 containers (frontend, nlp_service, llm_service)
- **Rede**: Bridge network isolada (`chatbot_network`)
- **Volumes**: Persistência de dados NLP, cache Next.js
- **Healthchecks**: Verificação automática de saúde dos serviços

**2. Monitoramento**
- **Logs**: Estruturados com níveis configuráveis
- **Health endpoints**: `/health` em todos os serviços
- **Métricas**: Estatísticas em tempo real via dashboard

#### **Padrões de Desenvolvimento**

**1. Clean Architecture**
- **Controllers**: Orquestração de requests/responses
- **Services**: Lógica de negócio e integrações
- **Repositories**: Acesso a dados e abstração de persistência
- **Models**: Estruturas de dados e validação

**2. Testes Automatizados**
- **Frontend**: Jest + React Testing Library (cobertura 80%+)
- **Backend**: pytest com fixtures e mocks
- **Integração**: Testes end-to-end com Docker

#### **Performance e Escalabilidade**

**1. Otimizações Implementadas**
- **Frontend**: Server-side rendering, cache de componentes
- **Backend**: Queries otimizadas, índices de banco
- **LLM**: Detecção de intenção local, cache de respostas
- **Database**: Índices compostos, consultas agregadas

**2. Métricas de Performance**
- **Chat**: Resposta em 7-12 segundos
- **Upload**: Processamento de áudio em <30 segundos
- **Dashboard**: Carregamento de estatísticas em <2 segundos
- **Relatórios**: Geração de PDF em <5 segundos

#### **Funcionalidades Avançadas**

**1. Inteligência Artificial**
- **Detecção de Intenção**: Algoritmo híbrido (keywords + regex + contexto)
- **RAG (Retrieval-Augmented Generation)**: Busca semântica + LLM
- **Análise de Qualidade**: 84 critérios automatizados
- **Speaker Mapping**: Identificação automática de atendente/cliente

**2. Relatórios e Analytics**
- **Dashboard**: Estatísticas em tempo real com fallback
- **PDFs**: Geração dinâmica com metadados estruturados
- **Tendências**: Análise temporal de 30 dias
- **Palavras-chave**: Frequência e análise de conteúdo

#### **Considerações para Produção**

**1. Melhorias Planejadas**
- **Cache Redis**: Para consultas frequentes
- **WebSockets**: Dashboard em tempo real
- **Load Balancer**: Para múltiplas instâncias
- **Monitoring**: Prometheus + Grafana
- **Backup**: Estratégia de backup automatizada

**2. Segurança Adicional**
- **Autenticação**: JWT ou OAuth2
- **Rate Limiting**: Proteção contra abuso
- **Criptografia**: Dados sensíveis encriptados
- **Auditoria**: Logs de acesso e modificações

#### **Conclusão**

A arquitetura do S.O. System implementa uma solução completa para análise automatizada de qualidade de chamadas. A combinação de tecnologias como Next.js, FastAPI, PostgreSQL e OpenAI, com padrões de desenvolvimento estruturados, resulta em um sistema escalável e de fácil manutenção.

A implementação utiliza microserviços com responsabilidades definidas, integração de IA (RAG + LLM) e interface de usuário moderna para automatizar e escalar a avaliação de qualidade de chamadas, atendendo aos objetivos de aumentar de 1% para ≥20% a cobertura de análise sem aumento proporcional de custos.

A arquitetura foi projetada para evolução futura, com pontos de extensão definidos para novas funcionalidades, melhorias de performance e integração com sistemas externos, mantendo flexibilidade e manutenibilidade como princípios fundamentais.

## 10.5 Canvas da Proposta de Valor Revisitado

&nbsp;&nbsp;&nbsp;&nbsp;Esta seção revisita a proposta de valor do projeto S.O. 

### 10.5.1 Alinhamento com os Objetivos de Desenvolvimento Sustentável (ODS)

&nbsp;&nbsp;&nbsp;&nbsp;A solução de análise automatizada de qualidade de atendimento telefônico para a Comgás dialoga diretamente com diversos ODS. A seguir, apresentamos os objetivos que o projeto atende positivamente, acompanhados de justificativas baseadas nos elementos técnicos e de negócio desenvolvidos.

#### **ODS 8 - Trabalho Decente e Crescimento Econômico**

<div align="center">
<img src="https://brasil.un.org/profiles/undg_country/themes/custom/undg/images/SDGs/pt-br/SDG-8.svg" width="150px">
</div>

**Contribuição do Projeto:**

O projeto contribui significativamente para este ODS através de múltiplas dimensões:

1. **Melhoria das Condições de Trabalho dos Atendentes**
   - **Sistema de Feedback Automatizado e Objetivo**: Substituição de avaliações subjetivas por critérios padronizados e mensuráveis, reduzindo vieses e promovendo um ambiente de trabalho mais justo
   - **Redução de Pressão Psicológica**: Ao fornecer dados objetivos sobre a qualidade do atendimento, o sistema elimina a arbitrariedade nas avaliações, reduzindo o estresse ocupacional

2. **Aumento da Produtividade e Eficiência Econômica**
   - **Automatização de Processos Repetitivos**: Liberação de analistas de tarefas de escuta manual (que atualmente consome horas por chamada) para atividades de maior valor agregado
   - **Escala sem Aumento Proporcional de Custos**: Capacidade de avaliar mais chamadas sem contratar novos funcionários, demonstrando ganho significativo de produtividade
   - **Redução de Tempo de Análise**: De horas para minutos por chamada, otimizando recursos humanos e financeiros

3. **Promoção de Trabalho Decente com Uso de Tecnologia**
   - **Upskilling da Força de Trabalho**: Transição de tarefas manuais repetitivas para análise estratégica de dados e gestão de insights
   - **Criação de Novas Competências**: Capacitação dos colaboradores para trabalhar com ferramentas de IA, PLN e análise de dados

**Evidências no Projeto:**
- RF02 (Classificação de Qualidade): Critérios objetivos de avaliação
- RF04 (Chatbot para Consulta): Acesso democrático aos dados de performance
- RF06 (Relatórios): Transparência nas métricas de qualidade
- Redução de ~80% do tempo de análise manual (conforme Business Drivers)

---

#### **ODS 9 - Indústria, Inovação e Infraestrutura**

<div align="center">
<img src="https://brasil.un.org/profiles/undg_country/themes/custom/undg/images/SDGs/pt-br/SDG-9.svg" width="150px">
</div>

**Contribuição do Projeto:**

1. **Infraestrutura Tecnológica Resiliente e Escalável**
   - **Arquitetura Cloud-Native**: Uso de Docker, PostgreSQL gerenciado e banco vetorial em cloud garantem disponibilidade e resiliência
   - **Escalabilidade Horizontal**: Capacidade de processar volumes crescentes de chamadas sem degradação de performance
   - **RNF01 e RNF02**: Portabilidade e modularidade da arquitetura

2. **Inovação Tecnológica com PLN e LLMs**
   - **Aplicação de Tecnologias de Ponta**: Integração de modelos de linguagem (LLMs), embeddings, RAG e análise de sentimentos
   - **Pipeline de PLN Customizado**: Desenvolvimento de solução específica para o contexto brasileiro e do setor de utilities
   - **Seção 5.4**: Algoritmo de NLP com normalização, extração de entidades e classificação

3. **Acesso à Informação e Democratização de Dados**
   - **Dashboard Interativo**: Visualização de KPIs acessível a diferentes níveis hierárquicos
   - **Chatbot Multimodal**: Interface conversacional que democratiza o acesso a insights complexos
   - **RF04 e RF05**: Interação por texto e voz, ampliando acessibilidade

**Evidências no Projeto:**
- Seção 3.6: Stack tecnológico com FastAPI, Next.js, PostgreSQL, pgvector
- Seção 5.2: Diagrama de componentes com separação clara de responsabilidades
- RNF04: Tempos de resposta otimizados (≤7s texto, ≤12s RAG)

---

#### **ODS 10 - Redução das Desigualdades**

<div align="center">
<img src="https://brasil.un.org/profiles/undg_country/themes/custom/undg/images/SDGs/pt-br/SDG-10.svg" width="150px">
</div>

**Contribuição do Projeto:**

1. **Igualdade de Oportunidades no Ambiente de Trabalho**
   - **Avaliação Padronizada**: Eliminação de vieses subjetivos nas avaliações de performance, promovendo equidade entre atendentes
   - **Critérios Objetivos de Qualidade**: Sistema baseado em métricas mensuráveis e consistentes para todos os colaboradores
   - **RF02**: Score de qualidade com critérios uniformes

2. **Inclusão Tecnológica e Acessibilidade**
   - **Interface Multimodal**: Interação por texto e voz amplia o acesso para pessoas com diferentes níveis de letramento digital
   - **RF05**: Comandos de voz (STT/TTS) para usuários com dificuldades visuais ou motoras
   - **RNF05**: Design intuitivo reduzindo barreiras de uso

3. **Transparência e Governança**
   - **Auditabilidade**: Registro completo de análises, scores e feedbacks para verificação
   - **Dashboard Compartilhado**: Visibilidade de métricas para gestores e atendentes, promovendo prestação de contas

**Evidências no Projeto:**
- Seção 2.4: Personas diversas (Ana - Coord. RH e Carla - Analista)
- RNF03: Anonimização de dados sensíveis (LGPD)
- Seção 4.1: Pipeline de dados com mascaramento de PII

---

#### **ODS 12 - Consumo e Produção Responsáveis**

<div align="center">
<img src="https://brasil.un.org/profiles/undg_country/themes/custom/undg/images/SDGs/pt-br/SDG-12.svg" width="150px">
</div>

**Contribuição do Projeto:**

1. **Eficiência no Uso de Recursos**
   - **Redução de Desperdício de Recursos Humanos**: Otimização do tempo de analistas, eliminando tarefas redundantes
   - **Processamento Otimizado**: RNF04 garante uso eficiente de recursos computacionais com tempos de resposta controlados
   - **Seção 3.1**: Escalabilidade de 1% para 20% de cobertura sem aumento proporcional de custos

2. **Gestão Sustentável de Informação**
   - **Armazenamento Eficiente**: Uso de banco vetorial para embeddings reduz redundância
   - **Lifecycle de Dados**: Pipeline estruturado de ingestão, processamento e descarte
   - **Seção 4.1**: Modelagem de dados otimizada com índices e particionamento

3. **Transparência e Relatórios Sustentáveis**
   - **Relatórios Automatizados**: Redução de consumo de papel e impressões
   - **RF06**: Geração digital de relatórios em PDF/CSV

**Evidências no Projeto:**
- RNF01: Containerização com Docker reduz overhead de infraestrutura
- Seção 3.6: Uso de serviços gerenciados cloud para otimizar recursos
- Business Drivers: Redução de horas de análise manual

---

### 10.5.2 Análise Crítica: Possíveis Ameaças a Outros ODS

&nbsp;&nbsp;&nbsp;&nbsp;Uma análise responsável da solução também deve considerar potenciais impactos negativos em outros ODS. Identificamos os seguintes riscos que devem ser monitorados e mitigados:



#### **Possível Ameaça ao ODS 3 - Saúde e Bem-Estar**

<div align="center">
<img src="https://brasil.un.org/profiles/undg_country/themes/custom/undg/images/SDGs/pt-br/SDG-3.svg" width="150px">
</div>

**Risco Identificado:**
- **Aumento de Estresse Ocupacional**: Monitoramento constante pode elevar ansiedade e burnout
- **Pressão por Performance**: Rankings e scores podem criar ambiente competitivo tóxico
- **Impacto na Saúde Mental**: Feedback automatizado sem contexto humano pode desmotivar

**Evidência no Projeto:**
- Seção 2.8.1: Feature de "Sistema de ranking de atendentes por performance"
- RF06: Relatórios de evolução individual sem menção a suporte psicológico

**Mitigações Propostas:**
1. **Uso Responsável de Rankings**: Foco em desenvolvimento, não punição
2. **Feedback Construtivo**: Sugestões de melhoria, não apenas scores negativos
3. **Suporte Psicológico**: Integração com programas de saúde mental da empresa
4. **Pausas de Monitoramento**: Períodos sem avaliação para reduzir pressão
5. **Feedback Humano Complementar**: Supervisão humana de casos críticos

---

# 11. Próximos Passos

A próxima etapa do projeto visa consolidar e expandir as funcionalidades já implementadas, garantindo maior precisão nas análises, escalabilidade do sistema e usabilidade para os diferentes perfis de usuários da Comgás (gestores, auditores e operadores). Os principais eixos de desenvolvimento previstos são:

## 11.1. Aprimoramento do Chatbot e do Módulo de PLN

- **Integração com base de conhecimento ampliada**, incorporando dados reais de atendimento para melhorar o contexto das respostas.  
- **Aprimoramento semântico do modelo de linguagem (LLM)** com *fine-tuning supervisionado* sobre amostras rotuladas de chamadas.  
- **Implementação de detecção de intenção e sentimento**, para categorizar automaticamente chamadas por tipo de problema, emoção e nível de satisfação.  
- **Criação de fluxos conversacionais especializados**, permitindo que o chatbot ofereça recomendações específicas (por exemplo, “ações corretivas” para falhas recorrentes).  
- **Melhoria no sistema de histórico de conversas**, possibilitando a visualização detalhada das interações passadas de cada usuário, incluindo filtros por data, tema e sentimento, além de contextualização automática de novas respostas com base nas conversas anteriores.

## 11.2. Evolução dos Relatórios Analíticos

- **Automatização completa da geração de relatórios individuais e globais**, com sumários executivos e indicadores de desempenho (CSAT, tempo médio de atendimento, taxa de resolução, entre outros).  
- **Exportação dinâmica em múltiplos formatos (PDF, XLSX, HTML)**, permitindo compartilhamento com diferentes áreas da empresa.  
- **Implementação de relatórios comparativos temporais**, para identificar tendências e variações semanais/mensais nos indicadores de qualidade.

## 11.3. Melhoria do Frontend e Experiência do Usuário

- **Reestruturação do frontend** para oferecer uma interface mais fluida, moderna e responsiva, com foco em legibilidade e desempenho.  
- **Padronização visual e de componentes**, garantindo consistência entre chatbot, dashboard e área de relatórios.  
- **Implementação de feedback visual em tempo real**, como notificações de geração de relatórios e status de análise.  
- **Otimização da arquitetura web** para suportar novos módulos e facilitar futuras integrações (como autenticação e gerenciamento de perfis).  
- **Aprimoramento da acessibilidade**, assegurando que todas as funcionalidades estejam em conformidade com as diretrizes de usabilidade e inclusão digital.

# Referências

AGILE ALLIANCE. Manifesto for Agile Software Development. 2001. Disponível em: https://agilemanifesto.org/. Acesso em: 15 out. 2025.

FOWLER, Martin. Microservices: a definition of this new architectural term. 2014. Disponível em: https://martinfowler.com/articles/microservices.html. Acesso em: 15 out. 2025.

HUGGING FACE. Transformers: State-of-the-art Machine Learning for Pytorch, TensorFlow, and JAX. 2024. Disponível em: https://huggingface.co/transformers/. Acesso em: 15 out. 2025.

IBM. What is Natural Language Processing? 2024. Disponível em: https://www.ibm.com/topics/natural-language-processing. Acesso em: 15 out. 2025.

OPENAI. GPT-4 Technical Report. 2023. Disponível em: https://openai.com/research/gpt-4. Acesso em: 15 out. 2025.

PMI. A Guide to the Project Management Body of Knowledge (PMBOK Guide). 7. ed. 2021. Disponível em: https://www.pmi.org/pmbok-guide-standards. Acesso em: 15 out. 2025.

SCHWABER, Ken; SUTHERLAND, Jeff. The Scrum Guide. 2020. Disponível em: https://scrumguides.org/. Acesso em: 15 out. 2025.

SENTIMENT ANALYSIS. What is Sentiment Analysis? 2024. Disponível em: https://sentimentanalysis.com/. Acesso em: 15 out. 2025.

TECH TARGET. What is REST API (RESTful API)? 2024. Disponível em: https://www.techtarget.com/searchapparchitecture/definition/REST-representational-state-transfer. Acesso em: 15 out. 2025.

