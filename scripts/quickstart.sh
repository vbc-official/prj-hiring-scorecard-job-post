#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="431"
SKILL_SLUG="prj-hiring-scorecard-job-post"
REPO_URL="https://github.com/vbc-official/prj-hiring-scorecard-job-post.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Role Title & Level" "Internal job title, compensation band/level, and reporting line."
  printf '  - %s: %s\n' "Mission & 12-Month Outcomes" "The 3-5 concrete business outcomes this hire must deliver in year one."
  printf '  - %s: %s\n' "Core Competencies" "Technical, operational, and collaboration behaviors required to hit the outcomes."
  printf '  - %s: %s\n' "Location & Compensation" "Remote/hybrid/onsite policy, salary range, and visa/timezone constraints."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Completed Hiring Scorecard (Mission, 3-5 Outcomes, 5-7 Competencies with 1-4 rating anchors)."
  printf '%s\n' "2. [ ] Interview stage-to-competency coverage matrix."
  printf '%s\n' "3. [ ] Bias-checked, outcome-focused Job Description ready for posting."
  printf '%s\n' "4. [ ] Recruiter + Hiring Manager intake alignment notes."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
