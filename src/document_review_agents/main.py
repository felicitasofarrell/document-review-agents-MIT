from __future__ import annotations

import json
import sys
from pathlib import Path

from .schemas import DocumentInput
from .service import review_document


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python -m src.document_review_agents.main <path_to_document_json>")
        raise SystemExit(1)

    file_path = Path(sys.argv[1])
    if not file_path.exists():
        print(f"File not found: {file_path}")
        raise SystemExit(1)

    payload = json.loads(file_path.read_text(encoding="utf-8"))
    document = DocumentInput.model_validate(payload)
    response = review_document(document)

    if response.parsed_output is not None:
        print(response.parsed_output.model_dump_json(indent=2))
    else:
        print(response.raw_output)


if __name__ == "__main__":
    main()