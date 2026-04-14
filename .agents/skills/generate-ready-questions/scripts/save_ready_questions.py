import argparse
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


ROOT_DIR = Path(__file__).resolve().parents[2]
OUTPUT_DIR = ROOT_DIR / "questoes-prontas"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Normalize and save final ready-to-solve questions."
    )
    parser.add_argument(
        "--input-json",
        required=True,
        help="Path to a JSON file containing the final question set.",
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


def require_string_list(value: Any, field_name: str) -> list[str]:
    if not isinstance(value, list) or not value:
        raise SystemExit(f"O campo '{field_name}' deve ser uma lista nao vazia.")

    normalized: list[str] = []
    for item in value:
        if not isinstance(item, str) or not item.strip():
            raise SystemExit(
                f"Todos os itens do campo '{field_name}' devem ser strings nao vazias."
            )
        normalized.append(item.strip())
    return normalized


def normalize_question(item: Any, index: int) -> dict[str, Any]:
    if not isinstance(item, dict):
        raise SystemExit("Cada item em 'questoes' deve ser um objeto.")

    topico = item.get("topico")
    tipo = item.get("tipo")
    enunciado = item.get("enunciado")
    resposta_esperada = item.get("resposta_esperada")

    if not isinstance(topico, str) or not topico.strip():
        raise SystemExit("Cada questao precisa de um 'topico' nao vazio.")
    if not isinstance(tipo, str) or not tipo.strip():
        raise SystemExit("Cada questao precisa de um 'tipo' nao vazio.")
    if not isinstance(enunciado, str) or not enunciado.strip():
        raise SystemExit("Cada questao precisa de um 'enunciado' nao vazio.")
    if not isinstance(resposta_esperada, str) or not resposta_esperada.strip():
        raise SystemExit("Cada questao precisa de uma 'resposta_esperada' nao vazia.")

    skills = require_string_list(item.get("habilidades"), "habilidades")
    hints = require_string_list(item.get("dicas"), "dicas")

    return {
        "id": item.get("id", index),
        "topico": topico.strip(),
        "tipo": tipo.strip(),
        "enunciado": enunciado.strip(),
        "habilidades": skills,
        "resposta_esperada": resposta_esperada.strip(),
        "dicas": hints,
    }


def slugify(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-") or "questoes"


def build_output_payload(payload: dict[str, Any]) -> dict[str, Any]:
    title = require_text(payload, "titulo")
    discipline = require_text(payload, "disciplina")
    level = require_text(payload, "nivel_sugerido")
    source_file = require_text(payload, "origem_arquivo")

    questions = payload.get("questoes")
    if not isinstance(questions, list) or not questions:
        raise SystemExit("O campo 'questoes' deve ser uma lista nao vazia.")

    normalized_questions = [
        normalize_question(question, index)
        for index, question in enumerate(questions, start=1)
    ]

    return {
        "titulo": title,
        "disciplina": discipline,
        "nivel_sugerido": level,
        "origem_arquivo": source_file,
        "questoes": normalized_questions,
        "metadata": {
            "criado_em": datetime.now(timezone.utc).isoformat(),
            "schema": "questao-pronta-v1",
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
