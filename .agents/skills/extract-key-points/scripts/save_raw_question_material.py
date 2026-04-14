import argparse
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


ROOT_DIR = Path(__file__).resolve().parents[2]
OUTPUT_DIR = ROOT_DIR / "questoes-brutas"
REQUIRED_LIST_FIELDS = [
    "topicos_centrais",
    "conceitos_fundamentais",
    "formulas",
    "procedimentos",
    "pre_requisitos",
    "armadilhas_comuns",
    "ideias_de_questoes",
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Normalize and save raw study material for question generation."
    )
    parser.add_argument(
        "--input-json",
        required=True,
        help="Path to a JSON file containing the extracted raw material.",
    )
    parser.add_argument(
        "--slug",
        help="Optional custom file slug. Defaults to a slug generated from the title.",
    )
    return parser.parse_args()


def load_payload(path: Path) -> dict[str, Any]:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise SystemExit(f"Arquivo JSON nao encontrado: {path}") from exc
    except json.JSONDecodeError as exc:
        raise SystemExit(f"JSON invalido em {path}: {exc}") from exc


def require_text(payload: dict[str, Any], key: str) -> str:
    value = payload.get(key)
    if not isinstance(value, str) or not value.strip():
        raise SystemExit(f"O campo '{key}' deve ser uma string nao vazia.")
    return value.strip()


def require_list_of_strings(payload: dict[str, Any], key: str) -> list[str]:
    value = payload.get(key)
    if not isinstance(value, list) or not value:
        raise SystemExit(f"O campo '{key}' deve ser uma lista nao vazia.")

    cleaned_items: list[str] = []
    for item in value:
        if not isinstance(item, str) or not item.strip():
            raise SystemExit(f"O campo '{key}' deve conter apenas strings nao vazias.")
        cleaned_items.append(item.strip())

    return cleaned_items


def normalize_variables(payload: dict[str, Any]) -> list[dict[str, str]]:
    variables = payload.get("variaveis", [])
    if variables is None:
        return []
    if not isinstance(variables, list):
        raise SystemExit("O campo 'variaveis' deve ser uma lista.")

    normalized: list[dict[str, str]] = []
    for item in variables:
        if not isinstance(item, dict):
            raise SystemExit("Cada item em 'variaveis' deve ser um objeto.")

        symbol = item.get("simbolo")
        meaning = item.get("significado")
        if not isinstance(symbol, str) or not symbol.strip():
            raise SystemExit("Cada variavel precisa de um campo 'simbolo' nao vazio.")
        if not isinstance(meaning, str) or not meaning.strip():
            raise SystemExit("Cada variavel precisa de um campo 'significado' nao vazio.")

        normalized.append(
            {"simbolo": symbol.strip(), "significado": meaning.strip()}
        )

    return normalized


def slugify(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-") or "material"


def build_output_payload(payload: dict[str, Any]) -> dict[str, Any]:
    titulo = require_text(payload, "titulo")
    disciplina = require_text(payload, "disciplina")
    nivel_sugerido = require_text(payload, "nivel_sugerido")
    trecho_fonte = require_text(payload, "trecho_fonte")

    return {
        "titulo": titulo,
        "disciplina": disciplina,
        "nivel_sugerido": nivel_sugerido,
        "trecho_fonte": trecho_fonte,
        "topicos_centrais": require_list_of_strings(payload, "topicos_centrais"),
        "conceitos_fundamentais": require_list_of_strings(
            payload, "conceitos_fundamentais"
        ),
        "formulas": require_list_of_strings(payload, "formulas"),
        "variaveis": normalize_variables(payload),
        "procedimentos": require_list_of_strings(payload, "procedimentos"),
        "pre_requisitos": require_list_of_strings(payload, "pre_requisitos"),
        "armadilhas_comuns": require_list_of_strings(payload, "armadilhas_comuns"),
        "ideias_de_questoes": require_list_of_strings(payload, "ideias_de_questoes"),
        "metadata": {
            "criado_em": datetime.now(timezone.utc).isoformat(),
            "schema": "questao-bruta-v1",
        },
    }


def write_output(payload: dict[str, Any], slug: str) -> Path:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    output_path = OUTPUT_DIR / f"{slug}.json"
    output_path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return output_path


def main() -> None:
    args = parse_args()
    input_path = Path(args.input_json).resolve()
    raw_payload = load_payload(input_path)
    output_payload = build_output_payload(raw_payload)
    slug = args.slug.strip() if args.slug else slugify(output_payload["titulo"])
    output_path = write_output(output_payload, slug)
    print(output_path)


if __name__ == "__main__":
    main()
