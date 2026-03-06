# AI at Work — Corporate AI Training Curriculum for Non-IT Export Industry Staff

A **multi-agent corporate Learning & Development (L&D) curriculum design system** that generates a complete, corporate-grade AI productivity training programme for non-technical employees in the export industry.

---

## Overview

This system uses **8 specialist AI agents** that collaborate to design, validate, and produce a full training curriculum — including modules, tools, use cases, exercises, delivery plans, and safety guidelines — tailored specifically for export company staff such as accounts executives, operations staff, documentation teams, and administrative professionals.

The training programme produced by this system:

- Requires **no coding or programming knowledge** from participants
- Focuses entirely on **practical, real-world business tasks**
- Covers tools like **ChatGPT, Microsoft Copilot, Grammarly AI, and Excel AI**
- Includes **hands-on exercises** for email drafting, spreadsheet automation, export documentation, and data analysis
- Is designed for a **2-day in-person workshop** format

---

## The 8 Agents

| # | Agent | Role |
|---|-------|------|
| 1 | **Industry Analysis Agent** | Analyses export industry workflows and identifies AI automation opportunities |
| 2 | **Corporate L&D Architect Agent** | Designs the full 10-module curriculum with objectives and exercises |
| 3 | **Tool Discovery Agent** | Identifies and evaluates the best AI tools for non-technical staff |
| 4 | **Corporate Use Case Design Agent** | Creates realistic use cases for accounts, operations, and admin teams |
| 5 | **Hands-on Exercise Design Agent** | Designs 7 practical training exercises with prompts and expected outputs |
| 6 | **Training Delivery Design Agent** | Plans the 2-day workshop schedule, slides, and interactive activities |
| 7 | **Security & Compliance Agent** | Covers AI data privacy, safe usage rules, and responsible AI policy |
| 8 | **L&D Quality Audit Agent** | Audits the curriculum for completeness, practicality, and safety coverage |

---

## Repository Structure

```
non-it-ai-toc/
├── agents/
│   ├── industry_analysis_agent.py    # Agent 1
│   ├── ld_architect_agent.py         # Agent 2
│   ├── tool_discovery_agent.py       # Agent 3
│   ├── use_case_design_agent.py      # Agent 4
│   ├── exercise_design_agent.py      # Agent 5
│   ├── training_delivery_agent.py    # Agent 6
│   ├── security_compliance_agent.py  # Agent 7
│   └── quality_audit_agent.py        # Agent 8
├── curriculum/
│   ├── document_generator.py         # Renders curriculum to Markdown
│   └── AI_Training_Curriculum_Export_Industry.md  # Generated curriculum
├── tests/
│   └── test_curriculum_system.py     # 61 tests covering all agents
├── curriculum_orchestrator.py        # Coordinates all 8 agents
├── main.py                           # Entry point
└── README.md
```

---

## Generated Curriculum — 14 Sections

The system generates a complete **1900+ line Markdown document** covering:

1. Executive Summary
2. Client Context
3. Training Objectives
4. Industry Analysis
5. Full Curriculum Table of Contents (10 modules)
6. Detailed Module Breakdown
7. Tools and Platforms (8 tools)
8. Business Use Cases (10 use cases across 3 departments)
9. Hands-on Exercises (7 exercises)
10. Training Delivery Plan (2-day schedule)
11. Trainer Guidelines
12. AI Safety and Compliance
13. Post-Training Adoption Plan
14. Internal Audit Review

---

## Quick Start

**Generate the full curriculum:**

```bash
python main.py
```

This runs all 8 agents and produces:
- `curriculum/AI_Training_Curriculum_Export_Industry.md` — Full formatted curriculum
- `curriculum/curriculum_data.json` — Structured curriculum data (build artefact)

**Run the tests:**

```bash
python -m pytest tests/ -v
```

61 tests covering every agent, the orchestrator, and document generation.

---

## Curriculum Highlights

### 10 Training Modules

| Module | Title | Duration |
|--------|-------|----------|
| 1 | Introduction to AI for Business | 2 hours |
| 2 | AI for Email and Communication | 2.5 hours |
| 3 | AI for Excel and Spreadsheets | 3 hours |
| 4 | AI for Documentation and Reports | 2.5 hours |
| 5 | AI for Data Cleaning and Analysis | 2.5 hours |
| 6 | AI for Accounts Workflows | 3 hours |
| 7 | AI for Export Documentation | 3 hours |
| 8 | AI Productivity Tools — Hands-On Toolkit | 2.5 hours |
| 9 | AI Prompting Skills | 2 hours |
| 10 | AI Safety, Data Security, and Responsible Use | 1.5 hours |

### Sample Use Cases

- **Accounts:** Invoice analysis, expense categorisation, financial summary generation, Excel formula creation
- **Operations:** Export documentation drafting, shipment summaries, vendor communication emails
- **Admin:** Meeting notes summarisation, management report writing, file organisation

### AI Tools Covered

ChatGPT · Microsoft Copilot · Grammarly AI · Perplexity AI · Google Gemini · Notion AI · Zapier · Excel AI (Ideas/Copilot)

---

## Quality Assurance

The **Quality Audit Agent** (Agent 8) runs an automated internal audit checking:

- ✅ Minimum 8 modules present
- ✅ Minimum 6 use cases across departments
- ✅ Minimum 5 exercises included
- ✅ No programming or technical jargon in module content
- ✅ Every module has hands-on exercises
- ✅ Interactive activities in delivery plan
- ✅ All tools accessible without coding
- ✅ Export industry relevance throughout
- ✅ AI safety and compliance sections complete

The curriculum will only be finalised if the audit returns **PASS** with zero failures.
