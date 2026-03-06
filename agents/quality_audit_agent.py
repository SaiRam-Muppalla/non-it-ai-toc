"""
Agent 8 — L&D Quality Audit Agent

Audits the entire curriculum to verify it is suitable for non-tech employees,
practical, interactive, free from jargon, and complete.

Raises QualityAuditError if critical issues are found.
"""

from dataclasses import dataclass
from typing import List


class QualityAuditError(Exception):
    """Raised when the curriculum fails a mandatory quality check."""


@dataclass
class AuditFinding:
    """Represents a single finding from the quality audit."""

    severity: str  # 'PASS', 'WARNING', 'FAIL'
    criterion: str
    finding: str
    recommendation: str = ""


class QualityAuditAgent:
    """Audits the assembled curriculum and returns a structured audit report."""

    name = "L&D Quality Audit Agent"

    # Minimum thresholds for a PASS
    MIN_MODULES = 8
    MIN_USE_CASES = 6
    MIN_EXERCISES = 5
    MIN_TOOLS = 5

    def run(self, curriculum: dict) -> dict:
        """
        Audit the curriculum and return the audit report.

        Parameters
        ----------
        curriculum : dict
            The fully assembled curriculum produced by ``CurriculumOrchestrator``.

        Returns
        -------
        dict
            Audit report with overall verdict, findings list, and improvement notes.

        Raises
        ------
        QualityAuditError
            If any FAIL-level finding is detected.
        """
        findings: List[AuditFinding] = []

        findings.extend(self._check_completeness(curriculum))
        findings.extend(self._check_no_tech_jargon(curriculum))
        findings.extend(self._check_practicality(curriculum))
        findings.extend(self._check_interactivity(curriculum))
        findings.extend(self._check_tool_accessibility(curriculum))
        findings.extend(self._check_export_industry_relevance(curriculum))
        findings.extend(self._check_safety_coverage(curriculum))

        fail_count = sum(1 for f in findings if f.severity == "FAIL")
        warn_count = sum(1 for f in findings if f.severity == "WARNING")
        pass_count = sum(1 for f in findings if f.severity == "PASS")

        overall = "PASS" if fail_count == 0 else "FAIL"

        report = {
            "overall_verdict": overall,
            "pass_count": pass_count,
            "warning_count": warn_count,
            "fail_count": fail_count,
            "findings": [
                {
                    "severity": f.severity,
                    "criterion": f.criterion,
                    "finding": f.finding,
                    "recommendation": f.recommendation,
                }
                for f in findings
            ],
            "audit_summary": self._build_summary(overall, fail_count, warn_count, findings),
        }

        if fail_count > 0:
            failed = [f.criterion for f in findings if f.severity == "FAIL"]
            raise QualityAuditError(
                f"Curriculum failed quality audit. Failed criteria: {failed}"
            )

        return report

    # ------------------------------------------------------------------
    # Audit checks
    # ------------------------------------------------------------------

    def _check_completeness(self, curriculum: dict) -> List[AuditFinding]:
        findings = []

        module_count = len(curriculum.get("table_of_contents", []))
        use_case_count = sum(
            len(v)
            for v in curriculum.get("use_cases", {}).values()
            if isinstance(v, list)
        )
        exercise_count = len(curriculum.get("exercises", []))
        tool_count = len(curriculum.get("tools", []))

        checks = [
            (module_count, self.MIN_MODULES, "Module Count"),
            (use_case_count, self.MIN_USE_CASES, "Use Case Count"),
            (exercise_count, self.MIN_EXERCISES, "Exercise Count"),
            (tool_count, self.MIN_TOOLS, "Tool Count"),
        ]

        for actual, minimum, label in checks:
            if actual >= minimum:
                findings.append(
                    AuditFinding(
                        severity="PASS",
                        criterion=f"Completeness — {label}",
                        finding=f"{actual} items found (minimum required: {minimum})",
                    )
                )
            else:
                findings.append(
                    AuditFinding(
                        severity="FAIL",
                        criterion=f"Completeness — {label}",
                        finding=f"Only {actual} items found (minimum required: {minimum})",
                        recommendation=f"Add at least {minimum - actual} more {label.lower()} items.",
                    )
                )

        return findings

    def _check_no_tech_jargon(self, curriculum: dict) -> List[AuditFinding]:
        """Verify that no programming or advanced technical terms appear in titles."""
        import re

        prohibited_terms = [
            "python", "javascript", "coding", "programming", r"\bapi\b",
            r"\bsql\b", "database", "algorithm", "neural network",
            "machine learning model", "deep learning", r"\bbackend\b",
            r"\bfrontend\b", "deployment", "cloud architecture",
        ]

        all_text = " ".join(str(v) for v in curriculum.get("table_of_contents", [])).lower()
        found_terms = [
            term for term in prohibited_terms if re.search(term, all_text)
        ]

        if found_terms:
            return [
                AuditFinding(
                    severity="FAIL",
                    criterion="No Technical Jargon",
                    finding=f"Prohibited technical terms found: {found_terms}",
                    recommendation=(
                        "Remove or replace all programming and technical terms. "
                        "Use plain business language throughout."
                    ),
                )
            ]

        return [
            AuditFinding(
                severity="PASS",
                criterion="No Technical Jargon",
                finding="No prohibited technical terms found in module titles or topics.",
            )
        ]

    def _check_practicality(self, curriculum: dict) -> List[AuditFinding]:
        """Every module must have hands-on exercises."""
        modules = curriculum.get("table_of_contents", [])
        modules_without_exercises = [
            m.get("title", f"Module {m.get('module_number', '?')}")
            for m in modules
            if not m.get("hands_on_exercises")
        ]

        if modules_without_exercises:
            return [
                AuditFinding(
                    severity="FAIL",
                    criterion="Practicality — Exercises in All Modules",
                    finding=f"Modules missing exercises: {modules_without_exercises}",
                    recommendation="Add at least one hands-on exercise to every module.",
                )
            ]

        return [
            AuditFinding(
                severity="PASS",
                criterion="Practicality — Exercises in All Modules",
                finding="All modules include hands-on exercises.",
            )
        ]

    def _check_interactivity(self, curriculum: dict) -> List[AuditFinding]:
        """Verify the delivery plan includes interactive activities."""
        delivery = curriculum.get("delivery_plan", {})
        activities = delivery.get("interactive_activities", [])

        if len(activities) < 3:
            return [
                AuditFinding(
                    severity="WARNING",
                    criterion="Interactivity",
                    finding=f"Only {len(activities)} interactive activities found.",
                    recommendation="Add more group activities, discussions, or competitions.",
                )
            ]

        return [
            AuditFinding(
                severity="PASS",
                criterion="Interactivity",
                finding=f"{len(activities)} interactive activities included.",
            )
        ]

    def _check_tool_accessibility(self, curriculum: dict) -> List[AuditFinding]:
        """All recommended tools must be accessible without coding."""
        tools = curriculum.get("tools", [])
        complex_tools = [
            t["tool"]
            for t in tools
            if any(
                term in t.get("what_it_does", "").lower()
                for term in ["api key", "command line", "install python", "script"]
            )
        ]

        if complex_tools:
            return [
                AuditFinding(
                    severity="WARNING",
                    criterion="Tool Accessibility",
                    finding=f"Tools with potential technical complexity: {complex_tools}",
                    recommendation="Verify these tools can be used without any coding or technical setup.",
                )
            ]

        return [
            AuditFinding(
                severity="PASS",
                criterion="Tool Accessibility",
                finding="All recommended tools are accessible to non-technical employees.",
            )
        ]

    def _check_export_industry_relevance(self, curriculum: dict) -> List[AuditFinding]:
        """Verify export-specific use cases are present."""
        use_cases = curriculum.get("use_cases", {})
        export_keywords = ["export", "shipment", "invoice", "vendor", "documentation", "lc"]

        # Serialise the full use_cases structure to a single searchable string.
        # str(use_cases) produces a Python repr that includes all nested values.
        all_uc_text = str(use_cases).lower()
        matched = [kw for kw in export_keywords if kw in all_uc_text]

        if len(matched) < 3:
            found_desc = f"found: {matched}" if matched else "none found"
            return [
                AuditFinding(
                    severity="WARNING",
                    criterion="Export Industry Relevance",
                    finding=f"Too few export-specific terms in use cases ({found_desc})",
                    recommendation="Add more export industry-specific scenarios and examples.",
                )
            ]

        return [
            AuditFinding(
                severity="PASS",
                criterion="Export Industry Relevance",
                finding=(
                    f"Export industry context is well represented. "
                    f"Keywords found: {matched}"
                ),
            )
        ]

    def _check_safety_coverage(self, curriculum: dict) -> List[AuditFinding]:
        """Verify AI safety content is present."""
        safety = curriculum.get("security_compliance", {})

        required_keys = [
            "data_privacy_guidelines",
            "safe_usage_rules",
            "responsible_ai_policy",
        ]
        missing = [k for k in required_keys if k not in safety]

        if missing:
            return [
                AuditFinding(
                    severity="FAIL",
                    criterion="AI Safety Coverage",
                    finding=f"Missing safety sections: {missing}",
                    recommendation="Add the missing safety and compliance sections.",
                )
            ]

        return [
            AuditFinding(
                severity="PASS",
                criterion="AI Safety Coverage",
                finding="All required AI safety and compliance sections are present.",
            )
        ]

    # ------------------------------------------------------------------
    # Summary builder
    # ------------------------------------------------------------------

    def _build_summary(
        self,
        overall: str,
        fail_count: int,
        warn_count: int,
        findings: List[AuditFinding],
    ) -> str:
        lines = [
            f"CURRICULUM QUALITY AUDIT REPORT",
            f"================================",
            f"Overall Verdict: {overall}",
            f"Criteria Passed: {sum(1 for f in findings if f.severity == 'PASS')}",
            f"Warnings: {warn_count}",
            f"Failures: {fail_count}",
            "",
        ]

        if overall == "PASS":
            lines.append(
                "The curriculum meets all mandatory quality standards. It is suitable "
                "for non-technical employees, practically focused, export-industry "
                "relevant, interactive, and includes appropriate AI safety content."
            )
        else:
            lines.append(
                "The curriculum has FAILED the quality audit. The issues listed above "
                "must be resolved before the programme is delivered."
            )

        if warn_count > 0:
            lines.append("")
            lines.append("Warnings (non-blocking, but recommended to address):")
            for f in findings:
                if f.severity == "WARNING":
                    lines.append(f"  - [{f.criterion}] {f.finding}")
                    if f.recommendation:
                        lines.append(f"    Recommendation: {f.recommendation}")

        return "\n".join(lines)
