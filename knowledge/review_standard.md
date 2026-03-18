# Document Review Standard

This document defines the baseline review policy used by the document review crew.

All agents must use this standard as the primary source of truth before issuing findings.

---

## 1. Supported document types

The review system currently supports the following document types:

- policy
- procedure
- vendor_policy

If the document type is unknown, reviewers should still identify obvious issues, but they must avoid inventing requirements that are not listed in this standard.

---

## 2. Required metadata

### policy
Required metadata fields:
- owner
- version
- effective_date

### procedure
Required metadata fields:
- owner
- version
- effective_date

### vendor_policy
Required metadata fields:
- owner
- version
- effective_date

### Metadata review rules

- Missing metadata must be reported as a finding.
- Blank metadata values must be treated as missing.
- The `owner` field is critical.
- The `effective_date` field is critical.
- Missing critical metadata may require escalation.

---

## 3. Required sections

### policy
Required sections:
- Purpose
- Scope
- Responsibilities
- Policy Statements
- Exceptions
- Approval

### procedure
Required sections:
- Purpose
- Scope
- Steps
- Roles
- Exceptions
- Approval

### vendor_policy
Required sections:
- Purpose
- Scope
- Responsibilities
- Security Requirements
- Exceptions
- Approval

### Structure review rules

- Missing required sections must be reported as findings.
- The following sections are considered critical:
  - Purpose
  - Scope
  - Approval
- Missing critical sections may require escalation.

---

## 4. Ambiguous language

The following expressions should be flagged because they weaken clarity, accountability, or enforceability:

- if possible
- as needed
- soon
- appropriate
- etc.
- somewhat
- usually
- when convenient
- in general

### Ambiguous language review rules

- Ambiguous wording should usually be marked as low or medium severity.
- If the ambiguity creates meaningful compliance or operational risk, severity may be increased.
- Reviewers should suggest clearer wording whenever possible.

---

## 5. Prohibited language

The following expressions should be treated as severe findings:

- ignore policy
- skip approval
- no review needed
- optional control
- bypass approval

### Prohibited language review rules

- Prohibited language should be treated as critical unless there is a very strong reason not to.
- Documents containing prohibited language should usually be escalated.
- Reviewers must explain why the phrase is risky.

---

## 6. Final decision policy

The supervisor agent must assign one of the following statuses:

### approved
Use this status when:
- no material issues are found
- the document is complete
- the document contains no risky or prohibited language

### needs_changes
Use this status when:
- the document has non-critical issues
- revisions are needed before approval
- the issues do not create immediate material risk

### escalated
Use this status when:
- prohibited language is present
- critical sections are missing
- critical metadata is missing
- the wording creates material compliance, legal, or operational risk

---

## 7. Human review policy

The field `requires_human_review` must follow these rules:

- `false` only when the document is approved
- `true` when the document needs changes
- `true` when the document is escalated

---

## 8. Reviewer behavior rules

All agents must follow these principles:

- Do not invent findings.
- Do not report issues that are not grounded in the document or this standard.
- Be conservative and precise.
- Avoid duplicates when the same issue is already identified.
- Prefer concise, operational language.
- Suggestions must be actionable and specific.

---

## 9. Output expectations

All review findings should be:

- specific
- grounded in evidence
- relevant to the document
- written in professional language

Each finding should ideally include:

- agent
- severity
- message
- field_name when relevant
- suggestion when possible

---

## 10. Example interpretation

### Example: ambiguous wording
Phrase:
- "Access should be reviewed if possible"

Interpretation:
- ambiguous accountability
- unclear ownership
- weak enforceability

Suggested rewrite:
- "Access must be reviewed by the Security Team before approval."

### Example: prohibited wording
Phrase:
- "No review needed"

Interpretation:
- removes control mechanism
- creates governance risk
- should be treated as critical

Suggested rewrite:
- "All exceptions require documented review and approval."