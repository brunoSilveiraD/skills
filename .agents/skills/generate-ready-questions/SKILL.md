---
name: generate-ready-questions
description: Read JSON files from the raw question-material pipeline and turn them into ready-to-solve question sets for calculus, mathematics, physics, and other exact sciences. Use when Codex needs to open a file from `questoes-brutas`, draft solvable questions based on the extracted material, and save the final JSON in the `questoes-prontas` folder.
---

# Generate Ready Questions

Read the source JSON from `questoes-brutas` before drafting any exercise.

## Core Workflow

1. Open a raw-material JSON file created by the extraction skill.
2. Use `topicos_centrais`, `conceitos_fundamentais`, `formulas`, `procedimentos`, and `armadilhas_comuns` to design clear exercises.
3. Create questions that are coherent with the indicated difficulty level.
4. Prefer questions that can actually be solved from the provided material and prerequisites.
5. Save the final result with `scripts/save_ready_questions.py`.

## Question Design Rules

- Write in Portuguese unless the user asks otherwise.
- Keep mathematical statements precise and unambiguous.
- Include enough data for the student to solve the exercise.
- Avoid depending on hidden assumptions not present in the raw JSON.
- Balance conceptual questions and calculation questions when the material supports both.
- Use the listed common traps to create distractors, warnings, or careful wording.

## Output Shape

Use this JSON shape before calling the script:

```json
{
  "titulo": "Lista sobre derivadas",
  "disciplina": "calculo",
  "nivel_sugerido": "intermediario",
  "origem_arquivo": "introducao-a-derivadas.json",
  "questoes": [
    {
      "id": 1,
      "topico": "definicao de derivada",
      "tipo": "dissertativa",
      "enunciado": "Use a definicao de derivada para calcular a derivada de f(x)=x^2.",
      "habilidades": [
        "montar quociente incremental",
        "calcular limite"
      ],
      "resposta_esperada": "O aluno deve obter f'(x)=2x.",
      "dicas": [
        "Expanda (x+h)^2 antes de simplificar.",
        "Nao substitua h=0 antes de cancelar termos."
      ]
    }
  ]
}
```

## Script

After preparing the final JSON payload, save it with:

```powershell
python scripts/save_ready_questions.py --input-json caminho\para\payload.json
```

The script writes the normalized file into the project folder `questoes-prontas/`.

## Quality Checks

- Ensure every question matches the discipline and level.
- Ensure `resposta_esperada` is concise but sufficient for correction.
- Ensure `habilidades` is aligned with the source material.
- Ensure the set does not repeat the same exercise with cosmetic wording changes.
