"""
Tests for the multi-agent corporate AI training curriculum system.
"""

import pytest
from agents.industry_analysis_agent import IndustryAnalysisAgent
from agents.ld_architect_agent import LDArchitectAgent
from agents.tool_discovery_agent import ToolDiscoveryAgent
from agents.use_case_design_agent import UseCaseDesignAgent
from agents.exercise_design_agent import ExerciseDesignAgent
from agents.training_delivery_agent import TrainingDeliveryAgent
from agents.security_compliance_agent import SecurityComplianceAgent
from agents.quality_audit_agent import QualityAuditAgent, QualityAuditError
from curriculum_orchestrator import CurriculumOrchestrator


# ---------------------------------------------------------------------------
# Agent 1 — Industry Analysis Agent
# ---------------------------------------------------------------------------

class TestIndustryAnalysisAgent:
    def setup_method(self):
        self.agent = IndustryAnalysisAgent()
        self.result = self.agent.run()

    def test_returns_dict(self):
        assert isinstance(self.result, dict)

    def test_has_required_keys(self):
        required = ["workflow_overview", "common_manual_tasks", "ai_opportunities", "pain_points"]
        for key in required:
            assert key in self.result, f"Missing key: {key}"

    def test_workflow_overview_is_string(self):
        assert isinstance(self.result["workflow_overview"], str)
        assert len(self.result["workflow_overview"]) > 100

    def test_common_manual_tasks_covers_all_teams(self):
        tasks = self.result["common_manual_tasks"]
        assert isinstance(tasks, list)
        assert len(tasks) >= 3
        team_names = {t["team"].lower() for t in tasks}
        assert any("account" in t for t in team_names)
        assert any("operation" in t or "documentation" in t for t in team_names)
        assert any("admin" in t for t in team_names)

    def test_ai_opportunities_have_required_fields(self):
        for opp in self.result["ai_opportunities"]:
            assert "area" in opp
            assert "opportunity" in opp
            assert "impact" in opp

    def test_pain_points_non_empty(self):
        assert len(self.result["pain_points"]) >= 5


# ---------------------------------------------------------------------------
# Agent 2 — L&D Architect Agent
# ---------------------------------------------------------------------------

class TestLDArchitectAgent:
    def setup_method(self):
        self.agent = LDArchitectAgent()
        self.result = self.agent.run()

    def test_returns_dict(self):
        assert isinstance(self.result, dict)

    def test_program_title_is_string(self):
        assert isinstance(self.result["program_title"], str)
        assert len(self.result["program_title"]) > 10

    def test_target_audience_has_primary_list(self):
        audience = self.result["target_audience"]
        assert "primary" in audience
        assert isinstance(audience["primary"], list)
        assert len(audience["primary"]) >= 4

    def test_training_objectives_non_empty(self):
        objectives = self.result["training_objectives"]
        assert isinstance(objectives, list)
        assert len(objectives) >= 5

    def test_expected_outcomes_non_empty(self):
        outcomes = self.result["expected_outcomes"]
        assert isinstance(outcomes, list)
        assert len(outcomes) >= 5

    def test_table_of_contents_has_ten_modules(self):
        toc = self.result["table_of_contents"]
        assert len(toc) >= 10

    def test_each_module_has_required_fields(self):
        required_fields = [
            "module_number", "title", "duration", "learning_objectives",
            "key_topics", "business_use_cases", "hands_on_exercises", "real_life_examples",
        ]
        for module in self.result["table_of_contents"]:
            for field in required_fields:
                assert field in module, f"Module '{module.get('title')}' missing field: {field}"

    def test_each_module_has_exercises(self):
        for module in self.result["table_of_contents"]:
            assert len(module["hands_on_exercises"]) >= 1, (
                f"Module '{module['title']}' has no hands-on exercises"
            )

    def test_no_programming_topics_in_modules(self):
        """Training must not include coding or programming topics."""
        prohibited = ["python", "javascript", "coding", "programming"]
        for module in self.result["table_of_contents"]:
            for topic in module.get("key_topics", []):
                for term in prohibited:
                    assert term not in topic.lower(), (
                        f"Prohibited term '{term}' found in module '{module['title']}': {topic}"
                    )

    def test_modules_cover_email_and_excel(self):
        titles = [m["title"].lower() for m in self.result["table_of_contents"]]
        assert any("email" in t or "communication" in t for t in titles)
        assert any("excel" in t or "spreadsheet" in t for t in titles)

    def test_safety_module_present(self):
        titles = [m["title"].lower() for m in self.result["table_of_contents"]]
        assert any("safety" in t or "security" in t or "compliance" in t for t in titles)


# ---------------------------------------------------------------------------
# Agent 3 — Tool Discovery Agent
# ---------------------------------------------------------------------------

class TestToolDiscoveryAgent:
    def setup_method(self):
        self.agent = ToolDiscoveryAgent()
        self.result = self.agent.run()

    def test_returns_list(self):
        assert isinstance(self.result, list)

    def test_at_least_five_tools(self):
        assert len(self.result) >= 5

    def test_each_tool_has_required_fields(self):
        required_fields = [
            "tool", "what_it_does", "how_it_helps_employees",
            "example_workflow", "example_prompt",
        ]
        for tool in self.result:
            for field in required_fields:
                assert field in tool, f"Tool '{tool.get('tool')}' missing field: {field}"

    def test_chatgpt_is_included(self):
        tool_names = [t["tool"].lower() for t in self.result]
        assert any("chatgpt" in name for name in tool_names)

    def test_microsoft_copilot_is_included(self):
        tool_names = [t["tool"].lower() for t in self.result]
        assert any("copilot" in name for name in tool_names)

    def test_no_coding_required_for_tools(self):
        """All tools must be usable without coding."""
        coding_terms = ["install python", "command line", "script", "npm install"]
        for tool in self.result:
            for term in coding_terms:
                assert term not in tool.get("what_it_does", "").lower(), (
                    f"Tool '{tool['tool']}' appears to require coding: {term}"
                )


# ---------------------------------------------------------------------------
# Agent 4 — Use Case Design Agent
# ---------------------------------------------------------------------------

class TestUseCaseDesignAgent:
    def setup_method(self):
        self.agent = UseCaseDesignAgent()
        self.result = self.agent.run()

    def test_returns_dict_with_three_departments(self):
        assert isinstance(self.result, dict)
        assert "accounts_team" in self.result
        assert "operations_team" in self.result
        assert "administration" in self.result

    def test_accounts_has_at_least_four_use_cases(self):
        assert len(self.result["accounts_team"]) >= 4

    def test_operations_has_at_least_three_use_cases(self):
        assert len(self.result["operations_team"]) >= 3

    def test_administration_has_at_least_three_use_cases(self):
        assert len(self.result["administration"]) >= 3

    def test_each_use_case_has_problem_solution_prompt_output(self):
        all_cases = (
            self.result["accounts_team"]
            + self.result["operations_team"]
            + self.result["administration"]
        )
        for uc in all_cases:
            assert "problem" in uc, f"Missing 'problem' in use case: {uc.get('use_case')}"
            assert "ai_solution" in uc, f"Missing 'ai_solution' in use case: {uc.get('use_case')}"
            assert "example_prompt" in uc, f"Missing 'example_prompt' in use case: {uc.get('use_case')}"
            assert "output_example" in uc, f"Missing 'output_example' in use case: {uc.get('use_case')}"

    def test_export_specific_use_cases_present(self):
        """Operations team must have export documentation use cases."""
        op_titles = [uc["use_case"].lower() for uc in self.result["operations_team"]]
        assert any(
            "export" in t or "shipment" in t or "documentation" in t or "vendor" in t
            for t in op_titles
        )


# ---------------------------------------------------------------------------
# Agent 5 — Exercise Design Agent
# ---------------------------------------------------------------------------

class TestExerciseDesignAgent:
    def setup_method(self):
        self.agent = ExerciseDesignAgent()
        self.result = self.agent.run()

    def test_returns_list(self):
        assert isinstance(self.result, list)

    def test_at_least_five_exercises(self):
        assert len(self.result) >= 5

    def test_each_exercise_has_required_fields(self):
        required = ["exercise_number", "title", "scenario", "input_data", "ai_prompt", "expected_output"]
        for ex in self.result:
            for field in required:
                assert field in ex, f"Exercise '{ex.get('title')}' missing field: {field}"

    def test_exercise_numbers_are_sequential(self):
        numbers = [ex["exercise_number"] for ex in self.result]
        assert numbers == list(range(1, len(self.result) + 1))

    def test_exercises_cover_excel_and_email(self):
        titles = [ex["title"].lower() for ex in self.result]
        assert any("excel" in t or "spreadsheet" in t or "formula" in t for t in titles)
        assert any("email" in t or "vendor" in t for t in titles)

    def test_safety_exercise_present(self):
        titles = [ex["title"].lower() for ex in self.result]
        assert any("safety" in t or "security" in t or "data" in t for t in titles)


# ---------------------------------------------------------------------------
# Agent 6 — Training Delivery Agent
# ---------------------------------------------------------------------------

class TestTrainingDeliveryAgent:
    def setup_method(self):
        self.agent = TrainingDeliveryAgent()
        self.result = self.agent.run()

    def test_returns_dict_with_required_keys(self):
        required = [
            "program_overview", "recommended_format", "day_wise_schedule",
            "slide_outline", "interactive_activities", "trainer_guidelines",
        ]
        for key in required:
            assert key in self.result, f"Missing delivery plan key: {key}"

    def test_two_day_schedule(self):
        schedule = self.result["day_wise_schedule"]
        assert len(schedule) == 2

    def test_each_day_has_schedule_slots(self):
        for day in self.result["day_wise_schedule"]:
            assert "schedule" in day
            assert len(day["schedule"]) >= 5

    def test_interactive_activities_present(self):
        activities = self.result["interactive_activities"]
        assert len(activities) >= 4

    def test_trainer_guidelines_present(self):
        guidelines = self.result["trainer_guidelines"]
        assert len(guidelines) >= 8


# ---------------------------------------------------------------------------
# Agent 7 — Security & Compliance Agent
# ---------------------------------------------------------------------------

class TestSecurityComplianceAgent:
    def setup_method(self):
        self.agent = SecurityComplianceAgent()
        self.result = self.agent.run()

    def test_returns_dict_with_required_keys(self):
        required = [
            "data_privacy_guidelines", "confidential_data_risks",
            "safe_usage_rules", "responsible_ai_policy", "post_training_adoption_plan",
        ]
        for key in required:
            assert key in self.result, f"Missing security key: {key}"

    def test_safe_and_unsafe_data_lists_populated(self):
        privacy = self.result["data_privacy_guidelines"]
        assert len(privacy.get("safe_to_use_with_ai", [])) >= 5
        assert len(privacy.get("never_use_with_ai", [])) >= 5

    def test_approved_tools_listed(self):
        privacy = self.result["data_privacy_guidelines"]
        assert len(privacy.get("approved_ai_tools", [])) >= 3

    def test_at_least_ten_safe_usage_rules(self):
        assert len(self.result["safe_usage_rules"]) >= 10

    def test_post_training_plan_has_success_metrics(self):
        plan = self.result["post_training_adoption_plan"]
        assert len(plan.get("success_metrics", [])) >= 5

    def test_confidential_risks_identified(self):
        risks = self.result["confidential_data_risks"]
        assert len(risks) >= 3
        for risk in risks:
            assert "risk" in risk
            assert "description" in risk
            assert "mitigation" in risk


# ---------------------------------------------------------------------------
# Agent 8 — Quality Audit Agent
# ---------------------------------------------------------------------------

class TestQualityAuditAgent:
    def _build_valid_curriculum(self):
        from agents.ld_architect_agent import LDArchitectAgent
        from agents.tool_discovery_agent import ToolDiscoveryAgent
        from agents.use_case_design_agent import UseCaseDesignAgent
        from agents.exercise_design_agent import ExerciseDesignAgent
        from agents.training_delivery_agent import TrainingDeliveryAgent
        from agents.security_compliance_agent import SecurityComplianceAgent

        arch = LDArchitectAgent().run()
        return {
            "table_of_contents": arch["table_of_contents"],
            "tools": ToolDiscoveryAgent().run(),
            "use_cases": UseCaseDesignAgent().run(),
            "exercises": ExerciseDesignAgent().run(),
            "delivery_plan": TrainingDeliveryAgent().run(),
            "security_compliance": SecurityComplianceAgent().run(),
        }

    def test_valid_curriculum_passes(self):
        curriculum = self._build_valid_curriculum()
        agent = QualityAuditAgent()
        report = agent.run(curriculum)
        assert report["overall_verdict"] == "PASS"
        assert report["fail_count"] == 0

    def test_report_has_required_fields(self):
        curriculum = self._build_valid_curriculum()
        agent = QualityAuditAgent()
        report = agent.run(curriculum)
        for key in ["overall_verdict", "pass_count", "warning_count", "fail_count", "findings", "audit_summary"]:
            assert key in report

    def test_insufficient_modules_fails(self):
        curriculum = self._build_valid_curriculum()
        curriculum["table_of_contents"] = curriculum["table_of_contents"][:3]  # too few
        agent = QualityAuditAgent()
        with pytest.raises(QualityAuditError):
            agent.run(curriculum)

    def test_missing_safety_section_fails(self):
        curriculum = self._build_valid_curriculum()
        curriculum["security_compliance"] = {}  # remove safety content
        agent = QualityAuditAgent()
        with pytest.raises(QualityAuditError):
            agent.run(curriculum)

    def test_prohibited_tech_terms_fail(self):
        curriculum = self._build_valid_curriculum()
        # Inject a programming topic into the TOC
        curriculum["table_of_contents"][0]["key_topics"].append("Introduction to Python programming")
        agent = QualityAuditAgent()
        with pytest.raises(QualityAuditError):
            agent.run(curriculum)


# ---------------------------------------------------------------------------
# Full Orchestrator Integration Test
# ---------------------------------------------------------------------------

class TestCurriculumOrchestrator:
    def test_full_pipeline_runs_successfully(self):
        orchestrator = CurriculumOrchestrator()
        curriculum = orchestrator.build()

        # Verify top-level keys are present
        required_keys = [
            "program_title", "target_audience", "training_objectives",
            "expected_outcomes", "table_of_contents", "industry_analysis",
            "tools", "use_cases", "exercises", "delivery_plan",
            "security_compliance", "audit_report",
        ]
        for key in required_keys:
            assert key in curriculum, f"Missing curriculum key: {key}"

    def test_audit_report_passes(self):
        orchestrator = CurriculumOrchestrator()
        curriculum = orchestrator.build()
        assert curriculum["audit_report"]["overall_verdict"] == "PASS"

    def test_program_covers_export_industry(self):
        orchestrator = CurriculumOrchestrator()
        curriculum = orchestrator.build()
        title = curriculum["program_title"].lower()
        # Should reference the target sector or productivity focus
        assert any(word in title for word in ["export", "productivity", "business", "ai"])

    def test_no_coding_content_anywhere(self):
        orchestrator = CurriculumOrchestrator()
        curriculum = orchestrator.build()
        toc = curriculum["table_of_contents"]
        for module in toc:
            for topic in module.get("key_topics", []):
                assert "python" not in topic.lower()
                assert "javascript" not in topic.lower()


# ---------------------------------------------------------------------------
# Document Generator Tests
# ---------------------------------------------------------------------------

class TestDocumentGenerator:
    def setup_method(self):
        from curriculum.document_generator import DocumentGenerator
        orchestrator = CurriculumOrchestrator()
        curriculum = orchestrator.build()
        self.generator = DocumentGenerator(curriculum)

    def test_render_markdown_returns_string(self):
        md = self.generator.render_markdown()
        assert isinstance(md, str)
        assert len(md) > 5000

    def test_all_14_sections_present(self):
        md = self.generator.render_markdown()
        for i in range(1, 15):
            assert f"## {i}." in md, f"Section {i} missing from generated Markdown"

    def test_executive_summary_in_output(self):
        md = self.generator.render_markdown()
        assert "Executive Summary" in md

    def test_module_titles_in_output(self):
        md = self.generator.render_markdown()
        assert "Introduction to AI for Business" in md
        assert "AI for Email" in md
        assert "AI for Excel" in md

    def test_safety_section_in_output(self):
        md = self.generator.render_markdown()
        assert "AI Safety" in md or "Safety and Compliance" in md

    def test_save_markdown_creates_file(self, tmp_path):
        output_file = tmp_path / "test_curriculum.md"
        self.generator.save_markdown(str(output_file))
        assert output_file.exists()
        content = output_file.read_text(encoding="utf-8")
        assert len(content) > 5000
