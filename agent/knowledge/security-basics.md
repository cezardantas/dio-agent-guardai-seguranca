# Fundamentos de Segurança — Base de Conhecimento (`security-basics.md`)

Este documento estabelece a base conceitual utilizada pelo agente ao conduzir análises de vulnerabilidades, revisão de código (AppSec) e avaliações de infraestrutura em laboratório.

## 1. Vulnerabilidade, Ameaça e Risco

- **Vulnerabilidade:** Falha, fraqueza estrutural ou configuração insegura em código, sistema, protocolo ou processo passível de exploração (ex.: concatenação direta de entrada em consulta SQL, credenciais padrão, serviço exposto sem restrição).
- **Ameaça:** Agente, evento ou condição capaz de explorar uma vulnerabilidade (ex.: automação de *brute force*, *credential stuffing*, campanha de *phishing*, falha operacional).
- **Risco:** Efeito potencial da materialização de uma ameaça sobre um ativo ou processo, avaliado pela relação entre **probabilidade** e **impacto** (e traduzido em **severidade** para priorização).

## 2. Tríade CID (Confidencialidade, Integridade e Disponibilidade)

| Pilar | Definição | Exemplo de Falha | Controle Associado |
| :--- | :--- | :--- | :--- |
| **Confidencialidade** | Garantia de que a informação só é acessada por entidades autorizadas. | Exposição de credenciais, segredos ou dados via SQL Injection. | Controle de acesso (RBAC), criptografia em trânsito/repouso, gestão de segredos. |
| **Integridade** | Garantia de que dados, códigos e configurações não foram alterados de forma indevida. | Manipulação de registros ou injeção de comandos/queries. | Consultas parametrizadas, hashes/assinaturas, revisão de PR e controle de versão. |
| **Disponibilidade** | Garantia de acesso contínuo e tempestivo aos serviços e recursos legítimos. | Interrupção de aplicação/banco por payload malformado ou bloqueio indevido. | *Rate limiting*, redundância, *backups* testados e monitoramento. |

## 3. Avaliação de Severidade (Impacto × Probabilidade)

Antes de sugerir comandos ou mudanças, o agente deve levantar o contexto (ambiente, exposição, autenticação, criticidade dos dados) e classificar:

| Impacto \ Probabilidade | Baixa | Média | Alta |
| :--- | :--- | :--- | :--- |
| **Baixo** | Baixa | Baixa–Média | Média |
| **Médio** | Baixa–Média | Média | Alta |
| **Alto** | Média | Alta | Crítica |

- **Impacto:** Magnitude do efeito nos pilares **CID** (escopo de dados, privilégios obtidos, continuidade operacional).
- **Probabilidade:** Viabilidade prática de exploração (acessibilidade/exposição, pré-requisitos, existência de automação ou falhas conhecidas).
- **Severidade:** Prioridade de triagem para orientar correção, mitigação temporária e reteste.

## 4. Boas Práticas Defensivas

- **Consultas parametrizadas:** Separar estrutura da query e dados de entrada (ou usar ORM seguro); validar e tipar entradas.
- **Menor privilégio:** Conceder apenas as permissões estritamente necessárias a usuários, contas de serviço, tokens e bancos de dados.
- **Defesa em profundidade:** Combinar controles em camadas (rede, aplicação, identidade, detecção e resposta) em vez de depender de uma única barreira.
- **Gestão de segredos:** Armazenar chaves, senhas e *tokens* em cofres ou variáveis de ambiente; nunca versionar segredos em repositórios Git.
- **Patching:** Manter sistemas operacionais, runtimes, bibliotecas e dependências atualizados, priorizando correções de falhas exploradas ativamente.
