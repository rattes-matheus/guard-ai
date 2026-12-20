# GuardAI — Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades

O **GuardAI** é um mentor de segurança defensiva criado como projeto do **Bootcamp Santander — Cibersegurança do Zero à Prática**, da DIO. Ele parte do DIO Agent e ajuda estudantes a entender falhas, priorizar riscos, revisar código e verificar correções.

**O desenvolvimento e os testes demonstrados foram realizados com o OpenAI Codex integrado ao Visual Studio Code.** Na implementação apresentada pela professora Isadora, o papel de harness é desempenhado pelo Hermes. O uso do Codex demonstra que a configuração em Markdown do DIO Agent pode ser reaproveitada em outro harness. [Repositório original da DIO](https://github.com/digitalinnovationone/dio-agent) · [Extensão do Codex](https://developers.openai.com/codex/ide)

## Objetivos

- Ensinar a identificar uma vulnerabilidade e explicar seu impacto com base no código e no cenário de uso.
- Demonstrar como corrigir e verificar uma falha de injeção SQL em um exemplo Python com SQLite.
- Orientar revisões defensivas de código com recomendações priorizadas e um checklist antes do deploy.

## Tecnologias utilizadas

| Tecnologia | Papel no projeto |
| --- | --- |
| OpenAI Codex e Visual Studio Code | Ambiente de interação, leitura do projeto e validação local. |
| Markdown e frontmatter YAML | Instruções do agente, persona, base de conhecimento e metadados das skills. |
| Python e SQLite | Exemplo de autenticação e validação funcional com um banco temporário. |
| Git e GitHub | Versionamento e publicação do projeto. |

## Arquitetura e funcionamento

O harness é o ambiente que executa o agente e fornece acesso ao contexto do projeto. O Codex lê o [AGENTS.md](AGENTS.md), que define a identidade do GuardAI e orienta a escolha da skill. A partir do pedido, o agente consulta o guia correspondente e os materiais de apoio. O [módulo Python](agent/app.py) é o exemplo de código revisado. [Como o Codex lê o AGENTS.md](https://developers.openai.com/codex/guides/agents-md)

Nenhum modelo de IA foi treinado ou ajustado. A especialização foi feita com engenharia de prompts, instruções em Markdown, persona, skills e uma base de conhecimento contextual.

### Persona e base de conhecimento

A [persona](agent/persona.md) mantém a abordagem de mentoria da DIO e orienta o agente a explicar os riscos e as correções em português, de acordo com o nível do estudante. A base de [Fundamentos de Segurança](agent/knowledge/security-basics.md) cobre vulnerabilidade, ameaça, risco, confidencialidade, integridade e disponibilidade. O contexto original segue nos guias sobre a [plataforma DIO](agent/knowledge/dio-platform.md) e suas [experiências educacionais](agent/knowledge/learning-experiences.md).

### Skills

| Skill | Quando usar |
| --- | --- |
| [Vulnerability Analysis](skills/vulnerability-analysis/README.md) | Avaliar uma falha específica, explicar seu impacto, classificar a severidade e orientar a mitigação. |
| [Secure Code Review](skills/secure-code-review/README.md) | Revisar código ou um diff, apontar práticas inseguras e possíveis exposições de dados, priorizar correções e preparar um checklist de deploy. |
| [Plano de estudos](skills/study-plan/SKILL.md) | Organizar uma trilha de estudos. |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Receber orientação gradual em um desafio. |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Aprender um conceito com exemplos. |
| [Pesquisa na web](skills/web-search/SKILL.md) | Conferir informações atualizadas em fontes externas. |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Receber feedback sobre portfólio e GitHub. |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Escolher um próximo passo nas formações da DIO. |

### Diferenciais do GuardAI

O GuardAI acrescenta duas rotinas defensivas à mentoria original. A primeira aprofunda a investigação de uma vulnerabilidade conhecida ou suspeita. A segunda revisa um conjunto de mudanças sob a perspectiva de AppSec e DevSecOps. A demonstração registra o diagnóstico e a reanálise do login no Codex para mostrar como esse fluxo funciona no VS Code.

## Como usar no VS Code

1. Abra a cópia deste projeto no VS Code pela pasta que contém o arquivo `AGENTS.md`.
2. Instale a extensão oficial do OpenAI Codex e entre na sua conta conforme a documentação. [Guia da extensão](https://developers.openai.com/codex/ide)
3. Inicie uma conversa, abra o arquivo que deseja revisar e indique a skill e o escopo no pedido. Use um dos prompts abaixo para começar.

### Prompts para testar as skills

**Vulnerability Analysis**

> Use Vulnerability Analysis para revisar defensivamente agent/app.py. Explique como a consulta ao SQLite é construída e como a senha é verificada. Classifique os riscos encontrados e indique quais conclusões dependem do banco ou da interface que chama a função. Preserve o arquivo.

**Secure Code Review**

> Use Secure Code Review para revisar agent/app.py como parte de uma preparação para deploy. Examine autenticação, entradas, logs e tratamento de falhas. Cite arquivo e linha, classifique cada achado e inclua um checklist com os itens verificados e pendentes. Preserve o arquivo.

## Estrutura de diretórios

```text
.
├── AGENTS.md
├── CLAUDE.md
├── README.md
├── agent/
│   ├── app.py
│   ├── persona.md
│   └── knowledge/
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── security-basics.md
├── docs/
├── images/
│   ├── 01-vulnerability-analysis.webp
│   └── 02-sql-injection-fixed.webp
└── skills/
    ├── vulnerability-analysis/
    ├── secure-code-review/
    └── demais pastas das skills originais
```

## Demonstração prática e evidências

### 1. Identificação da vulnerabilidade

Na versão inicial, a consulta interpolava usuário e senha no SQL. O Codex classificou a **injeção SQL como alta** porque o código liberava o acesso sempre que a consulta retornava uma linha. A comparação direta com a coluna de senha também indicava possível armazenamento em texto claro, classificado como alto se confirmado. A leitura do código, por si só, deixou o conteúdo do banco legado em aberto.

![Codex apontando injeção SQL de severidade alta e indício de senhas em texto claro](images/01-vulnerability-analysis.webp)

*Figura 1. O Codex identifica a causa da injeção SQL no login e registra o possível armazenamento inseguro de senhas.*

### 2. Correção e reanálise

O [código corrigido](agent/app.py) usa `WHERE username = ?` e passa o nome como parâmetro. A função lê o hash de senha e verifica a credencial separadamente com PBKDF2-HMAC-SHA-256, 600 mil iterações e salt aleatório por senha.

Na reanálise, a validação com um SQLite temporário confirmou cinco cenários. O login aceitou um usuário com apóstrofo no nome e a senha correta. Acesso foi negado com senha incorreta, usuário inexistente, registro de hash inválido e banco ausente.

![Codex confirmando a correção da injeção SQL e relatando a validação com SQLite temporário](images/02-sql-injection-fixed.webp)

*Figura 2. A reanálise confirma a parametrização do SQL, resume os cenários testados e registra as verificações pendentes da integração.*

## Aprendizados

- Parâmetros preservam a fronteira entre dados de entrada e instruções SQL.
- Armazenamento seguro de senhas e parametrização tratam riscos diferentes e exigem verificações próprias.
- Uma correção no código, os testes locais e os controles da implantação dão evidências sobre partes diferentes do sistema.

## Limitações

- O login corrigido espera `usuarios.username` único e `usuarios.password_hash` do tipo BLOB. A migração de contas existentes, o tratamento de cópias antigas e a integração com cadastro ou redefinição permanecem pendentes de validação.
- A limitação de tentativas depende da interface que chama o login. O teste local cobre a função com dados sintéticos.
- As skills orientam a revisão. A qualidade dos achados depende do código e do contexto disponíveis, e as hipóteses sobre produção exigem confirmação.

## Créditos e referências

Projeto educacional derivado do [DIO Agent](https://github.com/digitalinnovationone/dio-agent), criado pela Digital Innovation One para apoiar estudantes.

- [DIO](https://dio.me)
- [OpenAI Codex no VS Code](https://developers.openai.com/codex/ide)
- [Documentação do sqlite3](https://docs.python.org/3/library/sqlite3.html)
- [CWE-89 — SQL Injection](https://cwe.mitre.org/data/definitions/89.html)
- [OWASP — SQL Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- [OWASP — Password Storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)
- [Guia para criar skills neste projeto](skills/README.md)

## Autor

**Matheus Rattes** · [GitHub](https://github.com/rattes-matheus) · [LinkedIn](https://linkedin.com/in/matheus-rattes-9a4023379/) · [Portfólio](https://matheus-rattes.vercel.app/)
