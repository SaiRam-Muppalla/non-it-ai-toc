"""
Agent 5 — Hands-on Exercise Design Agent

Creates practical exercises employees can perform during training.

Each exercise follows the structure:
  Scenario → Input Data → AI Prompt → Expected Output
"""


class ExerciseDesignAgent:
    """Designs practical hands-on exercises for the training programme."""

    name = "Hands-on Exercise Design Agent"

    def run(self) -> list:
        """Return a list of all training exercises."""
        return self._exercises()

    # ------------------------------------------------------------------
    # Private helpers
    # ------------------------------------------------------------------

    def _exercises(self) -> list:
        return [
            {
                "exercise_number": 1,
                "title": "Clean a Messy Spreadsheet Using AI",
                "module": "Module 3 — AI for Excel and Spreadsheets",
                "duration": "30 minutes",
                "skill_level": "Beginner",
                "scenario": (
                    "You are an accounts executive who has just received an Excel "
                    "spreadsheet from a colleague with 50 rows of expense data. "
                    "The data is messy: dates are in different formats, some "
                    "vendor names are duplicated with spelling variations, some "
                    "rows have blank amounts, and currency symbols are inconsistent. "
                    "You need to clean this data so it can be used in the month-end report."
                ),
                "input_data": (
                    "Sample messy data provided in the training Excel file "
                    "'Exercise_1_Messy_Expenses.xlsx'. Key problems:\n"
                    "- Dates: '15/03/24', '15-Mar-2024', '2024.03.15' (all mixed)\n"
                    "- Vendor names: 'Shree Exports', 'Shree export', 'SHREE EXPORTS'\n"
                    "- Amounts: '₹1,000', '1000.00', 'Rs.1000' (mixed formats)\n"
                    "- 8 rows with blank 'Amount' column\n"
                    "- 3 duplicate rows"
                ),
                "ai_prompt": (
                    "I have an Excel spreadsheet with messy expense data. Please give me "
                    "step-by-step instructions to:\n"
                    "1. Standardise all dates to DD-MMM-YYYY format\n"
                    "2. Fix inconsistent vendor name spellings\n"
                    "3. Remove duplicate rows\n"
                    "4. Identify and flag blank amount rows\n"
                    "5. Make all currency values consistent as numbers only (no symbols)\n\n"
                    "I am using Microsoft Excel 2019. Please give me clear, simple steps "
                    "without using any programming or macros."
                ),
                "expected_output": (
                    "Participants should produce a clean spreadsheet where:\n"
                    "- All dates are in uniform DD-MMM-YYYY format\n"
                    "- Vendor names are consistent (one standard spelling)\n"
                    "- Duplicate rows are removed\n"
                    "- Blank rows are highlighted in yellow for review\n"
                    "- All amounts are plain numbers with no currency symbols\n"
                    "Trainer note: Compare cleaned file against the 'Answer Key' file provided."
                ),
                "learning_outcome": (
                    "Employees learn that AI can guide them through complex data cleaning "
                    "tasks step-by-step without needing formula knowledge."
                ),
            },
            {
                "exercise_number": 2,
                "title": "Generate a Professional Vendor Email Using AI",
                "module": "Module 2 — AI for Email and Communication",
                "duration": "20 minutes",
                "skill_level": "Beginner",
                "scenario": (
                    "You are an operations executive. Your fabric supplier has not "
                    "delivered material on time. The original delivery date was 10-March, "
                    "and today is 20-March. You need to send a professional email to "
                    "the supplier demanding an immediate delivery update. The purchase "
                    "order number is PO-2024-033 for 1,500 metres of polyester fabric."
                ),
                "input_data": (
                    "Key details for the prompt:\n"
                    "- Supplier: Sunrise Textiles Pvt Ltd\n"
                    "- PO Number: PO-2024-033\n"
                    "- Material: 1,500 metres of polyester fabric\n"
                    "- Original delivery date: 10-March-2024\n"
                    "- Today's date: 20-March-2024 (10 days overdue)\n"
                    "- Urgency: Export shipment deadline is 28-March"
                ),
                "ai_prompt": (
                    "Act as a professional operations manager at an export company. "
                    "Write a formal and firm (but polite) email to Sunrise Textiles Pvt Ltd "
                    "following up on PO-2024-033 for 1,500 metres of polyester fabric. "
                    "The delivery was due on 10-March-2024 and is now 10 days overdue. "
                    "We have an export deadline of 28-March and cannot afford further delays. "
                    "Request an immediate delivery confirmation and updated timeline. "
                    "The email should be professional, under 150 words, with a clear subject line."
                ),
                "expected_output": (
                    "A professional email with:\n"
                    "- Clear subject line referencing PO number\n"
                    "- Professional salutation\n"
                    "- Clear statement of the delay and urgency\n"
                    "- Request for immediate response with revised date\n"
                    "- Professional sign-off\n"
                    "Trainer note: Participants compare their output and discuss tone "
                    "and effectiveness as a group."
                ),
                "learning_outcome": (
                    "Employees discover that AI can generate professional emails in "
                    "under 2 minutes that would have taken 20–30 minutes to write."
                ),
            },
            {
                "exercise_number": 3,
                "title": "Summarise a Shipment Document Using AI",
                "module": "Module 7 — AI for Export Documentation",
                "duration": "25 minutes",
                "skill_level": "Beginner–Intermediate",
                "scenario": (
                    "You have received a Letter of Credit (LC) from a German buyer. "
                    "The LC is 8 pages long and written in complex banking/legal language. "
                    "Your manager needs a one-page summary of the key obligations and "
                    "deadlines by end of day. You have never been trained to read LCs."
                ),
                "input_data": (
                    "Sample LC document text provided in the training folder "
                    "'Exercise_3_Sample_LC.pdf'. Key sections to extract:\n"
                    "- Applicant and Beneficiary details\n"
                    "- LC Value and currency\n"
                    "- Expiry date and place\n"
                    "- Latest shipment date\n"
                    "- Documents required\n"
                    "- Special conditions\n"
                    "- Presentation period"
                ),
                "ai_prompt": (
                    "I have an LC (Letter of Credit) document and need a clear, plain-language "
                    "summary. Extract and present only the following information:\n"
                    "1. Beneficiary (Exporter) Name\n"
                    "2. Applicant (Buyer) Name\n"
                    "3. LC Value\n"
                    "4. LC Expiry Date\n"
                    "5. Latest Shipment Date\n"
                    "6. Documents Required (list each document)\n"
                    "7. Key Conditions or Special Instructions\n"
                    "8. Presentation Period (days to present documents after shipment)\n\n"
                    "Present the summary in a clean table format. Do not include any "
                    "information not explicitly stated in the document.\n\n"
                    "[Paste LC text here]"
                ),
                "expected_output": (
                    "A structured one-page summary table including:\n"
                    "- All 8 required fields clearly populated\n"
                    "- A 'Key Action Deadlines' section highlighting critical dates\n"
                    "- Written in plain English, not banking jargon\n"
                    "Trainer note: Trainer reviews outputs for accuracy. "
                    "Discuss how AI helps junior staff understand complex documents."
                ),
                "learning_outcome": (
                    "Employees gain confidence that AI can help them understand complex "
                    "documents without needing expert knowledge."
                ),
            },
            {
                "exercise_number": 4,
                "title": "Generate Excel Formulas Using AI",
                "module": "Module 3 — AI for Excel and Spreadsheets",
                "duration": "25 minutes",
                "skill_level": "Beginner",
                "scenario": (
                    "You are an accounts executive working on the monthly accounts "
                    "spreadsheet. Your manager has asked you to calculate several "
                    "figures, but you do not know the Excel formulas needed. "
                    "Use AI to generate the formulas for you."
                ),
                "input_data": (
                    "Sample accounts Excel file 'Exercise_4_Accounts_Sheet.xlsx' with:\n"
                    "- Column A: Invoice Number\n"
                    "- Column B: Buyer Name\n"
                    "- Column C: Invoice Date\n"
                    "- Column D: Due Date\n"
                    "- Column E: Invoice Amount (USD)\n"
                    "- Column F: Payment Received (Yes/No)\n"
                    "- Column G: Payment Date\n\n"
                    "Required calculations:\n"
                    "1. Total outstanding amount (where column F = 'No')\n"
                    "2. Count of overdue invoices (due date passed, payment not received)\n"
                    "3. Total amount received from buyer 'ABC Imports'\n"
                    "4. Highlight overdue invoices in red using conditional formatting"
                ),
                "ai_prompt": (
                    "I have an Excel spreadsheet tracking invoices. Here is the column layout:\n"
                    "- Column A: Invoice Number\n"
                    "- Column B: Buyer Name\n"
                    "- Column C: Invoice Date\n"
                    "- Column D: Due Date\n"
                    "- Column E: Invoice Amount (USD)\n"
                    "- Column F: Payment Received (Yes or No)\n"
                    "- Column G: Payment Date\n"
                    "Data starts from row 2. Please write these Excel formulas for me:\n"
                    "1. Sum all amounts in column E where column F says 'No'\n"
                    "2. Count rows where Due Date (column D) is before today AND "
                    "column F says 'No'\n"
                    "3. Sum all amounts in column E where column B says 'ABC Imports'\n"
                    "4. Explain how to apply conditional formatting to highlight rows "
                    "red where Due Date has passed and payment is not received"
                ),
                "expected_output": (
                    "Formulas generated:\n"
                    "1. =SUMIF(F:F,\"No\",E:E)\n"
                    "2. =COUNTIFS(D:D,\"<\"&TODAY(),F:F,\"No\")\n"
                    "3. =SUMIF(B:B,\"ABC Imports\",E:E)\n"
                    "4. Conditional formatting rule: Use formula =AND(D2<TODAY(),F2=\"No\")\n\n"
                    "Trainer note: Participants type the formulas into the sample sheet "
                    "and verify the results match the answer key."
                ),
                "learning_outcome": (
                    "Employees realise they no longer need to memorise Excel formulas — "
                    "they can describe what they need in plain English and AI writes it."
                ),
            },
            {
                "exercise_number": 5,
                "title": "Draft a Management Report from Raw Data",
                "module": "Module 4 — AI for Documentation and Reports",
                "duration": "30 minutes",
                "skill_level": "Beginner–Intermediate",
                "scenario": (
                    "You are an admin executive. Your manager has sent you the following "
                    "raw data points and asked you to produce a professional monthly "
                    "performance report for a board meeting tomorrow. You have 30 minutes "
                    "to complete this task."
                ),
                "input_data": (
                    "Raw data points provided:\n"
                    "- Month: February 2024\n"
                    "- Shipments dispatched: 14\n"
                    "- Total export value: USD 1,85,000\n"
                    "- New buyers this month: 2 (Japan, Canada)\n"
                    "- Shipment delays: 1 (due to shipping line cancellation)\n"
                    "- Documentation errors found and corrected: 2\n"
                    "- Accounts receivable outstanding: USD 28,000\n"
                    "- New orders received for March: 16 shipments\n"
                    "- Team headcount: 12 employees\n"
                    "- Training completed this month: Data Entry Workshop (8 staff)"
                ),
                "ai_prompt": (
                    "Act as a professional corporate report writer. Using the data below, "
                    "write a formal Monthly Performance Report for February 2024 for "
                    "board-level management review. The report should include:\n"
                    "1. Executive Summary (3–4 sentences)\n"
                    "2. Key Performance Highlights (bullet points)\n"
                    "3. Challenges and Mitigation (what went wrong and how it was addressed)\n"
                    "4. Financial Snapshot (outstanding receivables, export value)\n"
                    "5. Outlook for March (next month projections)\n\n"
                    "Data:\n"
                    "[Paste the raw data points here]\n\n"
                    "Keep the language formal and professional. Total length: 300–400 words."
                ),
                "expected_output": (
                    "A formal, structured report covering all 5 sections:\n"
                    "- Professional executive summary paragraph\n"
                    "- Bullet-point performance highlights\n"
                    "- Honest challenge narrative with resolution\n"
                    "- Financial snapshot in clear format\n"
                    "- Forward-looking outlook paragraph\n"
                    "Trainer note: Participants share reports and vote on the best one. "
                    "Discuss what makes a strong AI prompt for reports."
                ),
                "learning_outcome": (
                    "Employees learn that a professional board-level report can be "
                    "drafted in under 10 minutes using AI."
                ),
            },
            {
                "exercise_number": 6,
                "title": "Build Your Personal Prompt Library",
                "module": "Module 9 — AI Prompting Skills",
                "duration": "35 minutes",
                "skill_level": "All levels",
                "scenario": (
                    "Now that you have used AI for several tasks during this training, "
                    "it's time to build your own personal prompt library — a collection "
                    "of prompts you can reuse every day for your most common work tasks. "
                    "This will save you time every single day."
                ),
                "input_data": (
                    "Participants bring examples of their 3 most repetitive daily tasks. "
                    "Suggested starting templates provided in the training workbook:\n"
                    "- Email prompt template\n"
                    "- Report prompt template\n"
                    "- Excel formula prompt template\n"
                    "- Document summary prompt template"
                ),
                "ai_prompt": (
                    "Help me create a reusable prompt template for [task type]. "
                    "The template should have placeholder fields in [brackets] so I can "
                    "fill in different details each time. The task is: [describe your "
                    "most repetitive work task here]. Make the template work for someone "
                    "with no technical background."
                ),
                "expected_output": (
                    "Each participant produces a personal prompt library with at least "
                    "5 reusable prompt templates:\n"
                    "1. Email template (buyer/vendor/internal)\n"
                    "2. Report generation template\n"
                    "3. Excel formula request template\n"
                    "4. Document summary template\n"
                    "5. One custom prompt for their specific role\n\n"
                    "Trainer note: Teams share their best prompts. Compile the best "
                    "into a company-wide 'Prompt Playbook' handout."
                ),
                "learning_outcome": (
                    "Employees leave the training with a personal, ready-to-use prompt "
                    "library tailored to their role — ensuring immediate post-training adoption."
                ),
            },
            {
                "exercise_number": 7,
                "title": "Data Security Role-Play",
                "module": "Module 10 — AI Safety, Data Security, and Responsible Use",
                "duration": "25 minutes",
                "skill_level": "All levels",
                "scenario": (
                    "In this group exercise, you will be presented with 6 real-world "
                    "scenarios. For each scenario, your group must decide: "
                    "SAFE — OK to use AI for this, or UNSAFE — Do NOT use AI for this. "
                    "Be ready to explain your reasoning."
                ),
                "input_data": (
                    "6 scenarios (group discussion cards):\n"
                    "1. You want to draft a buyer email and include their full postal address\n"
                    "2. You paste the company's bank account details to ask AI to write a "
                    "payment instruction email\n"
                    "3. You paste an anonymised invoice (with buyer name removed) to ask AI "
                    "to calculate the outstanding total\n"
                    "4. You upload a confidential contract to a free AI tool to get a summary\n"
                    "5. You ask AI to help you write an SOP for the export process (no "
                    "confidential data involved)\n"
                    "6. You ask AI to generate a formula for your accounts sheet — you "
                    "describe the columns but do not paste real data"
                ),
                "ai_prompt": (
                    "N/A — This is a group discussion exercise, not an AI prompt exercise.\n"
                    "Trainer facilitates discussion. Groups present their safe/unsafe "
                    "decisions and reasoning."
                ),
                "expected_output": (
                    "Correct answers:\n"
                    "1. CAUTION — Remove full postal address; use generic [Buyer Name]\n"
                    "2. UNSAFE — Never paste bank account details into AI tools\n"
                    "3. SAFE — Anonymised data with no identifying information is acceptable\n"
                    "4. UNSAFE — Never upload confidential contracts to public AI tools\n"
                    "5. SAFE — No confidential data involved\n"
                    "6. SAFE — Describing structure without real data is always safe\n\n"
                    "Key rule to remember: If the data would cause harm if leaked, "
                    "do not put it in AI."
                ),
                "learning_outcome": (
                    "Employees internalise a simple safe/unsafe mental model for "
                    "deciding when AI is appropriate to use."
                ),
            },
        ]
