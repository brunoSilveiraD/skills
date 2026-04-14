# Guia detalhado: como criar skills no Claude Code

Este guia explica, passo a passo, como criar uma skill no Claude Code, com base na documentacao oficial.

## 1. O que e uma skill

Uma skill e um pacote de instrucoes que o Claude pode usar para executar um fluxo de trabalho.

- Voce pode chamar manualmente com `/nome-da-skill`.
- O Claude tambem pode ativar automaticamente quando o pedido combinar com a descricao da skill.

Uma skill sempre tem um arquivo principal chamado `SKILL.md`.

## 2. Onde salvar a skill

Escolha o escopo de acordo com quem vai usar:

- Pessoal (todos os seus projetos): `~/.claude/skills/<nome>/SKILL.md`
- Projeto (apenas este repositorio): `.claude/skills/<nome>/SKILL.md`
- Plugin: `<plugin>/skills/<nome>/SKILL.md`

Prioridade quando existe o mesmo nome em mais de um lugar:

- `enterprise > personal > project`

## 3. Estrutura minima da skill

Crie a pasta da skill e o arquivo `SKILL.md`.

Exemplo de estrutura:

```text
minha-skill/
└── SKILL.md
```

Exemplo minimo de `SKILL.md`:

```markdown
---
name: revisar-api
description: Revisa endpoints de API e aponta problemas de padrao, validacao e erros comuns.
---

Quando revisar APIs:

1. Verifique nomes REST
2. Verifique validacao de entrada
3. Verifique formato de erro
4. Sugira correcoes objetivas
```

## 4. Campos de frontmatter mais importantes

No topo do `SKILL.md`, use YAML entre `---` e `---`.

Campos comuns:

- `name`: nome da skill (slash command). Se ausente, usa nome da pasta.
- `description`: texto principal para o Claude decidir quando usar.
- `when_to_use`: contexto extra de disparo.
- `argument-hint`: dica de argumentos no autocomplete.
- `disable-model-invocation: true`: impede auto-invocacao; somente manual.
- `user-invocable: false`: esconde do menu `/` para usuario.
- `allowed-tools`: pre-aprova ferramentas durante uso da skill.
- `context: fork`: executa em subagent isolado.
- `agent`: define qual subagent usar quando `context: fork`.
- `paths`: limita auto-ativacao a padroes de arquivos.
- `shell`: define shell de comandos inline (`bash` ou `powershell`, com requisito de config).

Exemplo de frontmatter mais completo:

```yaml
---
name: fix-issue
description: Corrige uma issue do GitHub seguindo padroes do projeto.
when_to_use: Use quando o usuario pedir para corrigir bug por numero de issue.
argument-hint: [issue-number]
disable-model-invocation: true
allowed-tools:
  - Read
  - Grep
  - Bash(git status *)
  - Bash(git diff *)
---
```

## 5. Como passar argumentos para a skill

Voce pode chamar:

```text
/fix-issue 123
```

No conteudo da skill, use placeholders:

- `$ARGUMENTS`: todos os argumentos como texto unico
- `$ARGUMENTS[0]`, `$ARGUMENTS[1]`...
- Atalho: `$0`, `$1`, `$2`...

Exemplo:

```markdown
---
name: migrate-component
description: Migra componente entre frameworks.
---

Migre o componente $0 de $1 para $2.
Preserve comportamento e testes.
```

Chamada:

```text
/migrate-component SearchBar React Vue
```

## 6. Adicionando arquivos de apoio

Voce pode manter o `SKILL.md` enxuto e colocar detalhes em arquivos separados.

Exemplo:

```text
minha-skill/
├── SKILL.md
├── reference.md
├── examples.md
└── scripts/
    └── helper.py
```

No `SKILL.md`, referencie os arquivos:

```markdown
## Recursos adicionais

- Detalhes de API em [reference.md](reference.md)
- Exemplos em [examples.md](examples.md)
```

Boa pratica oficial: manter `SKILL.md` com menos de 500 linhas.

## 7. Controle de invocacao (manual vs automatica)

Cenarios comuns:

- Padrao: usuario pode invocar e Claude pode auto-invocar.
- `disable-model-invocation: true`: somente invocacao manual.
- `user-invocable: false`: so Claude invoca; nao aparece no menu `/`.

Use `disable-model-invocation: true` para skills com efeito colateral (deploy, commit, envio de mensagem, etc.).

## 8. Permissoes e seguranca

- `allowed-tools` apenas pre-aprova ferramentas durante a skill.
- Nao bloqueia ferramentas por si so.
- Para bloquear, use regras de permissao (deny rules).

Sintaxe comum de regras:

- `Skill(nome)` para match exato
- `Skill(nome *)` para prefixo + argumentos

## 9. Contexto dinamico com comandos shell

Uma skill pode injetar saida de comandos antes da execucao, com sintaxe de comando inline.

Uso tipico: coletar diff de PR, lista de arquivos alterados, estado do repo.

Isso e preprocessamento: o comando roda antes e a skill recebe o resultado final.

## 10. Executar skill em subagent

Para rodar isolado:

```yaml
---
name: deep-research
description: Pesquisa tecnica profunda no codebase.
context: fork
agent: Explore
---
```

Quando usar:

- tarefas de analise longa
- investigacoes sem poluir o contexto principal

Observacao: skill em `context: fork` precisa ter tarefa clara, nao apenas regras genericas.

## 11. Como testar rapidamente

1. Crie a skill em uma das pastas suportadas.
2. Pergunte: `What skills are available?` para confirmar descoberta.
3. Teste auto-invocacao com uma pergunta que combine com `description`.
4. Teste invocacao manual com `/nome-da-skill`.
5. Ajuste descricao se ativar pouco ou ativar demais.

## 12. Live reload e descoberta

- Claude Code observa mudancas em diretorios de skills.
- Adicionar, editar e remover skill costuma refletir na sessao atual.
- Se o diretorio raiz de skills nao existia no inicio da sessao, pode exigir reiniciar para passar a observar.

## 13. Erros comuns e como corrigir

1. Skill nao dispara:
- Descricao muito vaga
- Falta palavra-chave de uso real
- Nome bom, mas `description` ruim

2. Skill dispara toda hora:
- Deixe `description` mais especifica
- Se necessario, use `disable-model-invocation: true`

3. Argumentos nao entram:
- Verifique placeholders `$ARGUMENTS` ou `$0`, `$1`...

4. Skill grande demais:
- Mova detalhes para `reference.md` e `examples.md`

## 14. Template recomendado para nova skill

Copie e adapte:

```markdown
---
name: nome-da-skill
description: O que a skill faz e quando deve ser usada.
when_to_use: Frases de gatilho e exemplos de pedido.
argument-hint: [arg1] [arg2]
disable-model-invocation: false
user-invocable: true
allowed-tools:
  - Read
  - Grep
---

Objetivo:
- Descreva o resultado esperado.

Passos:
1. Passo 1
2. Passo 2
3. Passo 3

Saida esperada:
- Formato da resposta
- Criterios de qualidade

Recursos:
- [reference.md](reference.md)
- [examples.md](examples.md)
```

## 15. Checklist final

- Pasta e arquivo `SKILL.md` criados no escopo correto
- `description` clara e acionavel
- Placeholders de argumentos revisados
- Permissoes revisadas (`allowed-tools` + regras de permissao)
- Teste manual com `/nome-da-skill`
- Teste de auto-invocacao com prompt real

---

Fonte oficial consultada:

- https://code.claude.com/docs/en/skills