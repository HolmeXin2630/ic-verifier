# Review Step

Shared review sub-agent process. Used by Full Flow, Light Flow, and Iteration Flow.

## How to Run

1. Read `references/review-agent-prompt.md` for the sub-agent prompt template
2. Fill in all variables:
   - `{file_list}` — all generated/modified file paths
   - `{knowledge_dir}` — resolved per SKILL.md `## Knowledge`
   - `{template_dir}` — absolute path of the template used by the project, or `N/A` for hand-written code
3. Spawn sub-agent via Agent tool with the filled prompt

## After Sub-Agent Returns

| Verdict | Action |
|---------|--------|
| **pass / pass-with-nits** | Proceed to next step |
| **changes-required** | Fix blocking findings, rerun affected checks, then re-spawn review-agent |
| **blocked** | Report to user, wait for decision |

Max 2 re-review rounds. If still `changes-required` after round 2, report to user.
