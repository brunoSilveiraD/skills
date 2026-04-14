---
name: extract-key-points
description: Extract structured study material from raw texts focused on calculus, mathematics, physics, and other exact sciences. Use when Codex needs to read explanatory material, identify concepts, formulas, variables, prerequisites, traps, and solvable exercise ideas, then save that extraction as JSON in the `questoes-brutas` folder.
---

# Extract Material For Exact-Science Questions

Read the provided text fully before producing the extraction.

## Core Workflow

1. Identify the subject area when possible: algebra, geometry, trigonometry, limits, derivatives, integrals, linear algebra, physics, chemistry, or general exact sciences.
2. Separate definitions, formulas, procedures, assumptions, and worked examples from filler text.
3. Focus on material that helps create exercises a student can solve.
4. Preserve the technical meaning of the source; do not invent formulas or conclusions that are not supported by the text.
5. Convert the extraction into a structured JSON payload and save it with `scripts/save_raw_question_material.py`.

## What To Extract

- `titulo`: short label for the extracted material.
- `disciplina`: broad area such as calculo, algebra, fisica, geometria.
- `topicos_centrais`: the main concepts that should become question themes.
- `conceitos_fundamentais`: definitions, interpretations, or principles a student must understand.
- `formulas`: relevant formulas exactly as they appear or in faithful normalized form.
- `variaveis`: symbol meanings when the text defines them.
- `procedimentos`: step-by-step methods that can be turned into exercises.
- `pre_requisitos`: knowledge required before solving questions from this material.
- `armadilhas_comuns`: common mistakes, invalid assumptions, sign errors, domain restrictions, or unit issues.
- `ideias_de_questoes`: possible exercise prompts derived from the text.
- `nivel_sugerido`: one of `basico`, `intermediario`, or `avancado`.
- `trecho_fonte`: a short note describing the origin of the extraction.

## JSON Shape

Use this shape when preparing the payload for the script:

```json
{
  "titulo": "Introducao a derivadas",
  "disciplina": "calculo",
  "nivel_sugerido": "intermediario",
  "trecho_fonte": "capitulo sobre taxa de variacao e definicao de derivada",
  "topicos_centrais": [
    "taxa de variacao",
    "limite do quociente incremental",
    "interpretacao geometrica da derivada"
  ],
  "conceitos_fundamentais": [
    "A derivada mede a taxa de variacao instantanea de uma funcao.",
    "A derivada em um ponto pode ser interpretada como a inclinacao da reta tangente."
  ],
  "formulas": [
    "f'(x)=lim(h->0) (f(x+h)-f(x))/h"
  ],
  "variaveis": [
    {
      "simbolo": "h",
      "significado": "incremento aplicado a variavel independente"
    }
  ],
  "procedimentos": [
    "Montar o quociente incremental.",
    "Simplificar a expressao algebrica.",
    "Calcular o limite quando h tende a zero."
  ],
  "pre_requisitos": [
    "operacoes algbricas",
    "notacao de funcao",
    "conceito basico de limite"
  ],
  "armadilhas_comuns": [
    "substituir h=0 antes de simplificar a expressao",
    "errar sinais em expansoes algbricas"
  ],
  "ideias_de_questoes": [
    "Calcular a derivada de um polinomio pela definicao.",
    "Interpretar o significado fisico da derivada em um grafico posicao x tempo."
  ]
}
```

## Script

After creating the JSON payload, save it with:

```powershell
python scripts/save_raw_question_material.py --input-json caminho\para\payload.json
```

The script writes the normalized file into the project folder `questoes-brutas/`.

## Extraction Rules

- Keep the output in Portuguese unless the user explicitly asks for another language.
- Normalize mathematical notation only when that improves clarity without changing meaning.
- Remove duplicated topics and repeated formulas.
- Prefer extraction that can directly support question generation.
- If the source text is incomplete, say so in `trecho_fonte` or in one of the concept fields.
- Do not create question statements yet; create raw material for future question generation.
