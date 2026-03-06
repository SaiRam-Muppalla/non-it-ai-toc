"""
Agent 4 — Corporate Use Case Design Agent

Creates realistic use cases for the export company covering accounts,
operations, and administration teams.

Each use case follows the structure:
  Problem → AI Solution → Example Prompt → Output Example
"""


class UseCaseDesignAgent:
    """Generates department-specific AI use cases for an export company."""

    name = "Corporate Use Case Design Agent"

    def run(self) -> dict:
        """Return all use cases organised by department."""
        return {
            "accounts_team": self._accounts_use_cases(),
            "operations_team": self._operations_use_cases(),
            "administration": self._administration_use_cases(),
        }

    # ------------------------------------------------------------------
    # Private helpers
    # ------------------------------------------------------------------

    def _accounts_use_cases(self) -> list:
        return [
            {
                "use_case": "Invoice Analysis",
                "team": "Accounts",
                "problem": (
                    "The accounts team receives 30–50 invoices weekly from different "
                    "suppliers in varying formats. Manually extracting key data (vendor "
                    "name, invoice number, amount, due date) takes 2–3 hours."
                ),
                "ai_solution": (
                    "Use ChatGPT or Copilot to extract structured data from pasted "
                    "invoice text. AI identifies key fields and formats them into a "
                    "table ready to paste into the tracking spreadsheet."
                ),
                "example_prompt": (
                    "Extract the following details from this invoice text and present "
                    "them in a table: Vendor Name, Invoice Number, Invoice Date, Due "
                    "Date, Total Amount, GST Amount, Net Amount.\n\n"
                    "[Paste invoice text here]"
                ),
                "output_example": (
                    "| Vendor Name       | Invoice No. | Invoice Date | Due Date   | "
                    "Total Amount | GST    | Net Amount |\n"
                    "|-------------------|-------------|--------------|------------|"
                    "--------------|--------|------------|\n"
                    "| Shree Exports Ltd | INV-2024-089| 12-Mar-2024  | 12-Apr-2024| "
                    "₹1,18,000    | ₹18,000| ₹1,00,000  |"
                ),
                "time_saved": "30–40 minutes per batch of 10 invoices",
            },
            {
                "use_case": "Expense Categorisation",
                "team": "Accounts",
                "problem": (
                    "At month end, the accounts team has 100–200 expense entries in a "
                    "spreadsheet with no categories. Assigning ledger heads manually "
                    "takes half a day."
                ),
                "ai_solution": (
                    "Paste the expense list into ChatGPT and ask it to assign categories "
                    "(Freight, Office Supplies, Travel, Bank Charges, etc.) based on "
                    "the description. The categorised list can be copied back directly."
                ),
                "example_prompt": (
                    "Here is a list of expense descriptions from our company's accounts. "
                    "Please assign an appropriate ledger category to each one. Categories "
                    "to use: Freight Charges, Bank Charges, Office Supplies, Travel & "
                    "Conveyance, Utilities, Professional Fees, Miscellaneous.\n\n"
                    "1. Container loading charges - ₹8,500\n"
                    "2. SWIFT transfer fee - ₹750\n"
                    "3. Printer cartridges - ₹1,200\n"
                    "4. Cab fare to port - ₹650\n"
                    "5. Customs agent fee - ₹12,000"
                ),
                "output_example": (
                    "1. Container loading charges - ₹8,500 → Freight Charges\n"
                    "2. SWIFT transfer fee - ₹750 → Bank Charges\n"
                    "3. Printer cartridges - ₹1,200 → Office Supplies\n"
                    "4. Cab fare to port - ₹650 → Travel & Conveyance\n"
                    "5. Customs agent fee - ₹12,000 → Professional Fees"
                ),
                "time_saved": "3–4 hours per month-end close",
            },
            {
                "use_case": "Financial Summary Generation",
                "team": "Accounts",
                "problem": (
                    "Management requires a monthly financial summary in plain English. "
                    "The accounts executive spends 2–3 hours converting raw numbers "
                    "into a readable narrative report."
                ),
                "ai_solution": (
                    "Provide AI with the key financial figures and ask it to generate "
                    "a professional narrative summary suitable for management review."
                ),
                "example_prompt": (
                    "Write a professional monthly financial summary for management based "
                    "on the following figures for March 2024:\n"
                    "- Total Export Revenue: ₹42,50,000\n"
                    "- Total Expenses: ₹8,30,000\n"
                    "- Net Profit: ₹34,20,000\n"
                    "- Outstanding Receivables: ₹12,00,000\n"
                    "- Top 3 buyers: ABC Imports (₹18L), Global Trade Co (₹12L), "
                    "Eastern Markets (₹8L)\n"
                    "Keep it formal, under 200 words, suitable for a board summary."
                ),
                "output_example": (
                    "March 2024 Financial Summary\n\n"
                    "For the month of March 2024, the company recorded total export "
                    "revenue of ₹42,50,000 against total operational expenses of "
                    "₹8,30,000, resulting in a net profit of ₹34,20,000. The three "
                    "leading buyers for the month were ABC Imports (₹18 Lakhs), "
                    "Global Trade Co (₹12 Lakhs), and Eastern Markets (₹8 Lakhs). "
                    "Outstanding receivables stand at ₹12,00,000 and are being "
                    "actively followed up. Overall, the month reflects strong export "
                    "performance and healthy margins."
                ),
                "time_saved": "2 hours per month-end report",
            },
            {
                "use_case": "Excel Formula Generation",
                "team": "Accounts",
                "problem": (
                    "Accounts staff need complex Excel formulas (SUMIF, VLOOKUP, "
                    "nested IF) but lack the knowledge to write them. Simple tasks "
                    "take hours because formulas are incorrect or break."
                ),
                "ai_solution": (
                    "Describe the required calculation in plain English to ChatGPT "
                    "or Copilot, which generates the exact formula ready to paste "
                    "into Excel."
                ),
                "example_prompt": (
                    "I have an Excel sheet with:\n"
                    "- Column A: Expense Category (e.g., Freight, Bank Charges, Office)\n"
                    "- Column B: Month (e.g., Jan, Feb, Mar)\n"
                    "- Column C: Amount\n\n"
                    "Write a formula to sum all amounts in column C where column A is "
                    "'Freight' AND column B is 'March'."
                ),
                "output_example": (
                    "=SUMIFS(C:C, A:A, \"Freight\", B:B, \"March\")\n\n"
                    "Explanation: This formula adds all values in column C where the "
                    "corresponding row in column A contains 'Freight' AND column B "
                    "contains 'March'."
                ),
                "time_saved": "15–30 minutes per formula request",
            },
        ]

    def _operations_use_cases(self) -> list:
        return [
            {
                "use_case": "Export Documentation Drafting",
                "team": "Operations / Documentation",
                "problem": (
                    "For each shipment, the operations team manually re-types order "
                    "details from buyer emails into commercial invoices and packing "
                    "lists. This takes 45–60 minutes per shipment and is prone to "
                    "data-entry errors."
                ),
                "ai_solution": (
                    "Copy the buyer's purchase order email into ChatGPT and ask it "
                    "to extract and format the data into a structured commercial "
                    "invoice and packing list template."
                ),
                "example_prompt": (
                    "Based on the following buyer purchase order email, create a "
                    "structured Commercial Invoice with these fields: Exporter Name, "
                    "Buyer Name, Invoice Number, Date, Product Description, Quantity, "
                    "Unit Price (USD), Total Value, Payment Terms, Country of Origin.\n\n"
                    "[Paste buyer PO email here]"
                ),
                "output_example": (
                    "COMMERCIAL INVOICE\n\n"
                    "Exporter: XYZ Exports Pvt Ltd, Mumbai, India\n"
                    "Buyer: Global Retail GmbH, Hamburg, Germany\n"
                    "Invoice No.: INV-2024-112\n"
                    "Date: 15-Mar-2024\n"
                    "Product: Men's Cotton T-Shirts (HS Code: 6109.10)\n"
                    "Quantity: 2,000 pcs\n"
                    "Unit Price: USD 4.50\n"
                    "Total Value: USD 9,000.00\n"
                    "Payment Terms: 30 days from BL date\n"
                    "Country of Origin: India"
                ),
                "time_saved": "30–40 minutes per shipment",
            },
            {
                "use_case": "Shipment Summary Generation",
                "team": "Operations",
                "problem": (
                    "At the end of each week, the operations manager manually compiles "
                    "shipment updates from various sources and writes a status email "
                    "to management. This takes 1–1.5 hours each Friday."
                ),
                "ai_solution": (
                    "Provide a list of shipment data points and ask AI to generate a "
                    "formatted weekly shipment status report."
                ),
                "example_prompt": (
                    "Write a professional weekly shipment status report for management "
                    "based on the following data:\n"
                    "- Shipment 1: ABC Buyer, 500 cartons, sailed 12-Mar, ETA 28-Mar, Status: On Track\n"
                    "- Shipment 2: XYZ Buyer, 200 cartons, sailing delayed to 18-Mar due to port congestion\n"
                    "- Shipment 3: DEF Buyer, 350 cartons, delivered 10-Mar, POD received\n\n"
                    "Keep the tone professional. Flag any delays clearly."
                ),
                "output_example": (
                    "Weekly Shipment Status Report — Week Ending 15 March 2024\n\n"
                    "1. ABC Buyer | 500 Cartons | Status: ON TRACK\n"
                    "   Sailed: 12-Mar-2024 | ETA: 28-Mar-2024 — No issues reported.\n\n"
                    "2. XYZ Buyer | 200 Cartons | ⚠ DELAY FLAGGED\n"
                    "   Original sailing: 15-Mar | Revised sailing: 18-Mar due to "
                    "port congestion at JNPT. Buyer notified.\n\n"
                    "3. DEF Buyer | 350 Cartons | ✓ DELIVERED\n"
                    "   Delivered: 10-Mar-2024 | Proof of Delivery received."
                ),
                "time_saved": "45–60 minutes per week",
            },
            {
                "use_case": "Vendor Communication Email Drafting",
                "team": "Operations",
                "problem": (
                    "Operations staff write the same types of vendor emails repeatedly: "
                    "price enquiries, delivery follow-ups, quality complaints, and "
                    "purchase order confirmations. Each email takes 20–30 minutes to "
                    "write formally."
                ),
                "ai_solution": (
                    "Use AI to generate professional vendor emails from bullet-point "
                    "instructions in under 2 minutes."
                ),
                "example_prompt": (
                    "Act as a professional export operations manager. Write a polite "
                    "but firm email to our fabric supplier following up on a purchase "
                    "order that is 10 days overdue. The PO number is PO-2024-045 for "
                    "2,000 metres of cotton fabric. We need the material by 25-March "
                    "to meet our export deadline. Request an immediate status update "
                    "and revised delivery date."
                ),
                "output_example": (
                    "Subject: Urgent Follow-Up — PO-2024-045 | Delivery Status Required\n\n"
                    "Dear [Supplier Name],\n\n"
                    "I am writing to follow up on Purchase Order No. PO-2024-045 for "
                    "2,000 metres of cotton fabric, which was due for delivery on "
                    "[original date] and is currently 10 days overdue.\n\n"
                    "As this material is critical to meeting our upcoming export "
                    "commitment with a deadline of 25th March 2024, we request your "
                    "immediate attention and an updated delivery schedule at the earliest.\n\n"
                    "Please confirm the revised delivery date by return email today.\n\n"
                    "Regards,\n[Your Name]"
                ),
                "time_saved": "15–20 minutes per vendor email",
            },
        ]

    def _administration_use_cases(self) -> list:
        return [
            {
                "use_case": "Meeting Notes Summarisation",
                "team": "Administration",
                "problem": (
                    "After internal and client meetings, an admin staff member types "
                    "up meeting minutes from rough handwritten notes. This takes "
                    "45–60 minutes and key action items are sometimes missed."
                ),
                "ai_solution": (
                    "Paste rough meeting notes (or a voice-note transcript) into AI "
                    "and ask it to produce structured minutes with action items and owners."
                ),
                "example_prompt": (
                    "Convert the following rough meeting notes into structured minutes "
                    "of meeting. Format as: Date, Attendees, Key Discussion Points, "
                    "Decisions Made, Action Items (with name and deadline), and Next "
                    "Meeting Date.\n\n"
                    "Raw notes: [Paste rough notes here]"
                ),
                "output_example": (
                    "MINUTES OF MEETING\n"
                    "Date: 14 March 2024\n"
                    "Attendees: Ravi (MD), Priya (Accounts), Suresh (Operations), "
                    "Meena (Documentation)\n\n"
                    "KEY DISCUSSION POINTS:\n"
                    "1. March shipment delays discussed — 2 containers behind schedule\n"
                    "2. New buyer from UAE — documentation checklist to be prepared\n"
                    "3. Month-end accounts closure — target 20th March\n\n"
                    "ACTION ITEMS:\n"
                    "- Suresh: Notify ABC Buyer of revised sailing date by 15-Mar\n"
                    "- Meena: Prepare UAE documentation checklist by 18-Mar\n"
                    "- Priya: Complete March accounts by 20-Mar\n\n"
                    "Next Meeting: 21 March 2024, 10:00 AM"
                ),
                "time_saved": "30–45 minutes per meeting",
            },
            {
                "use_case": "Report Writing for Management",
                "team": "Administration",
                "problem": (
                    "Writing formal reports for management (monthly performance reviews, "
                    "annual summaries, departmental updates) takes 3–5 hours per report "
                    "because staff are unsure how to structure professional documents."
                ),
                "ai_solution": (
                    "Provide AI with the data and key points; it generates a structured, "
                    "professionally written report in minutes."
                ),
                "example_prompt": (
                    "Write a professional monthly operations report for March 2024 "
                    "based on these points:\n"
                    "- Total shipments dispatched: 18\n"
                    "- Total export value: USD 2,45,000\n"
                    "- 2 shipments delayed due to port congestion\n"
                    "- New buyers added: 3 (UAE, Germany, Japan)\n"
                    "- Documentation errors this month: 0\n"
                    "- Team training completed: AI Tools Workshop on 10-Mar\n\n"
                    "Format as an executive report with an introduction, highlights, "
                    "challenges, and outlook."
                ),
                "output_example": (
                    "MONTHLY OPERATIONS REPORT — MARCH 2024\n\n"
                    "EXECUTIVE SUMMARY\n"
                    "March 2024 was a productive month for the operations division. "
                    "A total of 18 shipments were dispatched with a combined export "
                    "value of USD 2,45,000, reflecting a strong performance against "
                    "targets.\n\n"
                    "KEY HIGHLIGHTS\n"
                    "• 18 shipments dispatched successfully\n"
                    "• USD 2,45,000 total export value achieved\n"
                    "• Zero documentation errors recorded this month\n"
                    "• Three new international buyers onboarded from UAE, Germany, "
                    "and Japan\n\n"
                    "CHALLENGES\n"
                    "Two shipments experienced delays due to port congestion at JNPT. "
                    "Affected buyers were notified in advance.\n\n"
                    "OUTLOOK\n"
                    "With three new buyers onboarded, April 2024 shipment volumes are "
                    "expected to increase by 15–20%."
                ),
                "time_saved": "2–3 hours per report",
            },
            {
                "use_case": "File Organisation Using AI",
                "team": "Administration",
                "problem": (
                    "The shared drive has thousands of files with inconsistent names "
                    "like 'doc1.pdf', 'final_final_v2.xlsx', 'scan002.pdf'. Finding "
                    "documents takes 10–15 minutes each time."
                ),
                "ai_solution": (
                    "Use AI to design a file naming convention and folder structure, "
                    "then use AI-assisted tools or Zapier to rename files automatically."
                ),
                "example_prompt": (
                    "Design a standard file naming convention and folder structure for "
                    "an export company. We handle: invoices, packing lists, shipping "
                    "bills, LC documents, buyer correspondence, supplier correspondence, "
                    "accounts files, and HR documents. Files must be easy to find and "
                    "sort by date and buyer name."
                ),
                "output_example": (
                    "RECOMMENDED FOLDER STRUCTURE:\n\n"
                    "📁 01_Export_Documents/\n"
                    "   📁 BUYER_NAME/YEAR/SHIPMENT_ID/\n"
                    "   Example: ABC_Buyer/2024/SHP-2024-018/\n\n"
                    "📁 02_Accounts/\n"
                    "   📁 Invoices_Issued/ | Invoices_Received/ | Bank_Statements/\n\n"
                    "FILE NAMING CONVENTION:\n"
                    "[DocumentType]_[BuyerName]_[Date]_[Version]\n"
                    "Example: CommercialInvoice_ABCBuyer_2024-03-15_v1.pdf\n\n"
                    "RULE: Always use YYYY-MM-DD format for dates so files sort correctly."
                ),
                "time_saved": "10–15 minutes per file search; hours saved during audits",
            },
        ]
