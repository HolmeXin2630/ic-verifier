---
name: env-builder
description: Use when building, modifying, or reviewing UVM components, UVCs, VIP, or SV verification infrastructure.
---

# UVM Environment Builder

## Flow Classification

| Flow | When | Triggers | Read this file |
|------|------|----------|---------------|
| **Full Flow** | New component, major refactoring | "create", "build", "new UVC", "from scratch" | `references/full-flow.md` |
| **Iteration Flow** | Extend uvc_gen template | "template missing", "add to template" | `references/iteration-flow.md` |
| **Light Flow** | Bug fix, feature add | "add", "fix", "modify", "update" | `references/light-flow.md` |
| **Review-Only** | Review without modification | "review", "check", "audit" | `references/review-flow.md` |

When ambiguous, ask: "Is this a new component, a template iteration, a modification, or a review?"

Disambiguation:
- "add a new component" → Full Flow (new, not a modification)
- "add feature to existing" → Light Flow
- "refactor" → Full Flow if touching 3+ files, otherwise Light Flow
- "fix bug" → Light Flow
- "review" with no modification intent → Review-Only

## Executing the Flow

1. Determine the flow from the table above
2. **Read only the corresponding flow file** — do not read the others
3. Follow the steps in that file
4. Each flow file contains its own knowledge references, templates, and checklists

## Knowledge

Use the directory containing this `SKILL.md` as `{skill_dir}` in both a checkout
and an installation. Resolve `references/` and `knowledge/` relative to it.
Pass the absolute path `{skill_dir}/knowledge` as `{knowledge_dir}` to reviewers.
The project root is the user's verification project, where build commands run.

Read the relevant guides before implementing a component. Use
[UVC construction](knowledge/uvc-construction.md) for structure,
[design patterns](knowledge/design-patterns.md) for data flow and matching,
[coding standards](knowledge/coding-standards.md) for SV/UVM conventions,
[assertion verification](knowledge/assertion-verification.md) for checker tests,
and the [review framework](knowledge/review-framework.md) for findings.
If a required guide is missing, stop that step and report the missing path.

## Project Configuration

For build and simulation tasks, check for `.ic-verifier.yml` in the project root.
If missing, ask the user for simulator and build commands, then save it.
Static reviews can run without a simulator configuration.

```yaml
simulator: vcs              # vcs / xcelium / questa / other
compile_cmd: ""
elaborate_cmd: ""
sim_cmd: ""
lint_cmd: ""
regression_cmd: ""
work_dir: "sim"
```
