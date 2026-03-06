"""
Agent 7 — Security & Compliance Agent

Ensures the training programme covers AI data privacy, confidential data
protection, safe AI usage, and responsible AI policies.
"""


class SecurityComplianceAgent:
    """Generates the AI safety and compliance section of the curriculum."""

    name = "Security & Compliance Agent"

    def run(self) -> dict:
        """Return the complete AI safety and compliance framework."""
        return {
            "overview": self._overview(),
            "data_privacy_guidelines": self._data_privacy_guidelines(),
            "confidential_data_risks": self._confidential_data_risks(),
            "safe_usage_rules": self._safe_usage_rules(),
            "responsible_ai_policy": self._responsible_ai_policy(),
            "post_training_adoption_plan": self._post_training_adoption_plan(),
        }

    # ------------------------------------------------------------------
    # Private helpers
    # ------------------------------------------------------------------

    def _overview(self) -> str:
        return (
            "AI tools offer tremendous productivity benefits, but they also introduce "
            "data security and privacy risks if used carelessly. In a business context — "
            "especially in the export industry where you handle buyer contracts, pricing, "
            "banking details, and regulatory documents — it is critical that employees "
            "know the boundaries of safe AI usage.\n\n"
            "This section establishes the AI Safety Framework for the training programme, "
            "covering what data employees can and cannot share with AI tools, and how to "
            "use AI responsibly and professionally."
        )

    def _data_privacy_guidelines(self) -> dict:
        return {
            "principle": (
                "The Golden Rule: If data would cause harm to the company or clients "
                "if it became public, do NOT enter it into any AI tool."
            ),
            "safe_to_use_with_ai": [
                "Generic text descriptions without specific names or amounts",
                "Template structures and formatting requests",
                "Anonymised data (buyer name replaced with 'Buyer A')",
                "General business questions and research",
                "Excel formula requests with column descriptions (no real data)",
                "Public domain questions about regulations, HS codes, processes",
                "Improving grammar or tone of non-confidential text",
                "Creating SOPs and process documents using general descriptions",
            ],
            "never_use_with_ai": [
                "Full bank account numbers or IBAN / SWIFT codes",
                "Customer passwords or login credentials",
                "Confidential contract pricing or buyer-specific discount structures",
                "Personal employee data (salary, HR records, ID numbers)",
                "Raw tax returns, financial statements, or audit documents",
                "Internal legal communications or dispute records",
                "Buyer's private contact information without consent",
                "Unreleased product information or trade secrets",
            ],
            "approved_ai_tools": [
                "Microsoft Copilot (within company Microsoft 365 — data stays within tenant)",
                "ChatGPT (free/Plus) — use anonymised data only",
                "Grammarly (browser extension) — disable for confidential documents",
                "Perplexity AI — use for research and public information only",
                "Google Gemini (within company Google Workspace only, if applicable)",
            ],
            "unapproved_tools": [
                "Any AI tool that requires uploading company documents to unknown servers",
                "Browser AI extensions not approved by IT/management",
                "Free AI image tools that may store uploaded files",
                "WhatsApp AI bots for business documents",
            ],
        }

    def _confidential_data_risks(self) -> list:
        return [
            {
                "risk": "Data Training Risk",
                "description": (
                    "Some free AI tools use data submitted by users to improve their "
                    "AI models. This means content you type — including company pricing, "
                    "buyer details, or contract terms — could theoretically be used to "
                    "train the AI and potentially surface in other users' responses."
                ),
                "mitigation": "Always anonymise data. Disable data training in ChatGPT settings.",
            },
            {
                "risk": "Accidental Data Exposure",
                "description": (
                    "Employees may accidentally paste entire invoice files or contracts "
                    "into an AI tool thinking it is private. All text submitted to a "
                    "cloud-based AI tool is transmitted over the internet."
                ),
                "mitigation": "Establish a review habit: read what you are about to paste before submitting.",
            },
            {
                "risk": "AI Hallucination (False Information)",
                "description": (
                    "AI tools can generate incorrect information confidently. An AI "
                    "might provide wrong HS codes, incorrect regulations, or made-up "
                    "statistics. Acting on this without verification can cause "
                    "compliance failures."
                ),
                "mitigation": "Always verify AI-generated factual information against official sources before use.",
            },
            {
                "risk": "Over-Reliance on AI",
                "description": (
                    "If employees stop applying their own judgement and rely entirely "
                    "on AI outputs, errors can propagate undetected into documents, "
                    "financial records, and communications."
                ),
                "mitigation": (
                    "AI is an assistant, not a replacement for human review. "
                    "All AI outputs must be reviewed and approved by a responsible person."
                ),
            },
        ]

    def _safe_usage_rules(self) -> list:
        return [
            "RULE 1: Always review AI output before sending or using it — never send AI-generated content directly without reading it",
            "RULE 2: Replace all real names, amounts, and account numbers with placeholders before entering data into AI",
            "RULE 3: Use company-approved AI tools only (see Approved Tools list)",
            "RULE 4: Do not upload company documents (PDFs, contracts, invoices) to unapproved AI tools",
            "RULE 5: If in doubt, ask your manager before using AI for a specific task",
            "RULE 6: Disable ChatGPT data training: Settings → Data Controls → Improve the model → OFF",
            "RULE 7: Do not use AI for legal or compliance decisions — always involve the appropriate team",
            "RULE 8: Report any suspected data incident involving AI tools to management immediately",
            "RULE 9: AI-generated emails must be reviewed for tone and accuracy before sending to external parties",
            "RULE 10: Keep a record of any important AI outputs used in business decisions",
        ]

    def _responsible_ai_policy(self) -> dict:
        return {
            "policy_name": "Company AI Usage Policy — Summary for Employees",
            "effective_from": "To be set by management",
            "policy_points": [
                {
                    "point": "Approved Use",
                    "detail": (
                        "AI tools may be used to improve productivity in writing, "
                        "data analysis, document drafting, and research tasks, "
                        "subject to the data safety rules in this policy."
                    ),
                },
                {
                    "point": "Data Protection",
                    "detail": (
                        "Employees must not share customer personal data, company "
                        "financial records, contracts, or pricing information with "
                        "any public AI tool."
                    ),
                },
                {
                    "point": "Verification Obligation",
                    "detail": (
                        "All AI-generated content used for external communications, "
                        "financial records, or compliance documents must be reviewed "
                        "and verified by the responsible employee before use."
                    ),
                },
                {
                    "point": "Accountability",
                    "detail": (
                        "The employee who submits content for AI processing is "
                        "responsible for the accuracy of the final output. "
                        "'AI generated it' is not an excuse for errors."
                    ),
                },
                {
                    "point": "Reporting",
                    "detail": (
                        "Any misuse, suspected data breach, or harmful AI output "
                        "must be reported to the direct manager and IT department "
                        "within 24 hours."
                    ),
                },
                {
                    "point": "Training Requirement",
                    "detail": (
                        "All employees using AI tools in their work must complete "
                        "the approved AI Productivity Training programme before "
                        "accessing company-provided AI tool licences."
                    ),
                },
            ],
        }

    def _post_training_adoption_plan(self) -> dict:
        return {
            "title": "Post-Training AI Adoption Plan",
            "week_1": [
                "Each participant implements at least 1 AI task from their personal prompt library",
                "Manager checks in with team to answer any questions",
                "Participants share their first AI success story in team WhatsApp/email group",
            ],
            "week_2_4": [
                "Weekly 15-minute AI check-in added to team meeting agenda",
                "Teams submit examples of AI-assisted work for internal recognition",
                "Identify 3 repetitive processes per department to automate with AI in 30 days",
            ],
            "month_2_3": [
                "Compile a company-wide prompt playbook from the best team prompts",
                "Measure time saved: survey team and record productivity improvements",
                "Identify advanced users who can become internal AI champions",
                "Plan a 1-hour refresher session on new AI tool features",
            ],
            "success_metrics": [
                "Number of employees actively using AI tools daily",
                "Average time saved per employee per day (target: 1 hour)",
                "Reduction in email drafting time",
                "Reduction in Excel formula errors",
                "Number of AI-assisted reports and documents produced",
                "Employee confidence score in post-training survey vs 30-day follow-up survey",
            ],
        }
