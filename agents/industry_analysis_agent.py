"""
Agent 1 — Industry Analysis Agent

Understands the Export Industry workflow and identifies repetitive tasks
that AI can improve.
"""


class IndustryAnalysisAgent:
    """Analyses export industry workflows and surfaces AI opportunities."""

    name = "Industry Analysis Agent"

    def run(self) -> dict:
        """Return a structured industry analysis for the export sector."""
        return {
            "workflow_overview": self._workflow_overview(),
            "common_manual_tasks": self._common_manual_tasks(),
            "ai_opportunities": self._ai_opportunities(),
            "pain_points": self._pain_points(),
        }

    # ------------------------------------------------------------------
    # Private helpers
    # ------------------------------------------------------------------

    def _workflow_overview(self) -> str:
        return (
            "Export Industry Workflow Overview\n"
            "==================================\n\n"
            "An export company operates across multiple interdependent functions:\n\n"
            "1. ORDER MANAGEMENT\n"
            "   - Receiving purchase orders (POs) from international buyers via email\n"
            "   - Logging orders into Excel spreadsheets or ERP systems\n"
            "   - Confirming order details, quantities, pricing and delivery timelines\n\n"
            "2. DOCUMENTATION & COMPLIANCE\n"
            "   - Preparing export documents: Commercial Invoice, Packing List,\n"
            "     Certificate of Origin, Bill of Lading, Shipping Bill\n"
            "   - Coordinating with freight forwarders and customs agents\n"
            "   - Ensuring all documents meet destination-country regulations\n\n"
            "3. ACCOUNTS & FINANCE\n"
            "   - Raising invoices and tracking payments\n"
            "   - Managing foreign currency accounts (USD, EUR, GBP)\n"
            "   - Reconciling bank statements\n"
            "   - GST/customs duty calculations\n"
            "   - Expense categorisation and ledger entries\n\n"
            "4. VENDOR & SUPPLIER MANAGEMENT\n"
            "   - Placing purchase orders with domestic suppliers\n"
            "   - Following up on deliveries and resolving quality issues\n"
            "   - Maintaining supplier price lists in Excel\n\n"
            "5. LOGISTICS & SHIPMENT COORDINATION\n"
            "   - Booking containers and freight space\n"
            "   - Tracking shipment status\n"
            "   - Communicating container details to buyers and banks\n\n"
            "6. COMMUNICATION\n"
            "   - Daily email correspondence with buyers, suppliers, banks, forwarders\n"
            "   - Internal status updates via email or WhatsApp\n"
            "   - Maintaining email trails as documentation proof\n\n"
            "7. REPORTING\n"
            "   - Monthly export performance reports\n"
            "   - Accounts summaries for management\n"
            "   - Shipment status dashboards in Excel\n"
        )

    def _common_manual_tasks(self) -> list:
        return [
            {
                "team": "Accounts",
                "tasks": [
                    "Manually typing invoice data into Excel",
                    "Copy-pasting figures between spreadsheets",
                    "Writing payment reminder emails from scratch each time",
                    "Manually categorising expenses into ledger heads",
                    "Preparing month-end financial summaries by hand",
                    "Cross-checking bank statements row by row",
                    "Calculating GST and duty amounts using a calculator",
                ],
            },
            {
                "team": "Operations / Documentation",
                "tasks": [
                    "Re-typing order details from buyer emails into export documents",
                    "Creating packing lists and commercial invoices manually for every shipment",
                    "Searching through email folders to find a previous shipment document",
                    "Writing shipment update emails to buyers repeatedly",
                    "Filling the same data fields across multiple document templates",
                    "Manually checking if HS codes are correct for each product",
                ],
            },
            {
                "team": "Administration",
                "tasks": [
                    "Taking meeting notes by hand and typing them up later",
                    "Writing formal letters and reports from scratch",
                    "Organising files into folders manually",
                    "Printing, scanning, and re-naming documents one by one",
                    "Searching for old files without a naming system",
                    "Creating PowerPoint presentations for management reviews",
                ],
            },
        ]

    def _ai_opportunities(self) -> list:
        return [
            {
                "area": "Invoice & Document Generation",
                "opportunity": "AI can draft export invoices, packing lists, and certificates "
                "using data already available in emails or spreadsheets, cutting "
                "preparation time by up to 70%.",
                "impact": "High",
            },
            {
                "area": "Email Drafting",
                "opportunity": "AI email assistants can generate professional buyer and vendor "
                "emails in seconds given a few bullet-point inputs.",
                "impact": "High",
            },
            {
                "area": "Excel Automation",
                "opportunity": "AI can write complex Excel formulas, automate VLOOKUP/SUMIF "
                "tasks, and clean messy data in minutes.",
                "impact": "High",
            },
            {
                "area": "Data Cleaning",
                "opportunity": "AI can identify duplicates, fix inconsistent formats, and "
                "standardise spreadsheet data without manual effort.",
                "impact": "Medium",
            },
            {
                "area": "Report Generation",
                "opportunity": "AI can summarise spreadsheet data into management-ready reports "
                "and highlight key trends automatically.",
                "impact": "High",
            },
            {
                "area": "Meeting Notes",
                "opportunity": "AI transcription and summarisation tools can convert audio "
                "or rough notes into structured minutes of meetings.",
                "impact": "Medium",
            },
            {
                "area": "Document Summarisation",
                "opportunity": "AI can read long regulatory documents, LC terms, or contracts "
                "and produce a short summary of key obligations.",
                "impact": "Medium",
            },
            {
                "area": "File Organisation",
                "opportunity": "AI tools can suggest folder structures and auto-rename files "
                "based on content patterns.",
                "impact": "Low-Medium",
            },
        ]

    def _pain_points(self) -> list:
        return [
            "Employees spend 2–3 hours daily writing repetitive emails",
            "Shipment documents contain frequent data-entry errors from manual re-typing",
            "Month-end accounts closure takes 3–5 extra days due to manual reconciliation",
            "New staff take weeks to learn Excel formulas used internally",
            "Important files are hard to locate due to inconsistent naming conventions",
            "Meeting action items are lost because notes are incomplete",
            "Management reports take a full day to compile from raw spreadsheets",
            "Staff feel overwhelmed by volume of email and cannot prioritise effectively",
            "Compliance documents are sometimes sent with incorrect or outdated information",
            "No standard process for vendor communication leads to misunderstandings",
        ]
