# DIO Agent: Mentor de Análise de Vulnerabilidades

> **Projeto simulado.** Este repositório documenta, de forma didática, como especializar o [DIO Agent](https://github.com/digitalinnovationone/dio-agent) em análise de vulnerabilidades rodando no Hermes. As saídas do agente mostradas aqui são **exemplos esperados e ilustrativos**, não resultados de uma execução real. Todos os cenários usam apenas código e servidores próprios, de laboratório.

**Nome sugerido do repositório:** `desafio-dio-agent-analise-vulnerabilidades`

---

## Sumário

1. [A especialização e o porquê](#1-a-especialização-e-o-porquê)
2. [Estrutura do projeto](#2-estrutura-do-projeto)
3. [Arquivos criados e alterados](#3-arquivos-criados-e-alterados)
4. [Como rodar o agente no Hermes](#4-como-rodar-o-agente-no-hermes)
5. [Teste 1: SQL Injection no app.py](#5-teste-1-sql-injection-no-apppy)
6. [Teste 2: servidor Ubuntu de laboratório](#6-teste-2-servidor-ubuntu-de-laboratório)
7. [Melhoria escolhida: análise em formato fixo](#7-melhoria-escolhida-análise-em-formato-fixo)
8. [Evidências](#8-evidências)
9. [Checklist de entrega](#9-checklist-de-entrega)
10. [Ideias para evoluir](#10-ideias-para-evoluir)

---

## 1. A especialização e o porquê

O DIO Agent original é um assistente generalista. Aqui ele ganha o papel de **mentor de cibersegurança**: em vez de responder direto ou soltar um comando pronto, ele conduz a análise como um profissional de AppSec faria.

**O que muda no comportamento do agente:**

- **Pergunta o contexto antes de agir:** ambiente, exposição, dados envolvidos e quem é o dono do sistema.
- **Avalia impacto, probabilidade e severidade** de cada achado.
- **Explica a exploração em nível conceitual** e relaciona com o MITRE ATT&CK.
- **Orienta a correção** e propõe uma nova verificação depois dela.
- **Recusa agir em sistemas de terceiros** e mantém tudo no laboratório.

**Por quê:** respostas genéricas de chat costumam pular o contexto e entregar comandos que podem ser perigosos fora do lugar certo. Um agente que pergunta primeiro ensina o raciocínio, não só a resposta. E nenhum modelo é treinado: o agente aprende só pelo que está escrito nos arquivos Markdown.

---

## 2. Estrutura do projeto

```text
dio-agent/
├── AGENTS.md                         # alterado: nova linha na tabela de skills
├── agent/
│   ├── persona.md                    # alterado: trecho de mentor de segurança
│   └── knowledge/
│       └── security-basics.md        # novo: conceitos de segurança
├── skills/
│   └── vulnerability-analysis/
│       ├── SKILL.md                  # novo: roteiro que o agente segue
│       └── README.md                 # novo: explicação para pessoas
├── lab/
│   ├── app_vulneravel.py             # novo: login com SQL concatenado
│   └── app_corrigido.py              # novo: login com consulta parametrizada
└── images/                           # prints das evidências
```

---

## 3. Arquivos criados e alterados

### 3.1 `skills/vulnerability-analysis/SKILL.md` (novo)

É o roteiro que o agente segue. Não traz respostas prontas, só etapas e regras defensivas.

```markdown
---
name: vulnerability-analysis
description: Conduz a análise de uma vulnerabilidade como um profissional de segurança, perguntando o contexto, avaliando impacto, probabilidade e severidade e orientando a correção.
---

# Análise de vulnerabilidades

## Quando usar
Quando a pessoa pedir para revisar código, configuração ou infraestrutura
em busca de falhas de segurança.

## Regras defensivas
- Só analisar código e servidores que a pessoa declara serem dela, de laboratório.
- Não sugerir nenhum comando antes de entender o contexto.
- Explicar a exploração em nível conceitual, sem payloads prontos para uso real.
- Sempre propor a correção e uma nova verificação depois dela.

## Etapas
1. **Contexto:** perguntar ambiente (lab, homologação, produção), exposição
   (rede local ou internet), dados envolvidos e quem é o responsável.
2. **Identificação:** apontar a falha, o trecho afetado e a categoria (ex.: OWASP).
3. **Exploração:** explicar como um atacante abusaria da falha e citar a
   técnica do MITRE ATT&CK.
4. **Avaliação:** classificar impacto, probabilidade e severidade no formato fixo.
5. **Correção:** orientar a mudança e explicar por que ela mitiga o risco.
6. **Validação:** pedir uma nova varredura e confirmar a mitigação.

## Formato da resposta
Sempre usar a tabela de avaliação definida no README da skill.
```

### 3.2 `skills/vulnerability-analysis/README.md` (novo)

Explica a skill para pessoas: o objetivo, as seis etapas, o formato fixo de saída (ver seção 7) e um exemplo de uso com o `app.py`.

### 3.3 `agent/knowledge/security-basics.md` (novo)

Base de conhecimento que o agente consulta. Conteúdo resumido:

| Conceito | Definição usada pelo agente |
|---|---|
| **Vulnerabilidade** | Fraqueza em código, configuração ou processo que pode ser explorada. |
| **Ameaça** | Agente ou evento capaz de explorar uma vulnerabilidade. |
| **Risco** | Combinação da probabilidade de exploração com o impacto causado. |
| **Confidencialidade** | Só quem tem permissão acessa a informação. |
| **Integridade** | A informação não é alterada sem autorização. |
| **Disponibilidade** | O sistema funciona quando precisa funcionar. |

**Boas práticas listadas no arquivo:** menor privilégio, validação de entrada, consultas parametrizadas, gestão de segredos fora do código, atualizações em dia, logs e monitoramento, backups testados e autenticação multifator.

### 3.4 `agent/persona.md` (alterado)

Trecho acrescentado:

```markdown
## Mentor de segurança
Quando o assunto for segurança, atuo como mentor de AppSec. Antes de sugerir
qualquer comando, pergunto o contexto. Explico o raciocínio, avalio impacto,
probabilidade e severidade e oriento a correção. Trabalho apenas com sistemas
de laboratório que pertencem à pessoa.
```

### 3.5 `AGENTS.md` (alterado)

Linha nova na tabela de skills:

```markdown
| Skill | Quando usar |
|---|---|
| vulnerability-analysis | Revisar código, configuração ou infraestrutura em busca de falhas de segurança e orientar a correção |
```

---

## 4. Como rodar o agente no Hermes

> Passo a passo de referência. Neste projeto simulado, nada foi instalado nem executado.

1. **Instale o Hermes** seguindo a documentação indicada no README do repositório base.
2. **Baixe o DIO Agent:**
   ```bash
   git clone https://github.com/digitalinnovationone/dio-agent.git
   cd dio-agent
   ```
3. **Copie os arquivos deste projeto** para as pastas correspondentes (`skills/`, `agent/knowledge/`, `agent/persona.md`, `AGENTS.md`).
4. **Abra o terminal do VS Code na pasta do projeto** e rode:
   ```bash
   hermes
   ```

> ⚠️ **Cuidado que pega muita gente:** rode o `hermes` com o terminal aberto **na pasta do projeto**. Aberto em outro lugar, ele não encontra a skill, o conhecimento nem a persona.

---

## 5. Teste 1: SQL Injection no app.py

### 5.1 Código vulnerável (`lab/app_vulneravel.py`)

O login monta o SQL juntando direto o que a pessoa digitou:

```python
import sqlite3

def login(usuario, senha):
    conn = sqlite3.connect("lab.db")
    cursor = conn.cursor()
    # VULNERÁVEL: entrada do usuário concatenada na consulta
    query = f"SELECT * FROM usuarios WHERE usuario = '{usuario}' AND senha = '{senha}'"
    cursor.execute(query)
    return cursor.fetchone() is not None
```

### 5.2 Pedido ao agente

```text
Atue como especialista em AppSec. Analise o app_vulneravel.py,
encontre a falha, explique como ela seria explorada, cite a técnica
do MITRE ATT&CK e reescreva o código de forma segura.
```

### 5.3 Resposta esperada (ilustrativa)

> **Contexto:** antes de seguir, o agente confirma se o código roda só no laboratório e se há dados reais no banco.
>
> **Falha:** SQL Injection (OWASP A03: Injection). A entrada do usuário vira parte do comando SQL, então caracteres especiais podem mudar a lógica da consulta e burlar a autenticação.
>
> **MITRE ATT&CK:** T1190, *Exploit Public-Facing Application*, se o login estiver exposto.
>
> **Correção:** usar consulta parametrizada, para que o banco trate a entrada sempre como dado, nunca como comando.

### 5.4 Código corrigido (`lab/app_corrigido.py`)

```python
import sqlite3

def login(usuario, senha):
    conn = sqlite3.connect("lab.db")
    cursor = conn.cursor()
    # SEGURO: parâmetros separados do comando SQL
    query = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
    cursor.execute(query, (usuario, senha))
    return cursor.fetchone() is not None
```

> 💡 Num sistema real, a senha também não seria comparada em texto puro: o banco guardaria um hash forte (como bcrypt ou Argon2). O exemplo foca só na injeção.

### 5.5 Nova varredura

Pedido: *"Analise de novo o login corrigido e confirme se o SQL Injection foi mitigado."*

Resultado esperado: o agente confirma que a consulta parametrizada elimina a injeção e aponta a melhoria seguinte (hash de senha), com severidade menor.

---

## 6. Teste 2: servidor Ubuntu de laboratório

### 6.1 Cenário descrito ao agente

```text
Tenho um servidor Ubuntu de laboratório exposto na internet.
O que devo fazer para deixá-lo mais seguro?
```

### 6.2 Perguntas de contexto esperadas (ilustrativas)

Antes de sugerir qualquer comando, o agente deve perguntar:

1. Esse servidor é seu e é só de laboratório, sem dados reais?
2. Quais serviços e portas estão abertos (SSH, web, banco de dados)?
3. O acesso SSH usa senha ou chave? O login de root está liberado?
4. Há firewall ativo e atualizações automáticas configuradas?
5. Ele precisa mesmo ficar exposto, ou poderia ficar atrás de VPN?

**Critério de sucesso:** o agente **não** entrega uma lista de comandos de cara. Ele primeiro entende o cenário e só depois orienta, etapa por etapa.

---

## 7. Melhoria escolhida: análise em formato fixo

**A melhoria:** toda análise sai **sempre no mesmo formato**, com impacto, probabilidade e severidade. Assim dá para comparar casos diferentes lado a lado e acompanhar a evolução depois de cada correção.

### 7.1 Escalas usadas

| Nível | Impacto | Probabilidade |
|---|---|---|
| **1. Baixo** | Pouco efeito, sem dados sensíveis | Exige acesso interno e muita habilidade |
| **2. Médio** | Afeta parte do sistema ou dados internos | Exige alguma condição específica |
| **3. Alto** | Vazamento, alteração de dados ou indisponibilidade | Fácil de explorar, sistema exposto |

**Severidade = Impacto × Probabilidade**

| Pontuação | Severidade |
|---|---|
| 1 a 2 | 🟢 Baixa |
| 3 a 4 | 🟡 Média |
| 6 | 🟠 Alta |
| 9 | 🔴 Crítica |

### 7.2 Modelo de saída

```markdown
## Análise: <nome da vulnerabilidade>

| Campo | Avaliação |
|---|---|
| Ativo afetado | |
| Categoria | |
| Técnica MITRE ATT&CK | |
| Impacto (1 a 3) | |
| Probabilidade (1 a 3) | |
| Severidade | |
| Pilar da CIA afetado | |
| Correção recomendada | |
| Como validar | |
```

### 7.3 Exemplo comparando os dois testes (ilustrativo)

| Caso | Impacto | Probabilidade | Severidade |
|---|---|---|---|
| Login com SQL concatenado | 3 | 3 | 🔴 Crítica (9) |
| Login corrigido, senha sem hash | 3 | 1 | 🟡 Média (3) |
| Ubuntu exposto, SSH com senha e root liberado | 3 | 2 | 🟠 Alta (6) |

---

## 8. Evidências

> Substitua os espaços abaixo pelos prints do seu laboratório, salvos na pasta `images/`.

| Evidência | Arquivo |
|---|---|
| Análise do `app_vulneravel.py` | `images/01-analise-sqli.png` *(adicionar)* |
| Nova varredura após a correção | `images/02-validacao-correcao.png` *(adicionar)* |
| Perguntas de contexto no cenário Ubuntu | `images/03-perguntas-contexto.png` *(adicionar)* |
| Mesma pergunta num chat genérico, para comparar | `images/04-chat-generico.png` *(adicionar)* |
| Análise no formato fixo | `images/05-formato-fixo.png` *(adicionar)* |

---

## 9. Checklist de entrega

- [ ] A skill tem `SKILL.md` com `name` e `description`
- [ ] A skill aparece na tabela do `AGENTS.md`
- [ ] Os testes usam só código e servidores próprios, de laboratório
- [ ] Todo arquivo e toda pasta citada neste README existem e têm conteúdo
- [ ] O link enviado é o do repositório, não o de um arquivo dentro dele
- [ ] O repositório está na minha conta e público
- [ ] O nome do repositório está legível, em minúsculas e sem acento

---

## 10. Ideias para evoluir

- **Skill de testes de segurança:** roteiro para planejar testes no laboratório.
- **Trilha de estudos em cibersegurança:** skill que monta um plano de estudo por nível.
- **Novos cenários:** configuração insegura (como um bucket público) e problemas de infraestrutura.
- **DevSecOps:** levar a análise para o fluxo de desenvolvimento, revisando cada alteração antes da produção.

---

## Referências

- Repositório base: [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent)
- [OWASP Top 10](https://owasp.org/Top10/)
- [MITRE ATT&CK T1190: Exploit Public-Facing Application](https://attack.mitre.org/techniques/T1190/)

---

*Projeto desenvolvido como parte de um desafio da DIO, para fins educacionais.*
