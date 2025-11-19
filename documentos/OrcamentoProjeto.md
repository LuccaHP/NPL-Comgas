<Table>
  <tr>
    <td><a href= "https://www.comgas.com.br/"><img src="img/section1/logo-comgas.png" alt="Comgás" border="0"></td>
    <td>
      <a href= "https://www.inteli.edu.br/"><img src="img/section1/logo-Inteli.png" alt="Inteli - Instituto de Tecnologia e Liderança" border="0"></a>
    </td>
  </tr>
</table>

# Orçamento do Projeto – S.O. System

## 5.1 Escopo do Projeto

Entrega de solução para análise automatizada de qualidade de atendimento telefônico com:
- Pipeline de áudio com STT, normalização e armazenamento.
- Módulo de NLP/LLM para avaliação de critérios e geração de insights.
- Chatbot (texto/voz) e relatórios automatizados.
- Base vetorial (RAG) para consultas.
- Frontend web (dashboard, histórico, chat) e backend com APIs.
- Deploy containerizado, monitoração básica e documentação de operação.

## 5.2 Custos do Projeto – Horas e Insumos Diretos

### Horas por Função

| Função               | Horas | R$/h | Custo (BRL) |
|----------------------|------:|-----:|------------:|
| Product Manager      |    80 |  150 |      12.000 |
| Backend Engineer     |   160 |  140 |      22.400 |
| Frontend Engineer    |   120 |  130 |      15.600 |
| ML/NLP Engineer      |   140 |  170 |      23.800 |
| DevOps Engineer      |    60 |  150 |       9.000 |
| QA Engineer          |    80 |  110 |       8.800 |
| UX/UI Designer       |    60 |  120 |       7.200 |
| Data Engineer        |    40 |  140 |       5.600 |
| **Subtotal Mão de Obra** |      |      | **104.400** |

<div align="center">
<sub>Figura 5.2.1 - Horas por Função</sub><br>
<img src="img/budget/horasdev.png" width="100%"><br>
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>

### Insumos Diretos

| Item                                   | Quantidade/Assumção           | Custo (BRL) |
|----------------------------------------|-------------------------------|------------:|
| STT IBM Watson (minutos de áudio)      | 10.000 min                    |       1.200 |
| LLM/Embeddings (tokens/uso mensal)     | Piloto e processamento        |       4.000 |
| TTS (se aplicável ao chatbot de voz)   | Uso básico no piloto          |         500 |
| Vetorial/Busca Semântica               | Instância/serviço             |         800 |
| Compute/Cloud (1 mês piloto)           | VMs/containers                 |       3.000 |
| Armazenamento (áudios/transcrições)    | ~200 GB/mês                   |         300 |
| **Subtotal Insumos Diretos**           |                               | **9.800**   |

> Total Custos Diretos: **BRL 114.200**

## 5.3 Despesas Operacionais Estimadas

| Despesa                          | Premissa                          | Custo (BRL) |
|----------------------------------|-----------------------------------|------------:|
| Marketing e divulgação           | Materiais e ações iniciais        |       3.000 |
| Atendimento e suporte            | 1º mês de operação piloto         |       2.500 |
| Ferramentas administrativas      | Git, design, gestão               |       1.200 |
| Domínio e certificados           | Registro + SSL                    |         200 |
| Observabilidade/Logs/APM         | Plano básico                      |         800 |
| Reuniões/locomoção               | Deslocamentos e workshops         |       1.000 |
| **Total Despesas Operacionais**  |                                   | **8.700**   |

## 5.4 Carga Tributária Estimada

- Alíquota única estimada: **12%** sobre o preço de venda (simulação de regime Simples/serviços).
- Justificativa: estimativa macro para proposta; ajustar conforme regime fiscal no contrato.

## 5.5 Margem de Lucro Desejada

- Margem alvo: **25%** sobre (Custos Diretos + Despesas Operacionais + Impostos).
- Justificativa: posicionamento consultivo com risco técnico (IA/integrações) e garantia de sustentação do time.

## 5.6 Preço Final do Projeto

Premissas de cálculo:
- Custos Diretos (CD) = 114.200
- Despesas Operacionais (DO) = 8.700
- Base antes de impostos (B) = CD + DO = 122.900
- Impostos (12% sobre preço de venda). Para precificar de forma direta, aplicamos markup para repassar impostos e margem:

Cálculo por aproximação (iterativo simplificado) para preço final (PF):
- Alvo sem impostos e margem: 122.900
- Acrescentando margem 25% sobre base + impostos, o preço final proposto é arredondado para facilitar negociação.

<div align="center">
<sub>Figura 5.6.1 - Horas por Função</sub><br>
<img src="img/budget/composicao.png" width="100%"><br>
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>

### Proposta Comercial

| Componente                         | Valor (BRL) |
|------------------------------------|------------:|
| Custos Diretos                     |     114.200 |
| Despesas Operacionais              |       8.700 |
| Subtotal antes de impostos         |     122.900 |
| Impostos estimados (12% s/ venda)  |      24.600 |
| Margem de lucro (aprox. 25%)       |      37.500 |
| **Preço Final Proposto**           | **185.000** |

Notas:
- O imposto é aqui apresentado como provisão para tornar o preço final realista; no contrato, incidirá conforme regime aplicável.
- O preço final cobre 1 mês de piloto e entrega dos artefatos; operação contínua pode ser contratada como retainer mensal (SLA, evoluções).

## Anexos

- Planilha de apoio: `documentos/tables/orcamento_planilha.csv`
- Diretrizes tributárias: ver `documentos/GestaoConfiguracao.md` seção 9.
- Escopo e custos detalhados: ver `documentos/GestaoProjeto.md` seções 1–3.


