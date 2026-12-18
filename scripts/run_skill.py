#!/usr/bin/env python3
"""Python runner and input validator for prj-hiring-scorecard-job-post."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "431",
  "slug": "prj-hiring-scorecard-job-post",
  "title": "Writing Outcome-Based Hiring Scorecards and Unbiased Job Posts",
  "description": "Creates structured, outcome-based hiring scorecards tied to 6-12 month role deliverables and bias-checked job descriptions that attract qualified, diverse candidate pools.",
  "category": "Operations, Projects & Leadership",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Role Title & Level",
      "detail": "Internal job title, compensation band/level, and reporting line."
    },
    {
      "field": "Mission & 12-Month Outcomes",
      "detail": "The 3-5 concrete business outcomes this hire must deliver in year one."
    },
    {
      "field": "Core Competencies",
      "detail": "Technical, operational, and collaboration behaviors required to hit the outcomes."
    },
    {
      "field": "Location & Compensation",
      "detail": "Remote/hybrid/onsite policy, salary range, and visa/timezone constraints."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Define the Role Mission and 12-Month Outcomes",
      "actions": [
        "Write a 2-sentence role mission explaining why this seat exists.",
        "Specify 3-5 measurable outcomes for the first 6-12 months (e.g., 'Reduce customer onboarding time from 14 days to 5 days by Q3')."
      ]
    },
    {
      "stepTitle": "Select 5-7 Observable Competencies",
      "actions": [
        "Map each 12-month outcome to the specific skills and behaviors needed to achieve it.",
        "Define 1-4 behavioral anchor levels for each competency (from 'Not Demonstrated' to 'Exceeds Bar')."
      ]
    },
    {
      "stepTitle": "Assign Scorecard Ownership Across Interview Stages",
      "actions": [
        "Allocate 2-3 competencies per interviewer so nothing is missed and no two interviewers ask the same questions.",
        "Confirm non-negotiable Must-Have criteria for the initial resume/screen stage."
      ]
    },
    {
      "stepTitle": "Draft an Inclusive, Outcome-Led Job Post",
      "actions": [
        "Lead with the role impact, team context, and what the hire will build in their first 6 months.",
        "Split qualifications into 'Required (Must-Have)' (max 5 bullets) and 'Bonus / Nice-to-Have', removing gendered jargon and inflated degree/year gates."
      ]
    },
    {
      "stepTitle": "Publish Compensation, Process, and Panel Alignment",
      "actions": [
        "Include transparent salary range, work-location expectations, and a brief overview of the interview stages.",
        "Hold a 20-minute intake kickoff with the recruiter and interview panel to lock the scorecard."
      ]
    }
  ],
  "rules": [
    "Must-Have Cap: <= 5 required qualifications; anything beyond 5 belongs in Nice-to-Have or is learned on the job.",
    "Outcome-to-Competency Rule: every competency on the scorecard must trace back to at least one 6-12 month role outcome.",
    "Bias Check Rule: eliminate superlatives ('ninja', 'rockstar', 'aggressive') and replace 'X+ years' with demonstrable capability."
  ],
  "pitfalls": [
    "Copy-pasting an old job description that lists 18 unrelated tools and scares away qualified applicants.",
    "Evaluating candidates on vague 'culture fit' instead of defined behavioral competencies and values alignment.",
    "Changing must-have requirements mid-funnel without resetting the scorecard with the hiring panel."
  ],
  "checklist": [
    "Completed Hiring Scorecard (Mission, 3-5 Outcomes, 5-7 Competencies with 1-4 rating anchors).",
    "Interview stage-to-competency coverage matrix.",
    "Bias-checked, outcome-focused Job Description ready for posting.",
    "Recruiter + Hiring Manager intake alignment notes."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
