# Document Review Agents

A multi-agent document review system built with **CrewAI** and **OpenAI** to evaluate internal documents for structure, completeness, language quality, and policy compliance.

This project was developed as part of an **MIT course on Agentic AI Systems**, with the goal of exploring how specialized AI agents can collaborate to perform structured operational reviews in a way that is auditable, modular, and extensible.

## Overview

Document-heavy workflows often rely on manual review processes that are slow, inconsistent, and difficult to scale. This project addresses that challenge by orchestrating a **crew of AI agents**, each responsible for a distinct review task:

- verifying required document structure,
- checking for missing metadata or incomplete fields,
- identifying ambiguous or risky language,
- consolidating findings into a review report,
- and assigning a final review outcome.

Rather than acting like a generic chatbot, the system is designed as an **operational AI workflow**: each agent has a clear responsibility, shared review standards, and structured outputs that can support real-world compliance and governance processes.

## Why this project

This repository was designed to demonstrate how **agentic systems** can be applied to practical document workflows in operations, legal, compliance, and governance settings.

It highlights:

- **multi-agent orchestration**
- **clear separation of responsibilities**
- **shared knowledge and centralized review standards**
- **deterministic tools combined with LLM reasoning**
- **structured, auditable outputs**
- **human review escalation when risk is detected**

## How it works

The system receives a structured document input and routes it through a CrewAI workflow composed of five agents:

### 1. Structure Reviewer
Checks whether the document includes all required sections for its type.

### 2. Completeness Reviewer
Validates required metadata fields such as owner, version, and effective date.

### 3. Language Reviewer
Detects ambiguous, weak, prohibited, or risky language that may reduce clarity or create compliance issues.

### 4. Report Writer
Consolidates findings from prior reviewers into a clean and normalized review summary.

### 5. Supervisor
Applies final decision rules to determine whether the document is:

- `approved`
- `needs_changes`
- `escalated`

## Project architecture

The project uses a hybrid architecture:

- **CrewAI agents** for task orchestration and semantic review
- **OpenAI models** for reasoning and language evaluation
- **deterministic tools** for hard checks such as required sections and missing metadata
- **shared knowledge documents** to keep standards separate from implementation logic

This makes the system more transparent and easier to maintain than a single monolithic prompt.

## Repository structure

```text
document-review-agents/
├── knowledge/
│   └── review_standard.md
├── examples/
│   ├── valid_policy.json
│   ├── missing_fields_policy.json
│   └── risky_language_policy.json
├── src/
│   └── document_review_agents/
│       ├── api.py
│       ├── crew.py
│       ├── main.py
│       ├── schemas.py
│       ├── service.py
│       ├── config/
│       │   ├── agents.yaml
│       │   └── tasks.yaml
│       └── tools/
│           └── review_tools.py
└── tests/
    └── test_tools.py