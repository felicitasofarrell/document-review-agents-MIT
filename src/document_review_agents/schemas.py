from __future__ import annotations

from typing import Any, Dict, List, Literal, Optional

from pydantic import BaseModel, Field


ReviewStatus = Literal["approved", "needs_changes", "escalated"]
Severity = Literal["low", "medium", "high", "critical"]


class DocumentInput(BaseModel):
    document_id: str
    document_type: str
    title: str
    content: str
    metadata: Dict[str, Any] = Field(default_factory=dict)


class Finding(BaseModel):
    agent: str
    severity: Severity
    message: str
    field_name: Optional[str] = None
    suggestion: Optional[str] = None


class ReviewResult(BaseModel):
    document_id: str
    document_type: str
    status: ReviewStatus
    requires_human_review: bool
    findings: List[Finding] = Field(default_factory=list)
    summary: str


class ReviewResponse(BaseModel):
    raw_output: str
    parsed_output: Optional[ReviewResult] = None