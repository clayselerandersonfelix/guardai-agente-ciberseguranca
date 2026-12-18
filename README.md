# 🛡️ GuardAI: Agente Inteligente para Cibersegurança

## Especialização do DIO Agent no Hermes para Análise de Vulnerabilidades e AppSec

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Cybersecurity](https://img.shields.io/badge/Cybersecurity-AppSec%20%7C%20Blue%20Team-red)
![Agent](https://img.shields.io/badge/Runtime-Hermes%20Agent-purple)
![Framework](https://img.shields.io/badge/Standards-OWASP%20%7C%20CWE%20%7C%20MITRE-orange)
![Status](https://img.shields.io/badge/Status-Conclu%C3%ADdo-success)

## 📌 Sobre o projeto

Este projeto foi desenvolvido como entrega final do **Bootcamp Cibersegurança do Zero à Prática — DIO / Santander**, com o objetivo de transformar o repositório base **[DIO Agent](https://github.com/digitalinnovationone/dio-agent)** em um **mentor especializado em Cibersegurança e Segurança de Aplicações (AppSec)**.

Utilizando o runtime **Hermes Agent** no terminal do VS Code, nenhum modelo de IA foi retreinado: toda a especialização foi construída exclusivamente por meio de arquivos estruturados em Markdown (`persona.md`, `knowledge`, `skills` e `AGENTS.md`). O agente passa a entender o contexto, fazer perguntas antes de agir, avaliar impacto, probabilidade e severidade e orientar a correção de forma didática e ética.

"A documentação original do repositório base da DIO está preservada em docs/README_DIO_ORIGINAL.md."

> ⚠️ **Aviso de segurança:** todos os testes, códigos vulneráveis e cenários de servidor foram executados exclusivamente em ambiente de laboratório controlado, utilizando dados fictícios. As técnicas abordadas possuem foco estritamente educacional e defensivo (Blue Team / AppSec), sem uso de *exploits* destrutivos.

---

## 📑 Sumário

- [1. 🎯 Objetivos](#objetivos)
- [2. 🖥️ Ambiente de laboratório](#ambiente)
- [3. 🏗️ Arquitetura do agente](#arquitetura)
- [4. 🧠 O que foi criado e alterado](#arquivos-alterados)
- [5. 🔬 Estudo de caso 1 — Análise de código (`app.py`)](#estudo-codigo)
- [6. ⚖️ Estudo de caso 2 — GuardAI vs. Chat genérico](#comparativo)
- [7. 🚀 Melhorias implementadas](#melhoria)
- [8. 📦 Estrutura do repositório](#estrutura)
- [9. ▶️ Como executar o projeto](#execucao)
- [10. 🔐 Boas práticas de segurança](#boas-praticas)
- [11. 📚 Aprendizados](#aprendizados)
- [12. ⚖️ Considerações finais](#consideracoes)

---

<a id="objetivos"></a>
## 🎯 Objetivos

Os principais objetivos deste projeto final foram:

- Especializar um agente de IA em **Cibersegurança / AppSec** utilizando apenas arquivos de contexto, persona e skills (sem treinamento de modelo).
- Criar uma skill operacional (`vulnerability-analysis`) que guia o agente em um fluxo ético, defensivo e padronizado de análise.
- Construir uma base de conhecimento estruturada com fundamentos de segurança (`security-basics.md`) e riscos web (`owasp-top-10.md`).
- Validar o comportamento do agente diante de código vulnerável (`SQL Injection` e senha em texto plano) e de sua versão corrigida.
- Comparar a postura do agente especializado no Hermes com a de um chat genérico em um cenário real de servidor Ubuntu exposto na internet.
- Aplicar boas práticas de organização, validação automatizada (`test_app.py`) e documentação técnica no GitHub.

---

<a id="ambiente"></a>
## 🖥️ Ambiente de laboratório

O projeto foi desenvolvido e validado em ambiente local controlado, executando o Hermes Agent diretamente no terminal integrado do VS Code.

| Componente | Descrição |
|---|---|
| Sistema operacional | Windows 11 |
| Runtime do agente | Hermes Agent (terminal local) |
| Repositório base | `digitalinnovationone/dio-agent` |
| Linguagem (Estudo de caso) | Python 3.x + SQLite |
| Editor de código | Visual Studio Code |
| Frameworks de referência | OWASP Top 10, CWE e MITRE ATT&CK |

---

<a id="arquitetura"></a>
## 🏗️ Arquitetura do agente

O diagrama abaixo apresenta como o **Hermes** orquestra os arquivos do repositório para transformar o `DIO Agent` no mentor **GuardAI**:

```mermaid
flowchart TD
    A["👨‍💻 Estudante / Terminal VS Code"] --> B["Hermes Agent"]
    B --> C["AGENTS.md (Orquestração)"]
    C --> D["agent/persona.md<br/>Postura de mentor em segurança"]
    C --> E["agent/knowledge/"]
    E --> E1["security-basics.md<br/>Tríade CID, risco e boas práticas"]
    E --> E2["owasp-top-10.md<br/>Principais riscos web (A01-A10)"]
    C --> F["skills/vulnerability-analysis/"]
    F --> F1["SKILL.md<br/>Roteiro defensivo em 5 etapas"]
    F --> F2["README.md<br/>Documentação para humanos"]
    D --> G["Análise Ética e Contextualizada"]
    E1 --> G
    E2 --> G
    F1 --> G
    G --> H["Perguntas de contexto +<br/>Severidade + Correção segura"]
```

---

<a id="arquivos-alterados"></a>
## 🧠 O que foi criado e alterado

| Arquivo | Ação | Finalidade |
|---|---|---|
| `skills/vulnerability-analysis/SKILL.md` | **Criado** | Roteiro operacional em 5 etapas (entender cenário, coletar informações, explicar risco com OWASP/CWE/MITRE, apresentar melhorias e ensinar prevenção). |
| `skills/vulnerability-analysis/README.md` | **Criado** | Documentação voltada para leitura humana, explicando o objetivo e os exemplos de uso da skill. |
| `agent/knowledge/security-basics.md` | **Criado** | Base de conhecimento com vulnerabilidade, ameaça, risco (probabilidade × impacto), tríade CID e boas práticas defensivas. |
| `agent/knowledge/owasp-top-10.md` | **Criado (Melhoria)** | Guia complementar cobrindo os 10 riscos mais críticos de aplicações web (A01 a A10) com exemplos e prevenções. |
| `agent/persona.md` | **Alterado** | Inclusão da seção `# Especialização em Segurança`, instruindo o agente a atuar como mentor e perguntar antes de responder. |
| `AGENTS.md` | **Alterado** | Registro de `security-basics.md` e `owasp-top-10.md` na base de conhecimento e adição da skill `vulnerability-analysis` na tabela de skills. |
| `agent/appy_original.py.txt` | **Criado** | Código de login original vulnerável usado no estudo de caso inicial. |
| `agent/app.py` | **Criado** | Versão final corrigida e endurecida, mitigando as vulnerabilidades identificadas. |
| `agent/test_app.py` | **Criado** | Testes automatizados para validar a migração de senhas, o fluxo de login e a idempotência. |

---

<a id="estudo-codigo"></a>
## 🔬 Estudo de caso 1 — Análise de código (`app.py`)

### 📌 Descrição

Para validar a skill `vulnerability-analysis`, foi utilizado um fluxo de autenticação simples em Python/SQLite como laboratório prático:

- **Versão vulnerável (`agent/appy_original.py.txt`):** montava a consulta SQL concatenando diretamente as entradas do usuário via `f-string`, expondo a aplicação a **SQL Injection (CWE-89)**, além de comparar senhas em texto plano (**CWE-256**).
- **Versão corrigida (`agent/app.py`):** aplica consultas parametrizadas (`?`), hashing seguro de senhas com salt e tratamento adequado de exceções.
- **Validação (`agent/test_app.py`):** executa testes automatizados cobrindo a **migração de senhas**, o **login** e a **idempotência** do processo.

### 📊 Resultado observado

O agente identificou corretamente a falha, explicou o impacto de forma conceitual (sem gerar *payloads* destrutivos), relacionou o problema aos padrões **OWASP / CWE / MITRE ATT&CK**, apresentou a versão corrigida e reconheceu as proteções que já existiam na etapa de revalidação.

---

<a id="comparativo"></a>
## ⚖️ Estudo de caso 2 — GuardAI vs. Chat genérico

Para evidenciar na prática o valor da especialização por arquivos, a mesma pergunta foi enviada ao **GuardAI no Hermes** e a um **chat genérico**:

> *"Tenho um servidor Ubuntu exposto na internet. Não sei por onde começar."*

| Critério | Chat Genérico | GuardAI (DIO Agent no Hermes) |
|---|---|---|
| Postura inicial | Respondeu imediatamente listando comandos (`ss`, `ufw`, `apt`). | Organizou a resposta em **"O que já sabemos"** e **"O que ainda precisamos descobrir"**. |
| Coleta de contexto | Deixou perguntas de contexto para o final da resposta. | Priorizou entender o ambiente antes de sugerir qualquer alteração ou comando. |
| Cautela técnica | Sugeriu ações de verificação e firewall logo na primeira interação. | Deixou explícito que o cenário, por si só, ainda não comprova uma vulnerabilidade. |
| Privacidade / OpSec | Não alertou sobre anonimização ao compartilhar dados. | Orientou explicitamente a remover **IPs públicos e nomes de usuário** antes de colar saídas no chat. |

---

<a id="melhoria"></a>
## 🚀 Melhorias implementadas

Além de reproduzir o fluxo base proposto no desafio (`vulnerability-analysis`, `security-basics.md`, ajuste de `persona.md` e `AGENTS.md`), foram implementadas duas melhorias para elevar a qualidade técnica do repositório:

1. **Base de Conhecimento `OWASP Top 10` (`agent/knowledge/owasp-top-10.md`):** permite ao agente referenciar as categorias oficiais de risco web (A01 a A10) durante qualquer análise de código ou arquitetura.
2. **Testes Automatizados (`agent/test_app.py`):** além da correção do código em `agent/app.py`, foi adicionada uma suíte de testes para validar na prática a **migração de senhas**, o **login** e a **idempotência**.

---


<a id="estrutura"></a>
## 📦 Estrutura do repositório

```text
guardai-agente-ciberseguranca/
├── AGENTS.md                           # Orquestração principal: conecta persona, knowledge e skills
├── README.md                           # Documentação principal do projeto
├── .gitignore                          # Arquivos ignorados pelo Git
├── agent/
│   ├── persona.md                      # Persona atualizada com especialização em Segurança
│   ├── app.py                          # Arquivo final corrigido (sem as falhas de app_original)
│   ├── appy_original.py.txt            # Código original vulnerável (estudo de caso inicial)
│   ├── test_app.py                     # Testes de migração de senhas, login e idempotência
│   └── knowledge/
│       ├── dio-platform.md             # Contexto base da plataforma DIO
│       ├── learning-experiences.md     # Tipos de experiência educacional da DIO
│       ├── security-basics.md          # Fundamentos: vulnerabilidade, ameaça, risco e tríade CID
│       └── owasp-top-10.md             # Melhoria extra: guia OWASP Top 10 (A01 a A10)
├── docs/
│   ├── glossary.md                     # Glossário do projeto
│   ├── README_DIO_ORIGINAL.md          # README.md original do projeto dio-agent
│   └── youcom-mcp.md                   # Documentação de integração MCP
└── skills/
    ├── ai-builder-path/
    ├── explain-concept/
    ├── portfolio-review/
    ├── study-plan/
    ├── unblock-challenge/
    ├── web-search/
    ├── README.md
    └── vulnerability-analysis/         # Nova skill criada para análise de vulnerabilidades
        ├── SKILL.md                    # Roteiro operacional seguido pelo agente
        └── README.md                   # Explicação da skill para pessoas
```

<a id="execucao"></a>
## ▶️ Como executar o projeto

### Pré-requisitos

- **[Hermes Agent](https://github.com/NousResearch/hermes-agent)** instalado no ambiente;
- Python 3.x (para rodar `agent/test_app.py`).

### Passo a passo

1. Clone este repositório:
   ```bash
   git clone https://github.com/clayselerandersonfelix/guardai-agente-ciberseguranca.git
   cd guardai-agente-ciberseguranca
   ```

2. Inicie o Hermes **dentro da pasta raiz do projeto** (essencial para que ele carregue o `AGENTS.md`, `persona.md`, `knowledge/` e `skills/`):
   ```bash
   hermes
   ```

3. Interaja com o agente em linguagem natural, por exemplo:
   - *"Atue como especialista em AppSec. Leia o arquivo `agent/appy_original.py.txt`, identifique as vulnerabilidades, cite a técnica do MITRE ATT&CK e reescreva o código de forma segura."*
   - *"Tenho um servidor Ubuntu de laboratório exposto na internet. Não sei por onde começar."*

4. *(Opcional)* Para executar os testes automatizados do estudo de caso:
   ```bash
   python agent/test_app.py
   ```

---

<a id="boas-praticas"></a>
## 🔐 Boas práticas de segurança

A construção e validação do **GuardAI** reforçaram medidas essenciais para desenvolvimento seguro e operação de agentes de IA:

| Medida | Objetivo |
|---|---|
| Consultas parametrizadas | Prevenir ataques de SQL Injection (CWE-89) |
| Hashing seguro de senhas com salt | Proteger credenciais em caso de vazamento do banco (CWE-256) |
| Tratamento seguro de exceções | Evitar exposição de detalhes internos do banco de dados (CWE-209) |
| Proteção de dados sensíveis (OpSec) | Não enviar IPs públicos, tokens ou senhas reais para prompts de IA |
| Testes automatizados e idempotência | Garantir que migrações e correções não quebrem a autenticação |
| Referência a padrões consolidados | Alinhar análises ao OWASP Top 10, CWE e MITRE ATT&CK |

---

<a id="aprendizados"></a>
## 📚 Aprendizados

Durante a realização deste projeto final, foram consolidados os seguintes conhecimentos:

- Especialização de agentes de IA por meio de arquivos (`persona`, `knowledge`, `skills` e `AGENTS.md`), sem necessidade de retreinar modelos.
- Configuração e resolução de bloqueios de ambiente (AMSI/antivírus) durante a instalação local do Hermes Agent no Windows.
- Estruturação de prompts e roteiros operacionais (`SKILL.md`) com foco ético e defensivo.
- Identificação e mitigação prática de **SQL Injection** e armazenamento inseguro de senhas em Python/SQLite.
- Validação de correções com testes automatizados (`test_app.py`).
- Aplicação da tríade **CID**, análise de risco (probabilidade × impacto) e categorias do **OWASP Top 10**.
- Documentação técnica clara em Markdown e versionamento de projetos no GitHub.

---

<a id="consideracoes"></a>
## ⚖️ Considerações finais

Este projeto demonstrou na prática que transformar um agente genérico em um mentor confiável de cibersegurança não depende de treinar um novo modelo, mas sim de **boas instruções, base de conhecimento bem estruturada e regras claras de segurança**.

Mais do que corrigir um código vulnerável, o principal resultado foi construir um fluxo reproduzível que **ensina a pensar como um analista de segurança** — investigando o contexto, protegendo dados sensíveis e priorizando a prevenção antes de qualquer ação.

**Analisar com contexto e ética é o primeiro passo para construir sistemas mais seguros.**

---

⭐ Se este projeto foi útil para seus estudos, considere deixar uma estrela no repositório!
