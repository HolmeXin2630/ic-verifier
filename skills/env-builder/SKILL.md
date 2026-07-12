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

Shared knowledge files live in the project root `knowledge/` directory (External Reference, shared across skills). When reading knowledge files or spawning sub-agents that need them, resolve the path:

- **Dev environment:** `<project_root>/knowledge/`
- **Installed environment:** `<skill_dir>/knowledge/`

Use `{knowledge_dir}` in templates and sub-agent prompts — fill in the correct absolute path based on the current environment.

## Project Configuration

On first use, check for `.ic-verifier.yml` in the project root. If missing, ask the user for simulator and build commands, then save it:

```yaml
simulator: vcs              # vcs / xcelium / questa / other
compile_cmd: ""
elaborate_cmd: ""
sim_cmd: ""
regression_cmd: ""
work_dir: "sim"
```
