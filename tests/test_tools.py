from src.document_review_agents.tools.review_tools import (
    CheckRequiredMetadataTool,
    RuleBasedLanguageTool,
    ValidateStructureTool,
)


def test_validate_structure_detects_missing_section():
    tool = ValidateStructureTool()
    result = tool._run(
        document_type="policy",
        content="Purpose\nText\nScope\nText\nResponsibilities\nText",
    )
    assert "Approval" in result


def test_metadata_tool_detects_missing_owner():
    tool = CheckRequiredMetadataTool()
    result = tool._run(
        document_type="policy",
        metadata_json='{"version": "1.0", "effective_date": "2026-03-18"}',
    )
    assert "owner" in result


def test_rule_based_language_detects_prohibited_phrase():
    tool = RuleBasedLanguageTool()
    result = tool._run(
        content="This policy says no review needed in some situations."
    )
    assert "critical" in result