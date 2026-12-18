# Writing Outcome-Based Hiring Scorecards and Unbiased Job Posts (Viết bảng điểm tuyển dụng theo kết quả và JD không thiên kiến)

> **Category / Danh mục:** Operations, Projects & Leadership | **Repository:** `vbc-official/prj-hiring-scorecard-job-post` | **License:** MIT

- **EN:** Creates structured, outcome-based hiring scorecards tied to 6-12 month role deliverables and bias-checked job descriptions that attract qualified, diverse candidate pools.
- **VI:** **Viết bảng điểm tuyển dụng theo kết quả và JD không thiên kiến** - Tạo bảng điểm tuyển dụng gắn với đầu ra 6-12 tháng của vị trí cùng bản mô tả công việc đã rà soát thiên kiến nhằm thu hút nguồn ứng viên đa dạng, chất lượng.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Writing Outcome-Based Hiring Scorecards and Unbiased Job Posts** (**Viết bảng điểm tuyển dụng theo kết quả và JD không thiên kiến**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Opening a new headcount requisition where the hiring manager only has a generic wish-list of traits.
- Refreshing a stalled job post that attracts high application volume but low interview pass-through rates.
- Aligning a hiring panel on exact role expectations before sourcing or screening begins.

**Sample Prompts (EN / VI):**
- *"Use `prj-hiring-scorecard-job-post` to execute Writing Outcome-Based Hiring Scorecards and Unbiased Job Posts for my current project."*
- *"Áp dụng skill `prj-hiring-scorecard-job-post` (Viết bảng điểm tuyển dụng theo kết quả và JD không thiên kiến) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Writing Outcome-Based Hiring Scorecards and Unbiased Job Posts."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Hire for verifiable outcomes and core competencies, not arbitrary years-of-experience proxies or pedigree.
- Separate Must-Have requirements (true day-one dealbreakers) from Nice-to-Have skills to avoid deterring strong candidates.
- Build the hiring scorecard before writing the job post so every interview question maps directly to a job outcome.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Role Title & Level** | Internal job title, compensation band/level, and reporting line. |
| **Mission & 12-Month Outcomes** | The 3-5 concrete business outcomes this hire must deliver in year one. |
| **Core Competencies** | Technical, operational, and collaboration behaviors required to hit the outcomes. |
| **Location & Compensation** | Remote/hybrid/onsite policy, salary range, and visa/timezone constraints. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Role Title & Level": "<Internal job title, compensation band/level, and>",
  "Mission & 12-Month Outcomes": "<The 3-5 concrete business outcomes this hire mus>",
  "Core Competencies": "<Technical, operational, and collaboration behavi>",
  "Location & Compensation": "<Remote/hybrid/onsite policy, salary range, and v>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Define the Role Mission and 12-Month Outcomes
  - Write a 2-sentence role mission explaining why this seat exists.
  - Specify 3-5 measurable outcomes for the first 6-12 months (e.g., 'Reduce customer onboarding time from 14 days to 5 days by Q3').

### Step 2: Select 5-7 Observable Competencies
  - Map each 12-month outcome to the specific skills and behaviors needed to achieve it.
  - Define 1-4 behavioral anchor levels for each competency (from 'Not Demonstrated' to 'Exceeds Bar').

### Step 3: Assign Scorecard Ownership Across Interview Stages
  - Allocate 2-3 competencies per interviewer so nothing is missed and no two interviewers ask the same questions.
  - Confirm non-negotiable Must-Have criteria for the initial resume/screen stage.

### Step 4: Draft an Inclusive, Outcome-Led Job Post
  - Lead with the role impact, team context, and what the hire will build in their first 6 months.
  - Split qualifications into 'Required (Must-Have)' (max 5 bullets) and 'Bonus / Nice-to-Have', removing gendered jargon and inflated degree/year gates.

### Step 5: Publish Compensation, Process, and Panel Alignment
  - Include transparent salary range, work-location expectations, and a brief overview of the interview stages.
  - Hold a 20-minute intake kickoff with the recruiter and interview panel to lock the scorecard.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Must-Have Cap: <= 5 required qualifications; anything beyond 5 belongs in Nice-to-Have or is learned on the job.
- Outcome-to-Competency Rule: every competency on the scorecard must trace back to at least one 6-12 month role outcome.
- Bias Check Rule: eliminate superlatives ('ninja', 'rockstar', 'aggressive') and replace 'X+ years' with demonstrable capability.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Copy-pasting an old job description that lists 18 unrelated tools and scares away qualified applicants.
- [!] Evaluating candidates on vague 'culture fit' instead of defined behavioral competencies and values alignment.
- [!] Changing must-have requirements mid-funnel without resetting the scorecard with the hiring panel.

### Verification Checklist
- [ ] Completed Hiring Scorecard (Mission, 3-5 Outcomes, 5-7 Competencies with 1-4 rating anchors).
- [ ] Interview stage-to-competency coverage matrix.
- [ ] Bias-checked, outcome-focused Job Description ready for posting.
- [ ] Recruiter + Hiring Manager intake alignment notes.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/prj-hiring-scorecard-job-post.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\prj-hiring-scorecard-job-post` (Windows) or `~/.gemini/config/plugins/prj-hiring-scorecard-job-post` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/prj-hiring-scorecard-job-post/` into `.agents/skills/prj-hiring-scorecard-job-post` or `.claude/skills/prj-hiring-scorecard-job-post`.

### Repository Layout / Cấu trúc tệp
```text
prj-hiring-scorecard-job-post/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/prj-hiring-scorecard-job-post/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
