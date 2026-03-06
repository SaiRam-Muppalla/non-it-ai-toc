"""
Document Generator

Converts the assembled curriculum dictionary into a formatted Markdown document.
"""


class DocumentGenerator:
    """Renders the curriculum dict as a polished Markdown document."""

    def __init__(self, curriculum: dict):
        self._c = curriculum

    # ------------------------------------------------------------------
    # Public interface
    # ------------------------------------------------------------------

    def render_markdown(self) -> str:
        """Return the full curriculum as a Markdown string."""
        sections = [
            self._section_header(),
            self._section_executive_summary(),
            self._section_client_context(),
            self._section_training_objectives(),
            self._section_industry_analysis(),
            self._section_full_toc(),
            self._section_module_breakdown(),
            self._section_tools(),
            self._section_use_cases(),
            self._section_exercises(),
            self._section_delivery_plan(),
            self._section_trainer_guidelines(),
            self._section_ai_safety(),
            self._section_post_training_adoption(),
            self._section_audit_report(),
        ]
        return "\n\n---\n\n".join(sections)

    def save_markdown(self, path: str) -> None:
        """Write the Markdown document to *path*."""
        with open(path, "w", encoding="utf-8") as f:
            f.write(self.render_markdown())

    # ------------------------------------------------------------------
    # Section renderers
    # ------------------------------------------------------------------

    def _section_header(self) -> str:
        title = self._c.get("program_title", "AI Training Programme")
        return (
            f"# {title}\n\n"
            "**Corporate AI Productivity Training for Non-IT Export Industry Staff**\n\n"
            "*Developed using a Multi-Agent L&D Curriculum Design System*\n\n"
            "---\n\n"
            "## Table of Contents\n\n"
            "1. [Executive Summary](#1-executive-summary)\n"
            "2. [Client Context](#2-client-context)\n"
            "3. [Training Objectives](#3-training-objectives)\n"
            "4. [Industry Analysis](#4-industry-analysis)\n"
            "5. [Full Curriculum Table of Contents](#5-full-curriculum-table-of-contents)\n"
            "6. [Detailed Module Breakdown](#6-detailed-module-breakdown)\n"
            "7. [Tools and Platforms](#7-tools-and-platforms)\n"
            "8. [Business Use Cases](#8-business-use-cases)\n"
            "9. [Hands-on Exercises](#9-hands-on-exercises)\n"
            "10. [Training Delivery Plan](#10-training-delivery-plan)\n"
            "11. [Trainer Guidelines](#11-trainer-guidelines)\n"
            "12. [AI Safety and Compliance](#12-ai-safety-and-compliance)\n"
            "13. [Post-Training Adoption Plan](#13-post-training-adoption-plan)\n"
            "14. [Internal Audit Review](#14-internal-audit-review)\n"
        )

    def _section_executive_summary(self) -> str:
        title = self._c.get("program_title", "")
        audience = self._c.get("target_audience", {})
        toc = self._c.get("table_of_contents", [])
        tools = self._c.get("tools", [])
        exercises = self._c.get("exercises", [])

        primary_audience = ", ".join(audience.get("primary", []))
        total_duration = (
            self._c.get("delivery_plan", {})
            .get("program_overview", {})
            .get("total_duration", "2 days")
        )

        return (
            "## 1. Executive Summary\n\n"
            f"**{title}** is a comprehensive, corporate-grade AI productivity training programme "
            "designed specifically for non-technical employees in the export industry. "
            "The programme addresses the real productivity challenges faced by accounts, "
            "operations, documentation, and administrative teams who work daily with "
            "MS Office, email, spreadsheets, and export documentation.\n\n"
            "The training programme was designed using a multi-agent AI system with "
            "8 specialist agents covering industry analysis, curriculum design, tool discovery, "
            "use case development, exercise creation, delivery planning, security compliance, "
            "and quality auditing.\n\n"
            "### Programme Snapshot\n\n"
            f"| Parameter | Detail |\n"
            f"|-----------|--------|\n"
            f"| **Target Audience** | {primary_audience} |\n"
            f"| **Organisation Type** | {audience.get('org_type', 'Export Company')} |\n"
            f"| **Total Duration** | {total_duration} |\n"
            f"| **Number of Modules** | {len(toc)} |\n"
            f"| **AI Tools Covered** | {len(tools)} |\n"
            f"| **Hands-on Exercises** | {len(exercises)} |\n"
            f"| **Delivery Format** | 2-Day In-Person Workshop |\n"
            f"| **Technical Complexity** | Zero — No coding or programming |\n\n"
            "### Expected Impact\n\n"
            "- **1–2 hours** of time saved per employee per day within 60 days\n"
            "- **70% reduction** in time spent on repetitive document preparation\n"
            "- **Professional email quality** improved across all teams\n"
            "- **Zero Excel formula errors** caused by manual formula writing\n"
            "- **Immediate AI adoption** within 1 week of training completion\n"
        )

    def _section_client_context(self) -> str:
        audience = self._c.get("target_audience", {})
        primary = audience.get("primary", [])
        profile = audience.get("profile", "")

        return (
            "## 2. Client Context\n\n"
            "### Organisation Profile\n\n"
            "The client is an **Export / Trading Company** whose teams handle the full "
            "spectrum of international trade operations — from receiving buyer purchase orders "
            "to final shipment delivery and payment collection.\n\n"
            "### Primary Participants\n\n"
            + "\n".join(f"- {p}" for p in primary)
            + "\n\n"
            "### Employee Profile\n\n"
            f"{profile}\n\n"
            "### Daily Tools Used\n\n"
            "| Tool | Primary Use |\n"
            "|------|-------------|\n"
            "| Microsoft Excel | Shipment tracking, accounts, expense sheets |\n"
            "| Microsoft Word | Document drafting, reports, letters |\n"
            "| Microsoft Outlook / Yahoo Mail | Buyer/vendor/bank communication |\n"
            "| Microsoft PowerPoint | Management presentations |\n"
            "| Shared Drives / OneDrive | File storage and document sharing |\n"
            "| WhatsApp | Internal team coordination |\n\n"
            "### Key Challenges Before Training\n\n"
            "- 2–3 hours daily spent writing repetitive emails\n"
            "- Export documents re-typed manually for every shipment\n"
            "- Excel formulas written incorrectly or not used at all\n"
            "- Month-end reports take 2–3 days to prepare manually\n"
            "- Files poorly organised — 10–15 minutes to find a document\n"
            "- Meeting action items frequently missed or forgotten\n"
        )

    def _section_training_objectives(self) -> str:
        objectives = self._c.get("training_objectives", [])
        outcomes = self._c.get("expected_outcomes", [])

        obj_lines = "\n".join(f"{i+1}. {o}" for i, o in enumerate(objectives))
        out_lines = "\n".join(f"- {o}" for o in outcomes)

        return (
            "## 3. Training Objectives\n\n"
            "### Learning Objectives\n\n"
            f"{obj_lines}\n\n"
            "### Expected Outcomes\n\n"
            f"{out_lines}\n"
        )

    def _section_industry_analysis(self) -> str:
        analysis = self._c.get("industry_analysis", {})

        # Workflow overview
        workflow = analysis.get("workflow_overview", "")

        # Common manual tasks
        manual_tasks = analysis.get("common_manual_tasks", [])
        tasks_md = ""
        for dept in manual_tasks:
            tasks_md += f"\n**{dept['team']} Team**\n\n"
            tasks_md += "\n".join(f"- {t}" for t in dept["tasks"]) + "\n"

        # AI opportunities
        opportunities = analysis.get("ai_opportunities", [])
        opp_rows = "\n".join(
            f"| {o['area']} | {o['opportunity']} | {o['impact']} |"
            for o in opportunities
        )

        # Pain points
        pain_points = analysis.get("pain_points", [])
        pp_lines = "\n".join(f"- {p}" for p in pain_points)

        return (
            "## 4. Industry Analysis\n\n"
            "*Output from Agent 1 — Industry Analysis Agent*\n\n"
            "### Export Industry Workflow Overview\n\n"
            f"```\n{workflow}\n```\n\n"
            "### Common Manual Tasks by Department\n"
            f"{tasks_md}\n"
            "### AI Automation Opportunities\n\n"
            "| Area | Opportunity | Impact |\n"
            "|------|-------------|--------|\n"
            f"{opp_rows}\n\n"
            "### Daily Pain Points\n\n"
            f"{pp_lines}\n"
        )

    def _section_full_toc(self) -> str:
        toc = self._c.get("table_of_contents", [])

        rows = "\n".join(
            f"| {m['module_number']} | {m['title']} | {m['duration']} |"
            for m in toc
        )

        return (
            "## 5. Full Curriculum Table of Contents\n\n"
            "*Output from Agent 2 — Corporate L&D Architect Agent*\n\n"
            "| Module | Title | Duration |\n"
            "|--------|-------|----------|\n"
            f"{rows}\n\n"
            "**Total Programme Duration:** 2 Days (approx. 16 contact hours)\n"
        )

    def _section_module_breakdown(self) -> str:
        toc = self._c.get("table_of_contents", [])
        sections = ["## 6. Detailed Module Breakdown\n\n*Output from Agent 2 — Corporate L&D Architect Agent*"]

        for m in toc:
            objectives = "\n".join(f"- {o}" for o in m.get("learning_objectives", []))
            topics = "\n".join(f"- {t}" for t in m.get("key_topics", []))
            use_cases = "\n".join(f"- {u}" for u in m.get("business_use_cases", []))
            exercises = "\n".join(f"- {e}" for e in m.get("hands_on_exercises", []))
            examples = "\n".join(f"- {e}" for e in m.get("real_life_examples", []))

            sections.append(
                f"### Module {m['module_number']}: {m['title']}\n\n"
                f"**Duration:** {m['duration']}\n\n"
                f"#### Learning Objectives\n\n{objectives}\n\n"
                f"#### Key Topics\n\n{topics}\n\n"
                f"#### Business Use Cases\n\n{use_cases}\n\n"
                f"#### Hands-on Exercises\n\n{exercises}\n\n"
                f"#### Real-Life Examples\n\n{examples}\n"
            )

        return "\n\n".join(sections)

    def _section_tools(self) -> str:
        tools = self._c.get("tools", [])
        sections = ["## 7. Tools and Platforms\n\n*Output from Agent 3 — Tool Discovery Agent*\n\nAll tools are recommended for non-technical employees. No coding or installation expertise required.\n"]

        for i, tool in enumerate(tools, 1):
            helps = "\n".join(f"  - {h}" for h in tool.get("how_it_helps_employees", []))
            sections.append(
                f"### {i}. {tool['tool']}\n\n"
                f"**Website:** {tool.get('website', 'N/A')}  \n"
                f"**Cost:** {tool.get('cost', 'N/A')}\n\n"
                f"**What it does:** {tool.get('what_it_does', '')}\n\n"
                f"**How it helps employees:**\n{helps}\n\n"
                f"**Example workflow:**\n\n> {tool.get('example_workflow', '')}\n\n"
                f"**Example prompt:**\n\n```\n{tool.get('example_prompt', '')}\n```\n"
            )

        return "\n\n".join(sections)

    def _section_use_cases(self) -> str:
        use_cases = self._c.get("use_cases", {})
        sections = ["## 8. Business Use Cases\n\n*Output from Agent 4 — Corporate Use Case Design Agent*\n"]

        dept_labels = {
            "accounts_team": "Accounts Team",
            "operations_team": "Operations Team",
            "administration": "Administration",
        }

        for key, label in dept_labels.items():
            dept_cases = use_cases.get(key, [])
            if not dept_cases:
                continue

            dept_sections = [f"### {label}\n"]
            for uc in dept_cases:
                dept_sections.append(
                    f"#### {uc['use_case']}\n\n"
                    f"**Problem:**\n\n{uc.get('problem', '')}\n\n"
                    f"**AI Solution:**\n\n{uc.get('ai_solution', '')}\n\n"
                    f"**Example Prompt:**\n\n```\n{uc.get('example_prompt', '')}\n```\n\n"
                    f"**Output Example:**\n\n```\n{uc.get('output_example', '')}\n```\n\n"
                    f"**Time Saved:** {uc.get('time_saved', 'N/A')}\n"
                )
            sections.append("\n\n".join(dept_sections))

        return "\n\n".join(sections)

    def _section_exercises(self) -> str:
        exercises = self._c.get("exercises", [])
        sections = ["## 9. Hands-on Exercises\n\n*Output from Agent 5 — Hands-on Exercise Design Agent*\n"]

        for ex in exercises:
            sections.append(
                f"### Exercise {ex['exercise_number']}: {ex['title']}\n\n"
                f"**Module:** {ex.get('module', 'N/A')}  \n"
                f"**Duration:** {ex.get('duration', 'N/A')}  \n"
                f"**Skill Level:** {ex.get('skill_level', 'N/A')}\n\n"
                f"#### Scenario\n\n{ex.get('scenario', '')}\n\n"
                f"#### Input Data\n\n{ex.get('input_data', '')}\n\n"
                f"#### AI Prompt\n\n```\n{ex.get('ai_prompt', '')}\n```\n\n"
                f"#### Expected Output\n\n{ex.get('expected_output', '')}\n\n"
                f"**Learning Outcome:** {ex.get('learning_outcome', '')}\n"
            )

        return "\n\n".join(sections)

    def _section_delivery_plan(self) -> str:
        delivery = self._c.get("delivery_plan", {})
        overview = delivery.get("program_overview", {})
        fmt = delivery.get("recommended_format", {})
        schedule = delivery.get("day_wise_schedule", [])
        slide_outline = delivery.get("slide_outline", [])

        # Equipment
        equipment = "\n".join(f"- {e}" for e in overview.get("equipment_needed", []))

        # Format rationale
        alt_formats = fmt.get("alternative_formats", [])
        alt_md = "\n".join(f"- **{a['format']}:** {a['when_to_use']}" for a in alt_formats)

        # Schedule
        schedule_md = ""
        for day in schedule:
            schedule_md += f"\n#### {day['day']}\n\n"
            schedule_md += "| Time | Activity | Type | Notes |\n"
            schedule_md += "|------|----------|------|-------|\n"
            for slot in day["schedule"]:
                schedule_md += (
                    f"| {slot['time']} | {slot['activity']} | "
                    f"{slot['type']} | {slot['notes']} |\n"
                )

        # Slide outline
        slides_md = ""
        for section in slide_outline:
            slides_md += f"\n**{section['section']}**\n"
            slides_md += "\n".join(f"- {s}" for s in section["slides"]) + "\n"

        return (
            "## 10. Training Delivery Plan\n\n"
            "*Output from Agent 6 — Training Delivery Design Agent*\n\n"
            "### Programme Overview\n\n"
            f"| Parameter | Detail |\n"
            f"|-----------|--------|\n"
            f"| **Total Duration** | {overview.get('total_duration', '')} |\n"
            f"| **Class Size** | {overview.get('class_size', '')} |\n"
            f"| **Delivery Mode** | {overview.get('delivery_mode', '')} |\n"
            f"| **Prerequisite** | {overview.get('prerequisite', '')} |\n\n"
            f"**Equipment Required:**\n\n{equipment}\n\n"
            "### Recommended Format\n\n"
            f"**{fmt.get('format', '')}**\n\n"
            f"{fmt.get('rationale', '')}\n\n"
            "**Alternative Formats:**\n\n"
            f"{alt_md}\n\n"
            "### Day-wise Schedule\n"
            f"{schedule_md}\n"
            "### Slide Outline\n"
            f"{slides_md}\n"
        )

    def _section_trainer_guidelines(self) -> str:
        delivery = self._c.get("delivery_plan", {})
        guidelines = delivery.get("trainer_guidelines", [])
        activities = delivery.get("interactive_activities", [])

        guide_lines = "\n".join(f"{i+1}. {g}" for i, g in enumerate(guidelines))

        act_md = ""
        for act in activities:
            act_md += (
                f"\n#### {act['activity']}\n\n"
                f"**When:** {act.get('when', '')}  \n"
                f"**Duration:** {act.get('duration', '')}  \n\n"
                f"{act.get('description', '')}\n"
            )

        return (
            "## 11. Trainer Guidelines\n\n"
            "*Output from Agent 6 — Training Delivery Design Agent*\n\n"
            "### Core Trainer Principles\n\n"
            f"{guide_lines}\n\n"
            "### Interactive Activities\n"
            f"{act_md}\n"
        )

    def _section_ai_safety(self) -> str:
        sc = self._c.get("security_compliance", {})
        overview = sc.get("overview", "")
        privacy = sc.get("data_privacy_guidelines", {})
        risks = sc.get("confidential_data_risks", [])
        rules = sc.get("safe_usage_rules", [])
        policy = sc.get("responsible_ai_policy", {})

        # Privacy — safe vs unsafe
        safe_items = "\n".join(f"- ✅ {s}" for s in privacy.get("safe_to_use_with_ai", []))
        unsafe_items = "\n".join(f"- ❌ {s}" for s in privacy.get("never_use_with_ai", []))

        # Approved tools
        approved = "\n".join(f"- {t}" for t in privacy.get("approved_ai_tools", []))
        unapproved = "\n".join(f"- {t}" for t in privacy.get("unapproved_tools", []))

        # Risks
        risks_md = ""
        for risk in risks:
            risks_md += (
                f"\n#### {risk['risk']}\n\n"
                f"{risk['description']}\n\n"
                f"**Mitigation:** {risk['mitigation']}\n"
            )

        # Rules
        rules_md = "\n".join(f"- {r}" for r in rules)

        # Policy points
        policy_md = ""
        for pp in policy.get("policy_points", []):
            policy_md += f"\n**{pp['point']}:** {pp['detail']}\n"

        return (
            "## 12. AI Safety and Compliance\n\n"
            "*Output from Agent 7 — Security & Compliance Agent*\n\n"
            f"{overview}\n\n"
            "### Data Privacy Guidelines\n\n"
            f"**Golden Rule:** {privacy.get('principle', '')}\n\n"
            "**Safe to use with AI:**\n\n"
            f"{safe_items}\n\n"
            "**Never use with AI:**\n\n"
            f"{unsafe_items}\n\n"
            "**Company-Approved AI Tools:**\n\n"
            f"{approved}\n\n"
            "**Unapproved / Avoid:**\n\n"
            f"{unapproved}\n\n"
            "### Confidential Data Risks\n"
            f"{risks_md}\n"
            "### Safe Usage Rules (All Employees)\n\n"
            f"{rules_md}\n\n"
            "### Responsible AI Usage Policy — Summary\n\n"
            f"**Policy Name:** {policy.get('policy_name', '')}\n"
            f"{policy_md}\n"
        )

    def _section_post_training_adoption(self) -> str:
        sc = self._c.get("security_compliance", {})
        plan = sc.get("post_training_adoption_plan", {})

        w1 = "\n".join(f"- {i}" for i in plan.get("week_1", []))
        w24 = "\n".join(f"- {i}" for i in plan.get("week_2_4", []))
        m23 = "\n".join(f"- {i}" for i in plan.get("month_2_3", []))
        metrics = "\n".join(f"- {m}" for m in plan.get("success_metrics", []))

        return (
            "## 13. Post-Training Adoption Plan\n\n"
            "*Output from Agent 7 — Security & Compliance Agent*\n\n"
            "### Week 1 — Immediate Actions\n\n"
            f"{w1}\n\n"
            "### Weeks 2–4 — Building the Habit\n\n"
            f"{w24}\n\n"
            "### Months 2–3 — Consolidation\n\n"
            f"{m23}\n\n"
            "### Success Metrics\n\n"
            f"{metrics}\n"
        )

    def _section_audit_report(self) -> str:
        audit = self._c.get("audit_report", {})
        findings = audit.get("findings", [])
        summary = audit.get("audit_summary", "")

        verdict_icon = "✅" if audit.get("overall_verdict") == "PASS" else "❌"

        findings_md = ""
        for f in findings:
            icon = {"PASS": "✅", "WARNING": "⚠️", "FAIL": "❌"}.get(f["severity"], "")
            findings_md += (
                f"| {icon} {f['severity']} | {f['criterion']} | {f['finding']} |\n"
            )

        return (
            "## 14. Internal Audit Review\n\n"
            "*Output from Agent 8 — L&D Quality Audit Agent*\n\n"
            f"### Audit Verdict: {verdict_icon} {audit.get('overall_verdict', 'N/A')}\n\n"
            f"| Result | Criteria Passed | Warnings | Failures |\n"
            f"|--------|-----------------|----------|----------|\n"
            f"| {audit.get('overall_verdict', '')} | "
            f"{audit.get('pass_count', 0)} | "
            f"{audit.get('warning_count', 0)} | "
            f"{audit.get('fail_count', 0)} |\n\n"
            "### Detailed Findings\n\n"
            "| Status | Criterion | Finding |\n"
            "|--------|-----------|----------|\n"
            f"{findings_md}\n"
            "### Audit Summary\n\n"
            f"```\n{summary}\n```\n"
        )
