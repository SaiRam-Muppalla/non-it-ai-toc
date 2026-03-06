"""
Agent 2 — Corporate L&D Architect Agent

Designs the full training curriculum including programme title, audience,
objectives, expected outcomes, and a detailed Table of Contents.
"""


class LDArchitectAgent:
    """Designs the complete corporate AI training curriculum."""

    name = "Corporate L&D Architect Agent"

    def run(self) -> dict:
        """Return the full curriculum architecture."""
        return {
            "program_title": self._program_title(),
            "target_audience": self._target_audience(),
            "training_objectives": self._training_objectives(),
            "expected_outcomes": self._expected_outcomes(),
            "table_of_contents": self._table_of_contents(),
        }

    # ------------------------------------------------------------------
    # Private helpers
    # ------------------------------------------------------------------

    def _program_title(self) -> str:
        return "AI at Work: A Practical AI Productivity Programme for Export Industry Professionals"

    def _target_audience(self) -> dict:
        return {
            "primary": [
                "Accounts Team",
                "Operations Staff",
                "Documentation Team",
                "Administrative Staff",
            ],
            "profile": (
                "Non-technical employees with little or no prior AI or programming "
                "experience. Comfortable with MS Office (Word, Excel, Outlook) and "
                "daily business email workflows."
            ),
            "org_type": "Export / Trading Company",
        }

    def _training_objectives(self) -> list:
        return [
            "Introduce AI concepts in plain, jargon-free language relevant to export business tasks",
            "Demonstrate how AI tools reduce time spent on repetitive, manual work",
            "Build confidence in using AI tools such as ChatGPT, Microsoft Copilot, and Excel AI",
            "Teach employees to write effective AI prompts for their specific job roles",
            "Show practical AI applications for email, spreadsheets, reports, and documents",
            "Establish safe and responsible AI usage habits to protect company data",
            "Create a culture of AI adoption across accounts, operations, and administration",
        ]

    def _expected_outcomes(self) -> list:
        return [
            "Employees can use AI to draft professional emails and documents in under 2 minutes",
            "Accounts team can use AI for Excel formulas, data cleaning, and financial summaries",
            "Operations staff can draft export documents and vendor communications with AI assistance",
            "Admin staff can generate meeting notes, reports, and presentations with AI tools",
            "All staff understand what company data should NOT be shared with AI tools",
            "At least 3 AI tools are adopted within 30 days of training completion",
            "Measurable time savings of 1–2 hours per employee per day within 60 days",
        ]

    def _table_of_contents(self) -> list:
        return [
            {
                "module_number": 1,
                "title": "Introduction to AI for Business",
                "duration": "2 hours",
                "learning_objectives": [
                    "Understand what AI is in simple, everyday language",
                    "Identify where AI is already being used in business",
                    "Recognise how AI can help with their own daily tasks",
                    "Overcome fear or hesitation about using AI tools",
                ],
                "key_topics": [
                    "What is AI? (No jargon — explained with everyday analogies)",
                    "AI vs Automation: What is the difference?",
                    "AI tools employees are probably already using (Google Translate, Grammarly)",
                    "How AI understands your instructions (prompts)",
                    "What AI can and cannot do",
                    "AI in the export industry: real examples",
                ],
                "business_use_cases": [
                    "Using AI to understand a complex import regulation quickly",
                    "Asking AI to explain a confusing LC (Letter of Credit) clause",
                ],
                "hands_on_exercises": [
                    "First prompt challenge: Ask ChatGPT a work-related question",
                    "Compare AI-generated answer to a manual answer for the same task",
                ],
                "real_life_examples": [
                    "A documentation officer asks ChatGPT to explain what HS Code 6203 means",
                    "An accounts executive asks Copilot to explain a bank reconciliation term",
                ],
            },
            {
                "module_number": 2,
                "title": "AI for Email and Communication",
                "duration": "2.5 hours",
                "learning_objectives": [
                    "Use AI to draft professional business emails quickly",
                    "Improve tone, clarity, and professionalism of written communication",
                    "Manage email replies and follow-ups with AI assistance",
                    "Adapt AI-generated emails to match company voice",
                ],
                "key_topics": [
                    "Writing effective AI prompts for email tasks",
                    "Drafting buyer/vendor emails using ChatGPT",
                    "Using Microsoft Copilot in Outlook",
                    "Proofreading and improving existing emails with Grammarly AI",
                    "Writing payment reminders, shipment updates, and complaint responses",
                    "Translating and adapting emails for international buyers",
                ],
                "business_use_cases": [
                    "Drafting a shipment delay notification to an international buyer",
                    "Writing a payment reminder to a domestic supplier",
                    "Replying to an angry customer complaint professionally",
                    "Translating a vendor quote from Hindi to English for management",
                ],
                "hands_on_exercises": [
                    "Draft a buyer update email using ChatGPT in under 3 minutes",
                    "Improve a poorly-written email draft using Grammarly AI",
                    "Write a payment follow-up email using a structured prompt",
                ],
                "real_life_examples": [
                    "Operations staff drafts 10 shipment update emails in 20 minutes using AI",
                    "Accounts officer sends a professional payment reminder without spending 30 minutes writing",
                ],
            },
            {
                "module_number": 3,
                "title": "AI for Excel and Spreadsheets",
                "duration": "3 hours",
                "learning_objectives": [
                    "Use AI to generate Excel formulas without needing to memorise them",
                    "Clean and organise messy spreadsheet data using AI",
                    "Create summaries and insights from raw data with AI help",
                    "Automate repetitive spreadsheet tasks with AI guidance",
                ],
                "key_topics": [
                    "Asking ChatGPT/Copilot to write Excel formulas (VLOOKUP, SUMIF, IF, COUNTIF)",
                    "Using Excel AI features (Ideas / Analyse Data)",
                    "Data cleaning: removing duplicates, fixing formats, standardising entries",
                    "Creating pivot table summaries with AI guidance",
                    "Generating charts and visual summaries",
                    "Using AI to explain what a formula does",
                ],
                "business_use_cases": [
                    "Accounts: Generating a formula to calculate outstanding invoice amounts",
                    "Operations: Cleaning a shipment tracker with inconsistent date formats",
                    "Admin: Summarising monthly expense data from a raw ledger sheet",
                ],
                "hands_on_exercises": [
                    "Use ChatGPT to generate 5 Excel formulas for a sample accounts sheet",
                    "Clean a deliberately messy spreadsheet using AI step-by-step instructions",
                    "Generate a pivot table summary from a raw export order list",
                ],
                "real_life_examples": [
                    "Accounts officer generates a SUMIF formula for category-wise expenses in 30 seconds",
                    "Operations team cleans 500 rows of shipment data in 10 minutes with AI guidance",
                ],
            },
            {
                "module_number": 4,
                "title": "AI for Documentation and Reports",
                "duration": "2.5 hours",
                "learning_objectives": [
                    "Use AI to draft export-related business documents",
                    "Summarise long documents and extract key information using AI",
                    "Generate management-ready reports from raw data",
                    "Improve the quality and consistency of company documents",
                ],
                "key_topics": [
                    "AI document drafting: commercial invoices, packing lists, cover letters",
                    "Using AI to summarise: LC documents, bank instructions, contracts",
                    "Generating Word reports from bullet-point data",
                    "Using Notion AI and Microsoft Copilot for document creation",
                    "Creating standard operating procedures (SOPs) with AI",
                    "Formatting and structuring professional reports",
                ],
                "business_use_cases": [
                    "Drafting a commercial invoice structure for a new buyer",
                    "Summarising an LC document to extract key obligations",
                    "Writing a monthly export performance report for management",
                    "Generating an SOP for the export documentation process",
                ],
                "hands_on_exercises": [
                    "Summarise a sample LC document using ChatGPT",
                    "Draft a monthly operations report from bullet-point data",
                    "Generate a packing list draft from an email with order details",
                ],
                "real_life_examples": [
                    "Documentation officer summarises a 12-page LC in 2 minutes",
                    "Manager gets a weekly team report generated in 5 minutes with AI",
                ],
            },
            {
                "module_number": 5,
                "title": "AI for Data Cleaning and Analysis",
                "duration": "2.5 hours",
                "learning_objectives": [
                    "Identify and fix data quality issues in spreadsheets using AI",
                    "Use AI to analyse data and surface meaningful insights",
                    "Prepare clean data for reports and management presentations",
                    "Understand basic data patterns using AI-powered tools",
                ],
                "key_topics": [
                    "Common data problems: duplicates, blanks, inconsistent formats",
                    "Step-by-step data cleaning using AI prompts",
                    "Using Excel AI (Ideas feature) to analyse spreadsheet data",
                    "Using ChatGPT to interpret data trends",
                    "Identifying anomalies in accounts or shipment data",
                    "Preparing data for management review",
                ],
                "business_use_cases": [
                    "Cleaning a vendor master list with inconsistent company names",
                    "Identifying top 5 buyers by order value using AI analysis",
                    "Spotting payment delays or outstanding invoices in accounts data",
                ],
                "hands_on_exercises": [
                    "Clean a provided messy data file using AI-guided steps",
                    "Use Excel Ideas to generate automatic insights on a sample dataset",
                    "Ask ChatGPT to identify patterns in a sample accounts spreadsheet",
                ],
                "real_life_examples": [
                    "Accounts team finds 15 duplicate vendor entries in their master sheet in 5 minutes",
                    "Manager sees automated trend chart for monthly shipment volumes with one click",
                ],
            },
            {
                "module_number": 6,
                "title": "AI for Accounts Workflows",
                "duration": "3 hours",
                "learning_objectives": [
                    "Apply AI to common accounts and finance tasks",
                    "Use AI for invoice analysis, expense categorisation, and reconciliation",
                    "Generate financial summaries and reports with AI",
                    "Reduce manual errors in accounts processes using AI assistance",
                ],
                "key_topics": [
                    "Invoice data extraction and verification using AI",
                    "Expense categorisation using AI prompts",
                    "Bank reconciliation support with AI",
                    "Financial summary generation from raw data",
                    "AI for GST/tax reference queries",
                    "Using Excel AI for accounts dashboards",
                ],
                "business_use_cases": [
                    "Extracting key fields from a set of invoices",
                    "Categorising 100 expense entries automatically",
                    "Generating a cash flow summary from a raw accounts sheet",
                    "Writing a month-end financial report for management",
                ],
                "hands_on_exercises": [
                    "Use AI to extract and organise data from 3 sample invoices",
                    "Categorise a list of expenses using ChatGPT prompts",
                    "Generate an accounts summary report from sample data",
                ],
                "real_life_examples": [
                    "Accounts officer processes 50 invoices in 1 hour instead of half a day",
                    "Month-end financial summary prepared in 30 minutes using AI-generated draft",
                ],
            },
            {
                "module_number": 7,
                "title": "AI for Export Documentation",
                "duration": "3 hours",
                "learning_objectives": [
                    "Use AI to draft and review export-specific documents",
                    "Reduce errors in export documentation through AI verification",
                    "Speed up document preparation workflows",
                    "Use AI to cross-check compliance requirements",
                ],
                "key_topics": [
                    "Export documentation overview: Invoice, Packing List, BL, COO, Shipping Bill",
                    "Using AI to draft commercial invoices from order emails",
                    "AI for checking document consistency and errors",
                    "Generating standard paragraphs for LCs and contracts",
                    "AI research for destination-country regulations",
                    "Using AI to create document checklists for each shipment",
                ],
                "business_use_cases": [
                    "Drafting a packing list from a buyer's purchase order email",
                    "Summarising LC terms and extracting key compliance deadlines",
                    "Creating a shipment document checklist for a new market",
                    "Checking an invoice against LC requirements using AI",
                ],
                "hands_on_exercises": [
                    "Draft a commercial invoice using ChatGPT from a sample PO email",
                    "Create a shipment checklist using AI for a new country of destination",
                    "Use AI to identify discrepancies in a provided document set",
                ],
                "real_life_examples": [
                    "Documentation officer drafts a full packing list in 8 minutes using AI",
                    "Operations team creates a country-specific compliance checklist in 15 minutes",
                ],
            },
            {
                "module_number": 8,
                "title": "AI Productivity Tools — Hands-On Toolkit",
                "duration": "2.5 hours",
                "learning_objectives": [
                    "Navigate and use 4–5 key AI tools comfortably",
                    "Choose the right AI tool for each type of work task",
                    "Integrate AI tools into daily workflows",
                    "Understand free vs paid AI tool options",
                ],
                "key_topics": [
                    "ChatGPT — for writing, analysis, and Q&A",
                    "Microsoft Copilot — embedded in Word, Excel, Outlook, Teams",
                    "Grammarly AI — for professional writing and email quality",
                    "Perplexity AI — for research and factual queries",
                    "Google Gemini — for document summarisation and drafting",
                    "Zapier — for simple workflow automation between apps",
                    "Excel AI (Ideas/Copilot) — for spreadsheet intelligence",
                    "Tool comparison: which tool to use for which task",
                ],
                "business_use_cases": [
                    "Using Copilot in Outlook to draft a weekly update email",
                    "Using Grammarly to improve a formal vendor complaint letter",
                    "Using Perplexity to research import regulations for a new market",
                    "Using Zapier to auto-send a notification when a file is uploaded to a folder",
                ],
                "hands_on_exercises": [
                    "Tool test: perform the same task using 2 different AI tools and compare",
                    "Set up and use Microsoft Copilot in Outlook and Excel",
                    "Research a business question using Perplexity and summarise findings",
                ],
                "real_life_examples": [
                    "Staff member sets up Grammarly as browser extension in 5 minutes",
                    "Operations team uses Copilot in Teams to get meeting summaries automatically",
                ],
            },
            {
                "module_number": 9,
                "title": "AI Prompting Skills — Getting the Best Results",
                "duration": "2 hours",
                "learning_objectives": [
                    "Write clear and effective AI prompts for business tasks",
                    "Use role, context, and instruction in prompts for better results",
                    "Refine and iterate on AI outputs",
                    "Build a personal library of useful prompts for daily work",
                ],
                "key_topics": [
                    "What is a prompt and why does it matter?",
                    "The RICE Prompt Framework: Role, Instruction, Context, Example",
                    "Common prompt mistakes and how to avoid them",
                    "Prompts for email, reports, Excel, documentation",
                    "Iterating: how to follow up and improve AI responses",
                    "Building a personal prompt library",
                    "Team prompt sharing and standardisation",
                ],
                "business_use_cases": [
                    "Using a role-based prompt to get an expert-level email draft",
                    "Using context-rich prompts to get accurate invoice summaries",
                    "Iterating on a report draft to match management expectations",
                ],
                "hands_on_exercises": [
                    "Rewrite 3 weak prompts into strong prompts and compare outputs",
                    "Build a personal prompt library with 10 prompts for your job role",
                    "Group prompt challenge: best email prompt competition",
                ],
                "real_life_examples": [
                    "Weak prompt vs strong prompt comparison for a vendor email",
                    "Documentation officer improves their packing list prompt across 3 iterations",
                ],
            },
            {
                "module_number": 10,
                "title": "AI Safety, Data Security, and Responsible Use",
                "duration": "1.5 hours",
                "learning_objectives": [
                    "Understand what data should never be shared with AI tools",
                    "Know the company's AI usage policy",
                    "Identify potential risks of AI tools in a business context",
                    "Use AI responsibly and professionally",
                ],
                "key_topics": [
                    "What data is confidential? (Pricing, customer data, bank details, contracts)",
                    "Safe vs unsafe AI usage with real examples",
                    "Understanding AI data storage and privacy policies",
                    "How to anonymise data before using AI tools",
                    "Company AI usage do's and don'ts",
                    "Verifying AI outputs: never trust blindly",
                    "What to do if an AI tool produces incorrect information",
                    "Responsible AI: fairness, accuracy, and accountability",
                ],
                "business_use_cases": [
                    "Identifying which parts of an invoice to redact before pasting into ChatGPT",
                    "Understanding what Copilot does with company data in Microsoft 365",
                    "Scenario: What happens if you paste customer banking details into AI?",
                ],
                "hands_on_exercises": [
                    "Data redaction exercise: identify sensitive fields in sample documents",
                    "Policy quiz: What would you do? (6 real-life scenarios)",
                    "Review and discuss a sample company AI usage policy",
                ],
                "real_life_examples": [
                    "How a company's pricing data was inadvertently exposed via public AI tool",
                    "Correct way to use AI for financial summaries without sharing raw account numbers",
                ],
            },
        ]
