from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, List, Type

from crewai.tools import BaseTool
from pydantic import BaseModel, Field


BASE_DIR = Path(__file__).resolve().parents[3]
KNOWLEDGE_FILE = BASE_DIR / "knowledge" / "review_standard.md"


REQUIRED_METADATA_BY_TYPE: Dict[str, List[str]] = {
    "policy": ["owner", "version", "effective_date"],
    "procedure": ["owner", "version", "effective_date"],
    "vendor_policy": ["owner", "version", "effective_date"],
}

REQUIRED_SECTIONS_BY_TYPE: Dict[str, List[str]] = {
    "policy": [
        "Purpose",
        "Scope",
        "Responsibilities",
        "Policy Statements",
        "Exceptions",
        "Approval",
    ],
    "procedure": [
        "Purpose",
        "Scope",
        "Steps",
        "Roles",
        "Exceptions",
        "Approval",
    ],
    "vendor_policy": [
        "Purpose",
        "Scope",
        "Responsibilities",
        "Security Requirements",
        "Exceptions",
        "Approval",
    ],
}

AMBIGUOUS_PHRASES = [
    "if possible",
    "as needed",
    "soon",
    "appropriate",
    "etc.",
    "somewhat",
    "usually",
    "when convenient",
    "in general",
]

PROHIBITED_PHRASES = [
    "ignore policy",
    "skip approval",
    "no review needed",
    "optional control",
    "bypass approval",
]


class LoadReviewStandardInput(BaseModel):
    query: str = Field(..., description="A short reason for loading the review standard.")


class LoadReviewStandardTool(BaseTool):
    name: str = "load_review_standard"
    description: str = (
        "Loads the central review policy and compliance standard used by all agents."
    )
    args_schema: Type[BaseModel] = LoadReviewStandardInput

    def _run(self, query: str) -> str:
        _ = query
        return KNOWLEDGE_FILE.read_text(encoding="utf-8")


class ValidateStructureInput(BaseModel):
    document_type: str = Field(..., description="Document type such as policy or procedure.")
    content: str = Field(..., description="Full plain text content of the document.")


class ValidateStructureTool(BaseTool):
    name: str = "validate_structure"
    description: str = (
        "Checks whether the document contains all required sections for its document type."
    )
    args_schema: Type[BaseModel] = ValidateStructureInput

    def _run(self, document_type: str, content: str) -> str:
        required_sections = REQUIRED_SECTIONS_BY_TYPE.get(document_type, [])
        content_lower = content.lower()

        findings = []
        for section in required_sections:
            if section.lower() not in content_lower:
                findings.append(
                    {
                        "agent": "StructureReviewer",
                        "severity": "high",
                        "message": f"Missing required section: {section}",
                        "field_name": section,
                        "suggestion": f"Add the '{section}' section to the document.",
                    }
                )

        return json.dumps(
            {
                "document_type": document_type,
                "required_sections": required_sections,
                "findings": findings,
            },
            ensure_ascii=False,
        )


class CheckRequiredMetadataInput(BaseModel):
    document_type: str = Field(..., description="Document type such as policy or procedure.")
    metadata_json: str = Field(..., description="Metadata serialized as a JSON string.")


class CheckRequiredMetadataTool(BaseTool):
    name: str = "check_required_metadata"
    description: str = (
        "Checks whether the document contains all required metadata fields for its type."
    )
    args_schema: Type[BaseModel] = CheckRequiredMetadataInput

    def _run(self, document_type: str, metadata_json: str) -> str:
        metadata = json.loads(metadata_json)
        required_fields = REQUIRED_METADATA_BY_TYPE.get(document_type, [])

        findings = []
        for field in required_fields:
            value = metadata.get(field)
            if value is None or (isinstance(value, str) and not value.strip()):
                findings.append(
                    {
                        "agent": "CompletenessReviewer",
                        "severity": "medium",
                        "message": f"Missing required metadata field: {field}",
                        "field_name": field,
                        "suggestion": f"Provide a valid value for '{field}'.",
                    }
                )

        return json.dumps(
            {
                "document_type": document_type,
                "required_metadata": required_fields,
                "findings": findings,
            },
            ensure_ascii=False,
        )


class RuleBasedLanguageInput(BaseModel):
    content: str = Field(..., description="Full document content in plain text.")


class RuleBasedLanguageTool(BaseTool):
    name: str = "rule_based_language_check"
    description: str = (
        "Detects ambiguous or prohibited language patterns using deterministic rules."
    )
    args_schema: Type[BaseModel] = RuleBasedLanguageInput

    def _run(self, content: str) -> str:
        findings = []
        content_lower = content.lower()

        for phrase in AMBIGUOUS_PHRASES:
            if phrase in content_lower:
                findings.append(
                    {
                        "agent": "LanguageReviewer",
                        "severity": "low",
                        "message": f"Ambiguous phrase detected: '{phrase}'",
                        "suggestion": f"Replace '{phrase}' with more precise language.",
                    }
                )

        for phrase in PROHIBITED_PHRASES:
            if phrase in content_lower:
                findings.append(
                    {
                        "agent": "LanguageReviewer",
                        "severity": "critical",
                        "message": f"Prohibited phrase detected: '{phrase}'",
                        "suggestion": f"Remove or rewrite '{phrase}'.",
                    }
                )

        return json.dumps({"findings": findings}, ensure_ascii=False)