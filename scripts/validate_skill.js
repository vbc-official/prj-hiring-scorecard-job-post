#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
