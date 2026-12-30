# Review-Only Flow

For reviewing existing code without modification.

**Triggers:** "review", "check", "audit", "evaluate"

## Step 1: Read

Read target files and any available spec/documentation.

## Step 2: Review

Read these knowledge files as needed (resolve paths per SKILL.md `## Knowledge`):
- `{knowledge_dir}/review-framework.md` — verdict format and finding categories
- `{knowledge_dir}/coding-standards.md` — naming, style, **interface/modport rules**
- `{knowledge_dir}/uvc-construction.md` — UVC/agent/driver/monitor patterns
- `{knowledge_dir}/design-patterns.md` — factory, config_db, TLM, reset
- `{knowledge_dir}/assertion-verification.md` — assertion activity and negative controls

Review against: UVM methodology, coding standards, API design, verification completeness.

### Mandatory Checklist

Apply every applicable item in `{knowledge_dir}/review-framework.md`. Report
which project and template conventions apply. For scoreboards, check matching
keys and end-of-test residue. For assertions, check activation and intentional
failures. Separate static findings from results actually observed in simulation.

Output: Verdict (pass/pass-with-nits/changes-required/blocked) + findings per category.

## Step 3: Generate Annotation HTML

Read `references/review-annotation-template.html` as the base template.

For each finding, generate an HTML block following the template's `.finding` pattern (severity, category, title, location, issue, why, fix). Replace template placeholders (`{{UVC_NAME}}`, `{{FINDING_COUNT}}`, `{{VERDICT}}`, `{{FINDINGS_HTML}}`) with actual values.

Save to `<uvc_path>/review_annotations.html`.

After saving, tell the user:
1. File path
2. Open in browser, annotate each finding (Fix/Skip/Defer/Discuss/Disagree)
3. Click "导出为 review.md" to export
4. After export, tell Claude to read review.md

## Step 4: Report

Present findings summary to user. Do NOT modify code unless explicitly asked.

Wait for user to complete annotation and export, then read the exported `review.md` to proceed.
