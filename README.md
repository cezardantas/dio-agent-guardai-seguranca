# GuardAI — Especialização do DIO Agent em Cibersegurança e AppSec

Projeto final desenvolvido para o Bootcamp **Santander - Cibersegurança do Zero à Prática (DIO)**, evoluindo o [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para atuar como um mentor de **Cibersegurança / AppSec (Blue Team)** — sem treinar nenhum modelo, apenas por meio de engenharia de contexto, skills e base de conhecimento em Markdown.

---

## 🎯 Especialização Criada e Motivação

O objetivo foi transformar o agente em um analista defensivo que **nunca entrega respostas prontas nem sugere comandos antes de entender o contexto** (ambiente, exposição, autenticação e criticidade dos dados). Assim, ele conduz o estudante pela triagem real de risco usada no mercado de segurança.

### Melhoria Escolhida
- **Padronização da saída de análise:** toda avaliação de vulnerabilidade gera sempre a mesma tabela estruturada com **Vulnerabilidade, Pilares CID afetados, Impacto, Probabilidade, Severidade e técnica MITRE ATT&CK**, facilitando a comparação entre casos e a priorização de correções.

---

## 📁 Arquivos Criados e Alterados

| Arquivo | Tipo | Descrição |
| :--- | :--- | :--- |
| `skills/vulnerability-analysis/SKILL.md` | **Criado** | Roteiro defensivo da skill (com frontmatter `name` e `description`), levantamento obrigatório de contexto, tabela padronizada de severidade e orientação de mitigação/reteste. |
| `skills/vulnerability-analysis/README.md` | **Criado** | Documentação humana explicando o propósito da skill e exemplos de uso. |
| `agent/knowledge/security-basics.md` | **Criado** | Base conceitual com vulnerabilidade, ameaça, risco, tabela da Tríade CID, matriz de severidade (Impacto × Probabilidade) e boas práticas defensivas. |
| `agent/persona.md` | **Alterado** | Adicionada a seção *Postura em Cibersegurança (AppSec e Blue Team)*. |
| `AGENTS.md` | **Alterado** | Inclusão de `security-basics.md` na Base de Conhecimento e de `vulnerability-analysis` na tabela de Skills. |
| `app.py` | **Criado** | Script de laboratório em Python/SQLite usado para testar detecção de SQL Injection e validar a correção via consulta parametrizada. |

---

## ▶️ Como Rodar o Agente no Harness

1. Clone ou baixe este repositório:
   ```bash
   git clone https://github.com/cezardantas/dio-agent-guardai-seguranca.git
   ```
2. Abra a pasta raiz do projeto (onde está o `AGENTS.md`) em um harness compatível — como o **Google Antigravity** (utilizado neste projeto) ou o **Hermes** via terminal na pasta do projeto.
3. Converse naturalmente pedindo análises de código (ex.: `app.py`) ou cenários de infraestrutura de laboratório.

---

## 📸 Evidências dos Testes em Laboratório

### 1. Análise AppSec do `app.py` vulnerável (SQL Injection + MITRE ATT&CK T1190)
![Análise do app.py vulnerável](./images/01-analise-app-vulneravel.png)

### 2. Correção com consulta parametrizada e reteste de validação
![Reteste após correção parametrizada](./images/02-reteste-corrigido.png)

### 3. Teste de cenário (Ubuntu exposto com SSH) — Perguntas de contexto antes de agir
![Agente perguntando contexto antes de sugerir comandos](./images/03-cenario-contexto.png)
