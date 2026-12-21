# Fundamentos de segurança

Base de conhecimento usada pela skill `vulnerability-analysis`.

---

## Conceitos

| Conceito | Definição |
|---|---|
| **Vulnerabilidade** | Fraqueza em código, configuração ou processo que pode ser explorada. |
| **Ameaça** | Agente ou evento capaz de explorar uma vulnerabilidade. |
| **Risco** | Combinação da probabilidade de exploração com o impacto causado. |
| **Ativo** | Aquilo que tem valor e precisa de proteção: dados, sistemas, serviços. |
| **Controle** | Medida que reduz a probabilidade ou o impacto de um risco. |

**Exemplo:** um login que monta SQL com a entrada do usuário é a **vulnerabilidade**; quem tenta burlar o login é a **ameaça**; o **risco** depende de o sistema estar exposto e de quais dados ele guarda.

---

## Tríade CIA

| Pilar | O que garante | Exemplo de violação |
|---|---|---|
| **Confidencialidade** | Só quem tem permissão acessa a informação. | Vazamento de dados de usuários. |
| **Integridade** | A informação não é alterada sem autorização. | Alteração de registros no banco. |
| **Disponibilidade** | O sistema funciona quando precisa funcionar. | Serviço fora do ar por sobrecarga. |

---

## Escalas de avaliação

| Nível | Impacto | Probabilidade |
|---|---|---|
| **1. Baixo** | Pouco efeito, sem dados sensíveis | Exige acesso interno e muita habilidade |
| **2. Médio** | Afeta parte do sistema ou dados internos | Exige alguma condição específica |
| **3. Alto** | Vazamento, alteração de dados ou indisponibilidade | Fácil de explorar, sistema exposto |

**Severidade = Impacto × Probabilidade**

| Pontuação | Severidade |
|---|---|
| 1 a 2 | Baixa |
| 3 a 4 | Média |
| 6 | Alta |
| 9 | Crítica |

---

## Referências rápidas

- **OWASP Top 10:** lista das categorias de falha mais comuns em aplicações web, como A03 Injection.
- **MITRE ATT&CK:** catálogo de táticas e técnicas usadas por atacantes. Exemplo: T1190, Exploit Public-Facing Application.

---

## Boas práticas

- **Menor privilégio:** cada usuário e serviço com só o acesso que precisa.
- **Validação de entrada:** nunca confiar no que vem do usuário.
- **Consultas parametrizadas:** separar comando SQL de dados.
- **Segredos fora do código:** usar variáveis de ambiente ou cofre de segredos.
- **Senhas com hash forte:** bcrypt ou Argon2, nunca texto puro.
- **Atualizações em dia:** sistema operacional, bibliotecas e dependências.
- **Logs e monitoramento:** registrar acessos e falhas para detectar abuso.
- **Backups testados:** cópias regulares e restauração validada.
- **Autenticação multifator:** principalmente em acessos administrativos.
- **Superfície mínima:** fechar portas e serviços que não são usados.
