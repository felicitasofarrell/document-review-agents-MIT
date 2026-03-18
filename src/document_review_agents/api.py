from __future__ import annotations

from fastapi import FastAPI

from .schemas import DocumentInput, ReviewResponse
from .service import review_document

app = FastAPI(title="Document Review Agents", version="1.0.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/review", response_model=ReviewResponse)
def review(document: DocumentInput) -> ReviewResponse:
    return review_document(document)