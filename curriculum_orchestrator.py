"""
Curriculum Orchestrator

Coordinates all 8 agents to produce the complete corporate AI training
curriculum for non-IT export industry employees.
"""

from agents.industry_analysis_agent import IndustryAnalysisAgent
from agents.ld_architect_agent import LDArchitectAgent
from agents.tool_discovery_agent import ToolDiscoveryAgent
from agents.use_case_design_agent import UseCaseDesignAgent
from agents.exercise_design_agent import ExerciseDesignAgent
from agents.training_delivery_agent import TrainingDeliveryAgent
from agents.security_compliance_agent import SecurityComplianceAgent
from agents.quality_audit_agent import QualityAuditAgent


class CurriculumOrchestrator:
    """
    Orchestrates all 8 specialist agents to build and validate the complete
    corporate AI training curriculum.
    """

    def __init__(self):
        self._agents = {
            "industry_analysis": IndustryAnalysisAgent(),
            "ld_architect": LDArchitectAgent(),
            "tool_discovery": ToolDiscoveryAgent(),
            "use_case_design": UseCaseDesignAgent(),
            "exercise_design": ExerciseDesignAgent(),
            "training_delivery": TrainingDeliveryAgent(),
            "security_compliance": SecurityComplianceAgent(),
            "quality_audit": QualityAuditAgent(),
        }

    def build(self) -> dict:
        """
        Run all agents in sequence and return the validated curriculum.

        Returns
        -------
        dict
            The complete, audit-approved curriculum.
        """
        print("=" * 60)
        print("CORPORATE AI TRAINING CURRICULUM — MULTI-AGENT SYSTEM")
        print("=" * 60)

        # --- Agent 1: Industry Analysis ---
        print(f"\n[Agent 1] Running {self._agents['industry_analysis'].name}...")
        industry_analysis = self._agents["industry_analysis"].run()
        print("  ✓ Industry analysis complete.")

        # --- Agent 2: L&D Architecture ---
        print(f"\n[Agent 2] Running {self._agents['ld_architect'].name}...")
        architecture = self._agents["ld_architect"].run()
        print("  ✓ Curriculum architecture complete.")

        # --- Agent 3: Tool Discovery ---
        print(f"\n[Agent 3] Running {self._agents['tool_discovery'].name}...")
        tools = self._agents["tool_discovery"].run()
        print(f"  ✓ {len(tools)} tools identified.")

        # --- Agent 4: Use Case Design ---
        print(f"\n[Agent 4] Running {self._agents['use_case_design'].name}...")
        use_cases = self._agents["use_case_design"].run()
        total_uc = sum(len(v) for v in use_cases.values() if isinstance(v, list))
        print(f"  ✓ {total_uc} use cases designed.")

        # --- Agent 5: Exercise Design ---
        print(f"\n[Agent 5] Running {self._agents['exercise_design'].name}...")
        exercises = self._agents["exercise_design"].run()
        print(f"  ✓ {len(exercises)} exercises created.")

        # --- Agent 6: Training Delivery ---
        print(f"\n[Agent 6] Running {self._agents['training_delivery'].name}...")
        delivery_plan = self._agents["training_delivery"].run()
        print("  ✓ Training delivery plan complete.")

        # --- Agent 7: Security & Compliance ---
        print(f"\n[Agent 7] Running {self._agents['security_compliance'].name}...")
        security_compliance = self._agents["security_compliance"].run()
        print("  ✓ Security and compliance framework complete.")

        # Assemble the full curriculum
        curriculum = {
            "program_title": architecture["program_title"],
            "target_audience": architecture["target_audience"],
            "training_objectives": architecture["training_objectives"],
            "expected_outcomes": architecture["expected_outcomes"],
            "table_of_contents": architecture["table_of_contents"],
            "industry_analysis": industry_analysis,
            "tools": tools,
            "use_cases": use_cases,
            "exercises": exercises,
            "delivery_plan": delivery_plan,
            "security_compliance": security_compliance,
        }

        # --- Agent 8: Quality Audit ---
        print(f"\n[Agent 8] Running {self._agents['quality_audit'].name}...")
        audit_report = self._agents["quality_audit"].run(curriculum)
        curriculum["audit_report"] = audit_report
        print(f"  ✓ Audit complete. Verdict: {audit_report['overall_verdict']}")
        print(
            f"     PASS: {audit_report['pass_count']} | "
            f"WARNINGS: {audit_report['warning_count']} | "
            f"FAILS: {audit_report['fail_count']}"
        )

        print("\n" + "=" * 60)
        print("CURRICULUM GENERATION COMPLETE")
        print("=" * 60)

        return curriculum
