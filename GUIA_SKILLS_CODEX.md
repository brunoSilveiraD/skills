# Guia de Criacao de Skills para o Codex

Este documento resume, como criar skills para o Codex com base apenas na documentacao oficial da OpenAI.

## O que e uma skill

Uma skill e uma pasta que empacota instrucoes, recursos auxiliares e, opcionalmente, scripts para que o Codex execute um fluxo de trabalho de forma mais confiavel. A skill e o formato de autoria; se voce quiser distribuir isso para outras pessoas de forma reutilizavel, a documentacao oficial recomenda empacotar a skill como plugin.

O Codex usa "progressive disclosure": ele comeca pelos metadados da skill e so carrega o `SKILL.md` completo quando decide usar aquela skill.

## Estrutura minima

A estrutura minima oficial e:

```text
my-skill/
  SKILL.md
```

O `SKILL.md` e obrigatorio e precisa conter frontmatter com:

```md
---
name: nome-da-skill
description: Explique com clareza quando esta skill deve e nao deve ser usada.
---

Instrucoes da skill.
```

## Estrutura opcional

A documentacao oficial mostra estes diretorios opcionais:

```text
my-skill/
  SKILL.md
  scripts/
  references/
  assets/
  agents/
    openai.yaml
```

Uso esperado de cada parte:

- `scripts/`: codigo executavel quando a skill precisa de comportamento deterministico ou integracao com ferramentas externas.
- `references/`: documentacao e material de apoio que a skill pode consultar.
- `assets/`: templates, recursos e arquivos auxiliares.
- `agents/openai.yaml`: metadados opcionais de interface, politica de invocacao e dependencias de tools.

## Como o Codex ativa uma skill

A documentacao oficial descreve duas formas:

1. Invocacao explicita: voce menciona a skill diretamente no prompt, ou usa `/skills` e `$nome-da-skill` no CLI/IDE.
2. Invocacao implicita: o Codex escolhe a skill quando a tarefa combina com a `description`.

Por isso, a `description` importa bastante. A recomendacao oficial e escrever uma descricao com escopo claro e limites explicitos, para evitar ativacao indevida.

## Como criar uma skill

O caminho recomendado pela OpenAI e usar primeiro o criador embutido:

```text
$skill-creator
```

Pela documentacao, esse criador pergunta:

- o que a skill faz
- quando ela deve disparar
- se ela sera apenas instrucional ou se inclui scripts

A opcao padrao e uma skill apenas com instrucoes.

Tambem e possivel criar manualmente a pasta com `SKILL.md`.

## Onde salvar a skill

Segundo a documentacao oficial, o Codex procura skills nestes lugares:

- Repositorio: `.agents/skills` em diretorios do projeto, do diretorio atual ate a raiz do repo
- Usuario: `$HOME/.agents/skills`
- Admin: `/etc/codex/skills`
- Sistema: skills distribuidas com o proprio Codex

Implicacoes praticas:

- Para uma skill local de um projeto, o local oficial recomendado e `.agents/skills` dentro do repositorio.
- Para skills pessoais reutilizaveis em varios projetos, use `$HOME/.agents/skills`.
- Se duas skills tiverem o mesmo `name`, o Codex nao as mescla.
- O Codex suporta pastas de skills via symlink.

## O que pode ser configurado em `agents/openai.yaml`

Segundo a pagina oficial de skills, `agents/openai.yaml` serve para:

- metadados de interface no Codex app
- politica de invocacao
- declaracao de dependencias de tools

O exemplo oficial mostra esta estrutura:

```yaml
interface:
  display_name: "Nome visivel"
  short_description: "Descricao curta visivel"
  icon_small: "./assets/small-logo.svg"
  icon_large: "./assets/large-logo.png"
  brand_color: "#3B82F6"
  default_prompt: "Prompt padrao para usar a skill"

policy:
  allow_implicit_invocation: false

dependencies:
  tools:
    - type: "mcp"
      value: "openaiDeveloperDocs"
      description: "OpenAI Docs MCP server"
      transport: "streamable_http"
      url: "https://developers.openai.com/mcp"
```

### Campos documentados

- `interface.display_name`: nome exibido ao usuario
- `interface.short_description`: descricao curta exibida na interface
- `interface.icon_small`: icone pequeno
- `interface.icon_large`: icone grande
- `interface.brand_color`: cor associada a skill
- `interface.default_prompt`: prompt padrao ou prompt de apoio para usar a skill
- `policy.allow_implicit_invocation`: controla se a skill pode ser invocada implicitamente; o padrao documentado e `true`
- `dependencies.tools`: tools das quais a skill depende, incluindo MCP

### O que nao confundir com esse arquivo

`agents/openai.yaml` da skill nao e o lugar principal para escrever instrucoes longas de comportamento. A documentacao oficial deixa claro que o centro da skill continua sendo o `SKILL.md`.

Se a sua necessidade e definir agentes customizados para delegacao, isso e outro mecanismo do Codex: custom subagents.

## Quando usar instrucoes e quando usar scripts

A recomendacao oficial e preferir instrucoes em vez de scripts, a menos que voce realmente precise de:

- comportamento deterministico
- integracao com ferramentas externas

Na pratica:

- use `SKILL.md` para orientar o fluxo, criterios, formato de saida e ordem das acoes
- use `scripts/` quando uma etapa precisa gerar arquivo, transformar dados ou executar uma rotina precisa

## Habilitar ou desabilitar uma skill sem apagar

A documentacao oficial informa que voce pode desabilitar skills pelo `config.toml`:

```toml
[[skills.config]]
path = "/path/to/skill/SKILL.md"
enabled = false
```

Na referencia de configuracao, `skills.config` e descrito como um conjunto de overrides por skill, com:

- `skills.config.<index>.path`
- `skills.config.<index>.enabled`

Se a alteracao nao aparecer, a documentacao pede para reiniciar o Codex.

## Skills x Plugins

A documentacao oficial faz uma distincao importante:

- skill: formato de autoria do workflow
- plugin: unidade de distribuicao instalavel

Use skill diretamente quando:

- a automacao e local ao repositorio
- voce esta iterando no fluxo
- a skill sera usada so pelo time ou naquele projeto

Use plugin quando:

- voce quer distribuir a skill para outras pessoas
- quer agrupar varias skills
- quer empacotar skills junto com integracoes de app, MCP ou assets de apresentacao

## Skills x Subagents customizados

Outro ponto importante da documentacao oficial: skills e custom subagents sao coisas diferentes.

Skills:

- adicionam capacidades e workflows reutilizaveis
- vivem em pastas com `SKILL.md`
- podem ter `agents/openai.yaml` para metadados e dependencias

Subagents customizados:

- sao agentes especializados para delegacao
- usam arquivo proprio com schema diferente
- segundo a documentacao oficial de subagents, incluem campos como `name`, `description`, `developer_instructions` e `nickname_candidates`
- tambem podem aceitar algumas chaves suportadas de `config.toml`, como `model`, `model_reasoning_effort`, `sandbox_mode`, `mcp_servers` e `skills.config`

Se o objetivo for "quero uma skill que o Codex possa usar no fluxo", pense em `SKILL.md`.
Se o objetivo for "quero um agente especializado para o Codex delegar tarefas", pense em custom subagents.

## Dicas praticas alinhadas a documentacao oficial

- Mantenha cada skill focada em um unico trabalho.
- Prefira instrucoes a scripts, exceto quando precisar de determinismo ou tooling externo.
- Escreva passos imperativos, com entradas e saidas bem definidas.
- Teste prompts contra a `description` para validar se a skill dispara quando deveria.
- Use `references/` e `assets/` para reduzir repeticao no `SKILL.md`.
- Se uma skill nao aparecer apos alteracao, reinicie o Codex.

## Modelo inicial recomendado

```text
.agents/
  skills/
    minha-skill/
      SKILL.md
      agents/
        openai.yaml
      scripts/
      references/
      assets/
```

Exemplo inicial de `SKILL.md`:

```md
---
name: minha-skill
description: Use esta skill quando a tarefa exigir um fluxo bem definido para executar X. Nao use quando a solicitacao for Y ou Z.
---

Objetivo:
- Fazer X com consistencia.

Fluxo:
1. Ler a entrada relevante.
2. Validar as precondicoes.
3. Executar o processo principal.
4. Produzir a saida no formato esperado.

Entradas esperadas:
- arquivo A
- texto B

Saida esperada:
- arquivo C
- resumo D
```

Exemplo inicial de `agents/openai.yaml`:

```yaml
interface:
  display_name: "Minha Skill"
  short_description: "Executa X com um fluxo padronizado"
  default_prompt: "Use $minha-skill para executar X com consistencia."

policy:
  allow_implicit_invocation: true
```

## Fontes oficiais

- Agent Skills: https://developers.openai.com/codex/skills
- Subagents: https://developers.openai.com/codex/subagents
- Configuration Reference: https://developers.openai.com/codex/config-reference

## Observacao final

Este guia foi escrito com base nas paginas oficiais acima. Quando houver duvida entre exemplos de repositorios e a documentacao do site, prefira a documentacao oficial do Codex.
