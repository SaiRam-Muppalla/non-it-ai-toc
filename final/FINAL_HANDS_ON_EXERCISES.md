# Hands-On Exercises

**Practical AI Exercises for Export Industry Professionals**

---

## Overview

| Exercise | Title | Module | Duration | Level |
|----------|-------|--------|----------|-------|
| 1 | Clean a Messy Spreadsheet Using AI | Module 3 — AI for Excel and Spreadsheets | 30 minutes | Beginner |
| 2 | Generate a Professional Vendor Email Using AI | Module 2 — AI for Email and Communication | 20 minutes | Beginner |
| 3 | Summarise a Shipment Document Using AI | Module 7 — AI for Export Documentation | 25 minutes | Beginner–Intermediate |
| 4 | Generate Excel Formulas Using AI | Module 3 — AI for Excel and Spreadsheets | 25 minutes | Beginner |
| 5 | Draft a Management Report from Raw Data | Module 4 — AI for Documentation and Reports | 30 minutes | Beginner–Intermediate |
| 6 | Build Your Personal Prompt Library | Module 9 — AI Prompting Skills | 35 minutes | All levels |
| 7 | Data Security Role-Play | Module 10 — AI Safety, Data Security, and Responsible Use | 25 minutes | All levels |

---

### Exercise 1: Clean a Messy Spreadsheet Using AI

**Module:** Module 3 — AI for Excel and Spreadsheets
**Duration:** 30 minutes
**Skill Level:** Beginner

#### Scenario

You are an accounts executive who has just received an Excel spreadsheet from a colleague with 50 rows of expense data. The data is messy: dates are in different formats, some vendor names are duplicated with spelling variations, some rows have blank amounts, and currency symbols are inconsistent. You need to clean this data so it can be used in the month-end report.

#### Input Data

Sample messy data provided in the training Excel file 'Exercise_1_Messy_Expenses.xlsx'. Key problems:
- Dates: '15/03/24', '15-Mar-2024', '2024.03.15' (all mixed)
- Vendor names: 'Shree Exports', 'Shree export', 'SHREE EXPORTS'
- Amounts: '₹1,000', '1000.00', 'Rs.1000' (mixed formats)
- 8 rows with blank 'Amount' column
- 3 duplicate rows

#### AI Prompt

```
I have an Excel spreadsheet with messy expense data. Please give me step-by-step instructions to:
1. Standardise all dates to DD-MMM-YYYY format
2. Fix inconsistent vendor name spellings
3. Remove duplicate rows
4. Identify and flag blank amount rows
5. Make all currency values consistent as numbers only (no symbols)

I am using Microsoft Excel 2019. Please give me clear, simple steps without using any programming or macros.
```

#### Expected Output

Participants should produce a clean spreadsheet where:
- All dates are in uniform DD-MMM-YYYY format
- Vendor names are consistent (one standard spelling)
- Duplicate rows are removed
- Blank rows are highlighted in yellow for review
- All amounts are plain numbers with no currency symbols
Trainer note: Compare cleaned file against the 'Answer Key' file provided.

**Learning Outcome:** Employees learn that AI can guide them through complex data cleaning tasks step-by-step without needing formula knowledge.


### Exercise 2: Generate a Professional Vendor Email Using AI

**Module:** Module 2 — AI for Email and Communication
**Duration:** 20 minutes
**Skill Level:** Beginner

#### Scenario

You are an operations executive. Your fabric supplier has not delivered material on time. The original delivery date was 10-March, and today is 20-March. You need to send a professional email to the supplier demanding an immediate delivery update. The purchase order number is PO-2024-033 for 1,500 metres of polyester fabric.

#### Input Data

Key details for the prompt:
- Supplier: Sunrise Textiles Pvt Ltd
- PO Number: PO-2024-033
- Material: 1,500 metres of polyester fabric
- Original delivery date: 10-March-2024
- Today's date: 20-March-2024 (10 days overdue)
- Urgency: Export shipment deadline is 28-March

#### AI Prompt

```
Act as a professional operations manager at an export company. Write a formal and firm (but polite) email to Sunrise Textiles Pvt Ltd following up on PO-2024-033 for 1,500 metres of polyester fabric. The delivery was due on 10-March-2024 and is now 10 days overdue. We have an export deadline of 28-March and cannot afford further delays. Request an immediate delivery confirmation and updated timeline. The email should be professional, under 150 words, with a clear subject line.
```

#### Expected Output

A professional email with:
- Clear subject line referencing PO number
- Professional salutation
- Clear statement of the delay and urgency
- Request for immediate response with revised date
- Professional sign-off
Trainer note: Participants compare their output and discuss tone and effectiveness as a group.

**Learning Outcome:** Employees discover that AI can generate professional emails in under 2 minutes that would have taken 20–30 minutes to write.


### Exercise 3: Summarise a Shipment Document Using AI

**Module:** Module 7 — AI for Export Documentation
**Duration:** 25 minutes
**Skill Level:** Beginner–Intermediate

#### Scenario

You have received a Letter of Credit (LC) from a German buyer. The LC is 8 pages long and written in complex banking/legal language. Your manager needs a one-page summary of the key obligations and deadlines by end of day. You have never been trained to read LCs.

#### Input Data

Sample LC document text provided in the training folder 'Exercise_3_Sample_LC.pdf'. Key sections to extract:
- Applicant and Beneficiary details
- LC Value and currency
- Expiry date and place
- Latest shipment date
- Documents required
- Special conditions
- Presentation period

#### AI Prompt

```
I have an LC (Letter of Credit) document and need a clear, plain-language summary. Extract and present only the following information:
1. Beneficiary (Exporter) Name
2. Applicant (Buyer) Name
3. LC Value
4. LC Expiry Date
5. Latest Shipment Date
6. Documents Required (list each document)
7. Key Conditions or Special Instructions
8. Presentation Period (days to present documents after shipment)

Present the summary in a clean table format. Do not include any information not explicitly stated in the document.

[Paste LC text here]
```

#### Expected Output

A structured one-page summary table including:
- All 8 required fields clearly populated
- A 'Key Action Deadlines' section highlighting critical dates
- Written in plain English, not banking jargon
Trainer note: Trainer reviews outputs for accuracy. Discuss how AI helps junior staff understand complex documents.

**Learning Outcome:** Employees gain confidence that AI can help them understand complex documents without needing expert knowledge.


### Exercise 4: Generate Excel Formulas Using AI

**Module:** Module 3 — AI for Excel and Spreadsheets
**Duration:** 25 minutes
**Skill Level:** Beginner

#### Scenario

You are an accounts executive working on the monthly accounts spreadsheet. Your manager has asked you to calculate several figures, but you do not know the Excel formulas needed. Use AI to generate the formulas for you.

#### Input Data

Sample accounts Excel file 'Exercise_4_Accounts_Sheet.xlsx' with:
- Column A: Invoice Number
- Column B: Buyer Name
- Column C: Invoice Date
- Column D: Due Date
- Column E: Invoice Amount (USD)
- Column F: Payment Received (Yes/No)
- Column G: Payment Date

Required calculations:
1. Total outstanding amount (where column F = 'No')
2. Count of overdue invoices (due date passed, payment not received)
3. Total amount received from buyer 'ABC Imports'
4. Highlight overdue invoices in red using conditional formatting

#### AI Prompt

```
I have an Excel spreadsheet tracking invoices. Here is the column layout:
- Column A: Invoice Number
- Column B: Buyer Name
- Column C: Invoice Date
- Column D: Due Date
- Column E: Invoice Amount (USD)
- Column F: Payment Received (Yes or No)
- Column G: Payment Date
Data starts from row 2. Please write these Excel formulas for me:
1. Sum all amounts in column E where column F says 'No'
2. Count rows where Due Date (column D) is before today AND column F says 'No'
3. Sum all amounts in column E where column B says 'ABC Imports'
4. Explain how to apply conditional formatting to highlight rows red where Due Date has passed and payment is not received
```

#### Expected Output

Formulas generated:
1. =SUMIF(F:F,"No",E:E)
2. =COUNTIFS(D:D,"<"&TODAY(),F:F,"No")
3. =SUMIF(B:B,"ABC Imports",E:E)
4. Conditional formatting rule: Use formula =AND(D2<TODAY(),F2="No")

Trainer note: Participants type the formulas into the sample sheet and verify the results match the answer key.

**Learning Outcome:** Employees realise they no longer need to memorise Excel formulas — they can describe what they need in plain English and AI writes it.


### Exercise 5: Draft a Management Report from Raw Data

**Module:** Module 4 — AI for Documentation and Reports
**Duration:** 30 minutes
**Skill Level:** Beginner–Intermediate

#### Scenario

You are an admin executive. Your manager has sent you the following raw data points and asked you to produce a professional monthly performance report for a board meeting tomorrow. You have 30 minutes to complete this task.

#### Input Data

Raw data points provided:
- Month: February 2024
- Shipments dispatched: 14
- Total export value: USD 1,85,000
- New buyers this month: 2 (Japan, Canada)
- Shipment delays: 1 (due to shipping line cancellation)
- Documentation errors found and corrected: 2
- Accounts receivable outstanding: USD 28,000
- New orders received for March: 16 shipments
- Team headcount: 12 employees
- Training completed this month: Data Entry Workshop (8 staff)

#### AI Prompt

```
Act as a professional corporate report writer. Using the data below, write a formal Monthly Performance Report for February 2024 for board-level management review. The report should include:
1. Executive Summary (3–4 sentences)
2. Key Performance Highlights (bullet points)
3. Challenges and Mitigation (what went wrong and how it was addressed)
4. Financial Snapshot (outstanding receivables, export value)
5. Outlook for March (next month projections)

Data:
[Paste the raw data points here]

Keep the language formal and professional. Total length: 300–400 words.
```

#### Expected Output

A formal, structured report covering all 5 sections:
- Professional executive summary paragraph
- Bullet-point performance highlights
- Honest challenge narrative with resolution
- Financial snapshot in clear format
- Forward-looking outlook paragraph
Trainer note: Participants share reports and vote on the best one. Discuss what makes a strong AI prompt for reports.

**Learning Outcome:** Employees learn that a professional board-level report can be drafted in under 10 minutes using AI.


### Exercise 6: Build Your Personal Prompt Library

**Module:** Module 9 — AI Prompting Skills
**Duration:** 35 minutes
**Skill Level:** All levels

#### Scenario

Now that you have used AI for several tasks during this training, it's time to build your own personal prompt library — a collection of prompts you can reuse every day for your most common work tasks. This will save you time every single day.

#### Input Data

Participants bring examples of their 3 most repetitive daily tasks. Suggested starting templates provided in the training workbook:
- Email prompt template
- Report prompt template
- Excel formula prompt template
- Document summary prompt template

#### AI Prompt

```
Help me create a reusable prompt template for [task type]. The template should have placeholder fields in [brackets] so I can fill in different details each time. The task is: [describe your most repetitive work task here]. Make the template work for someone with no technical background.
```

#### Expected Output

Each participant produces a personal prompt library with at least 5 reusable prompt templates:
1. Email template (buyer/vendor/internal)
2. Report generation template
3. Excel formula request template
4. Document summary template
5. One custom prompt for their specific role

Trainer note: Teams share their best prompts. Compile the best into a company-wide 'Prompt Playbook' handout.

**Learning Outcome:** Employees leave the training with a personal, ready-to-use prompt library tailored to their role — ensuring immediate post-training adoption.


### Exercise 7: Data Security Role-Play

**Module:** Module 10 — AI Safety, Data Security, and Responsible Use
**Duration:** 25 minutes
**Skill Level:** All levels

#### Scenario

In this group exercise, you will be presented with 6 real-world scenarios. For each scenario, your group must decide: SAFE — OK to use AI for this, or UNSAFE — Do NOT use AI for this. Be ready to explain your reasoning.

#### Input Data

6 scenarios (group discussion cards):
1. You want to draft a buyer email and include their full postal address
2. You paste the company's bank account details to ask AI to write a payment instruction email
3. You paste an anonymised invoice (with buyer name removed) to ask AI to calculate the outstanding total
4. You upload a confidential contract to a free AI tool to get a summary
5. You ask AI to help you write an SOP for the export process (no confidential data involved)
6. You ask AI to generate a formula for your accounts sheet — you describe the columns but do not paste real data

#### AI Prompt

```
N/A — This is a group discussion exercise, not an AI prompt exercise.
Trainer facilitates discussion. Groups present their safe/unsafe decisions and reasoning.
```

#### Expected Output

Correct answers:
1. CAUTION — Remove full postal address; use generic [Buyer Name]
2. UNSAFE — Never paste bank account details into AI tools
3. SAFE — Anonymised data with no identifying information is acceptable
4. UNSAFE — Never upload confidential contracts to public AI tools
5. SAFE — No confidential data involved
6. SAFE — Describing structure without real data is always safe

Key rule to remember: If the data would cause harm if leaked, do not put it in AI.

**Learning Outcome:** Employees internalise a simple safe/unsafe mental model for deciding when AI is appropriate to use.
