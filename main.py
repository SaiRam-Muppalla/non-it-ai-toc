"""
main.py — Entry point for the Corporate AI Training Curriculum System.

Run this script to generate the complete curriculum and save it as a
Markdown document in the curriculum/ directory.

Usage:
    python main.py
"""

import json
import os
from curriculum_orchestrator import CurriculumOrchestrator
from curriculum.document_generator import DocumentGenerator


def main():
    # Build the curriculum using the multi-agent system
    orchestrator = CurriculumOrchestrator()
    curriculum = orchestrator.build()

    output_dir = os.path.join(os.path.dirname(__file__), "curriculum")
    os.makedirs(output_dir, exist_ok=True)

    # Save structured JSON
    json_path = os.path.join(output_dir, "curriculum_data.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(curriculum, f, indent=2, ensure_ascii=False)
    print(f"\n[Output] Structured curriculum data saved to: {json_path}")

    # Generate formatted Markdown document
    generator = DocumentGenerator(curriculum)
    md_path = os.path.join(output_dir, "AI_Training_Curriculum_Export_Industry.md")
    generator.save_markdown(md_path)
    print(f"[Output] Curriculum document saved to: {md_path}")

    print("\n✅ All outputs generated successfully.")


if __name__ == "__main__":
    main()
