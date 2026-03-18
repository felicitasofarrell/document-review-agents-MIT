from __future__ import annotations

import json
from typing import Any, Optional

from .crew import DocumentReviewCrew
from .schemas import DocumentInput, ReviewResponse, ReviewResult


def _result_to_text(result: Any) -> str:
    if hasattr(result, "raw") and isinstance(result.raw, str):
        return result.raw
    return str(result)


def _try_parse_review_result(raw_text: str) -> Optional[ReviewResult]:
    try:
        payload = json.loads(raw_text)
        return ReviewResult.model_validate(payload)
    except Exception:
        return None


def review_document(document: DocumentInput) -> ReviewResponse:
    crew_instance = DocumentReviewCrew().crew()

    inputs = {
        "document_id": document.document_id,
        "document_type": document.document_type,
        "title": document.title,
        "content": document.content,
        "metadata_json": json.dumps(document.metadata, ensure_ascii=False),
        "document_json": document.model_dump_json(indent=2),
    }

    result = crew_instance.kickoff(inputs=inputs)
    raw_text = _result_to_text(result)
    parsed = _try_parse_review_result(raw_text)

    return ReviewResponse(
        raw_output=raw_text,
        parsed_output=parsed,
    )