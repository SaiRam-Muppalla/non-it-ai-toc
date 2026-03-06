"""
Agent 3 — Tool Discovery Agent

Identifies the best practical AI tools that non-tech employees can use,
focusing on simplicity and immediate business value.
"""


class ToolDiscoveryAgent:
    """Discovers and evaluates AI tools suitable for non-technical staff."""

    name = "Tool Discovery Agent"

    def run(self) -> list:
        """Return a list of recommended AI tools with details for each."""
        return self._tools()

    # ------------------------------------------------------------------
    # Private helpers
    # ------------------------------------------------------------------

    def _tools(self) -> list:
        return [
            {
                "tool": "ChatGPT (by OpenAI)",
                "website": "https://chat.openai.com",
                "cost": "Free tier available; ChatGPT Plus at ~$20/month",
                "what_it_does": (
                    "A conversational AI assistant that can write emails, summarise "
                    "documents, generate Excel formulas, answer questions, draft reports, "
                    "and much more — all through simple typed instructions."
                ),
                "how_it_helps_employees": [
                    "Write professional emails in seconds",
                    "Generate Excel formulas without learning syntax",
                    "Summarise long documents or meeting notes",
                    "Create first drafts of reports and letters",
                    "Answer business questions in plain language",
                ],
                "example_workflow": (
                    "Operations staff receives a buyer complaint email. Instead of spending "
                    "20 minutes crafting a response, they paste the complaint into ChatGPT "
                    "and ask it to write a professional, empathetic reply. They review, "
                    "adjust the tone slightly, and send in 5 minutes."
                ),
                "example_prompt": (
                    'Act as a professional export manager. Write a polite and professional '
                    'reply email to an international buyer who is complaining that their '
                    'shipment of [product] arrived 5 days late. Apologise, explain that it '
                    'was due to port congestion, and assure them of on-time delivery for '
                    'future orders. Keep the tone professional and friendly.'
                ),
            },
            {
                "tool": "Microsoft Copilot",
                "website": "https://copilot.microsoft.com",
                "cost": "Free version available; Microsoft 365 Copilot requires M365 Business subscription",
                "what_it_does": (
                    "Microsoft's AI assistant built directly into Word, Excel, Outlook, "
                    "PowerPoint, and Teams. It understands your documents and data and can "
                    "help you write, summarise, analyse, and create without leaving the "
                    "Office apps you already use."
                ),
                "how_it_helps_employees": [
                    "Summarise email threads in Outlook with one click",
                    "Generate Excel formulas and charts from plain-English instructions",
                    "Draft Word documents and reports",
                    "Create PowerPoint presentations from a document",
                    "Get meeting summaries automatically in Teams",
                ],
                "example_workflow": (
                    "An accounts executive opens a long email thread in Outlook. Copilot "
                    "summarises the 25-message thread into 5 key points, highlighting the "
                    "pending action items. The executive responds to the key points in "
                    "under 3 minutes."
                ),
                "example_prompt": (
                    "Summarise this email thread and list the 3 most important action items "
                    "that need my attention today."
                ),
            },
            {
                "tool": "Grammarly AI",
                "website": "https://www.grammarly.com",
                "cost": "Free tier available; Grammarly Business from $15/user/month",
                "what_it_does": (
                    "An AI writing assistant that checks grammar, spelling, and tone, and "
                    "can now rewrite and improve entire emails or documents. Works as a "
                    "browser plugin and integrates with Outlook and Word."
                ),
                "how_it_helps_employees": [
                    "Fix grammar and spelling errors automatically",
                    "Improve the professional tone of emails",
                    "Rewrite unclear sentences for better clarity",
                    "Suggest shorter, punchier alternatives to wordy text",
                    "Detect overly casual or unprofessional language",
                ],
                "example_workflow": (
                    "An admin assistant drafts a formal letter to a government office. "
                    "Grammarly flags 3 grammatical errors, 2 tone issues, and suggests "
                    "rewriting the opening paragraph to sound more professional. The letter "
                    "is polished in 2 minutes."
                ),
                "example_prompt": (
                    "Improve the tone of this email to sound more formal and professional, "
                    "while keeping the message clear and concise."
                ),
            },
            {
                "tool": "Perplexity AI",
                "website": "https://www.perplexity.ai",
                "cost": "Free tier available; Perplexity Pro at ~$20/month",
                "what_it_does": (
                    "An AI-powered search and research tool that answers questions with "
                    "cited sources. Unlike ChatGPT, it searches the internet in real time "
                    "and provides up-to-date answers with references."
                ),
                "how_it_helps_employees": [
                    "Research import/export regulations for new markets",
                    "Find HS codes for products",
                    "Look up freight rates and shipping guidelines",
                    "Research country-specific documentation requirements",
                    "Get quick answers to business and compliance questions",
                ],
                "example_workflow": (
                    "A documentation officer needs to know the documentation requirements "
                    "for exporting garments to the EU. They ask Perplexity, which provides "
                    "a current, sourced answer in 30 seconds, including links to official "
                    "EU customs guidelines."
                ),
                "example_prompt": (
                    "What are the current customs documentation requirements for exporting "
                    "ready-made garments from India to the European Union in 2024?"
                ),
            },
            {
                "tool": "Google Gemini",
                "website": "https://gemini.google.com",
                "cost": "Free tier available; Gemini Advanced from ~$20/month",
                "what_it_does": (
                    "Google's AI assistant integrated with Google Workspace (Docs, Sheets, "
                    "Gmail, Drive). Helps users write, summarise, analyse data, and search "
                    "across their documents."
                ),
                "how_it_helps_employees": [
                    "Summarise long documents in Google Docs",
                    "Draft emails in Gmail",
                    "Analyse data in Google Sheets",
                    "Search across Drive files for specific information",
                    "Create presentations in Google Slides",
                ],
                "example_workflow": (
                    "An admin staff member asks Gemini in Gmail to draft a meeting "
                    "invitation with agenda for a quarterly review meeting. Gemini generates "
                    "a professional invite with agenda structure in 30 seconds."
                ),
                "example_prompt": (
                    "Draft a meeting invitation email for our quarterly export performance "
                    "review. Include an agenda covering: shipment volumes, top buyers, "
                    "pending documentation issues, and next quarter targets."
                ),
            },
            {
                "tool": "Notion AI",
                "website": "https://www.notion.so/product/ai",
                "cost": "Notion AI add-on at $10/user/month",
                "what_it_does": (
                    "AI built into Notion workspace for writing, summarising, and organising "
                    "notes, documents, and wikis. Helps teams maintain shared knowledge "
                    "bases and SOPs."
                ),
                "how_it_helps_employees": [
                    "Write and organise SOPs and process documents",
                    "Summarise meeting notes automatically",
                    "Generate structured reports from rough notes",
                    "Create company knowledge bases and FAQs",
                    "Organise team documentation in one searchable place",
                ],
                "example_workflow": (
                    "After a vendor negotiation meeting, an operations manager pastes raw "
                    "meeting notes into Notion. Notion AI converts them into structured "
                    "minutes with decision points, action items, and owners clearly listed."
                ),
                "example_prompt": (
                    "Convert these rough meeting notes into structured minutes with: "
                    "1) Attendees, 2) Key decisions made, 3) Action items with owners, "
                    "4) Next meeting date."
                ),
            },
            {
                "tool": "Zapier (Basic Automation)",
                "website": "https://www.zapier.com",
                "cost": "Free tier available (100 tasks/month); Starter from $20/month",
                "what_it_does": (
                    "A no-code automation tool that connects different apps and automates "
                    "workflows. For example: automatically save email attachments to a "
                    "folder, or send a notification when a spreadsheet is updated."
                ),
                "how_it_helps_employees": [
                    "Auto-save email attachments to organised folders",
                    "Send notifications when a shared spreadsheet changes",
                    "Create calendar events from emails automatically",
                    "Move data between tools without manual copy-pasting",
                    "Automate routine administrative tasks",
                ],
                "example_workflow": (
                    "Whenever a buyer sends an invoice via email, Zapier automatically "
                    "saves the attachment to the shared 'Invoices Received' folder on "
                    "OneDrive and adds a row to the invoice tracking spreadsheet — "
                    "no manual action needed."
                ),
                "example_prompt": (
                    "When a new email arrives in Outlook with the subject containing "
                    "'Invoice', save the attachment to the OneDrive folder 'Buyer Invoices' "
                    "and add a new row to the Excel tracking sheet."
                ),
            },
            {
                "tool": "Excel AI — Ideas / Copilot in Excel",
                "website": "https://support.microsoft.com/excel",
                "cost": "Included with Microsoft 365 subscription",
                "what_it_does": (
                    "Built-in AI features in Excel that automatically suggest insights, "
                    "create pivot tables, generate charts, and write formulas based on your "
                    "data — all without requiring any formula knowledge."
                ),
                "how_it_helps_employees": [
                    "Get automatic data insights with one click (Ideas feature)",
                    "Generate formulas by describing what you want in plain English",
                    "Create charts and visualisations automatically",
                    "Identify trends and anomalies in data",
                    "Get formula explanations in simple language",
                ],
                "example_workflow": (
                    "An accounts executive has 200 rows of expense data. They click "
                    "'Analyse Data' in Excel and within seconds get automatic charts showing "
                    "top expense categories, monthly trends, and unusual spikes — all "
                    "without writing a single formula."
                ),
                "example_prompt": (
                    "Write an Excel formula that adds up all values in column C where "
                    "column A says 'Freight' and column B is in the month of March."
                ),
            },
        ]
