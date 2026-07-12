# Full Flow

For new components, major refactoring, or building from scratch.

## Step 1: Classify Component Type

Identify from the user's request: UVC/VIP, agent, driver, monitor, sequencer, sequence library, transaction, scoreboard, register adapter, SV package, utility library.

## Step 2: Requirements Clarification

Ask questions filtered by component type. Ask 3-5 at a time, wait for answers.

Core questions:
1. Component type? (UVC / agent / driver / monitor / scoreboard / SV package)
2. Protocol/interface?
3. Transaction — exists or create?
4. Usage? (standalone / SoC / reusable library)
5. Multi-instance?
6. Public API — how to instantiate?
7. Config knobs?
8. UVM phases? TLM ports?
9. Error handling?
10. Completion criteria? Simulator? (VCS / Xcelium / Questa)

UVC-specific: Scoreboard? Coverage? Error scenarios? Backdoor?

**Do NOT proceed until requirements are clear.** If user says "just do it", ask at minimum:
- What is the public API?
- What are the key behaviors?
- Verification completion criteria?

## Step 3: Generate UVC Template (UVC/VIP only)

**Skip this step for non-UVC types.**

Infer uvc_gen parameters: uvc_name (protocol name), mode (single/mstslv), agent_num, optional components (--with-coverage, --with-scoreboard, --with-env).

Check uvc_gen availability: look for `tools/uvc_gen/uvc_gen.py` in skill directory. If not found:
```bash
mkdir -p <skill-dir>/tools && git clone --depth 1 https://github.com/HolmeXin2630/uvc_gen.git <skill-dir>/tools/uvc_gen
pip3 install jinja2 rich
```

Generate: `python3 tools/uvc_gen/uvc_gen.py -n {name} -m {mode} -v v1.0 -o {project_dir} [--with-env]`

After generation: read the generated files, analyze structure and style.

## Step 4: Write Spec

Produce spec with these sections:
- **Overview** — what and why (one paragraph)
- **Goals / Non-Goals**
- **Public API** — class hierarchy, instantiation example, config knobs table, TLM ports table
- **Architecture** — internal structure and data flow
- **UVM Phase Behavior** table (phase → action)
- **Error Handling** table (scenario → action → severity)
- **Verification Strategy** table (behavior → method → level)

Present to user for approval.

## Step 5: Write Plan

Produce plan with:
- **Files** table (file / action / description)
- **Steps** — each with: what, files, verification level, implement/verify checklist
- **Risks** table (risk → impact → mitigation)

Present to user for approval.

## Step 6: Verification Strategy

Define verification level per component:

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| SV utility | L0 + unit tests | L0 + L3 |
| UVM component | L0 + L1 + L2 | L0-L3 |
| UVC / VIP | L0 + L1 + L2 | L0-L4 |

Ladder: L0=Compile, L1=Elaborate, L2=Smoke, L3=Functional, L4=Edge Cases.

Non-runnable environment: report honestly what was verified and what was not.

## Step 7: Implement

Implement one component at a time. After each: compile (L0). After all: elaborate (L1) if simulator available. Follow the verification level from Step 6.

## Step 8: Review

Read `references/review-step.md`. Follow the review process there.

## Step 9: Convergence

All four must hold:
1. Every spec requirement has a corresponding implementation
2. Minimum verification level from Step 6 achieved
3. Review verdict is pass or pass-with-nits
4. Zero blocking findings remain

If any fails: small fixes → auto-fix. Large issues → ask user. Blockers → stop and ask.
