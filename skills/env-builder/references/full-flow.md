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

## Step 3: Write Spec

Produce spec with these sections:
- **Overview** — what and why (one paragraph)
- **Goals / Non-Goals**
- **Public API** — class hierarchy, instantiation example, config knobs table, TLM ports table
- **Architecture** — internal structure and data flow
- **UVM Phase Behavior** table (phase → action)
- **Error Handling** table (scenario → action → severity)
- **Verification Strategy** table (behavior → method → level)

Present to user for approval.

## Step 4: Write Plan

Produce plan with:
- **Files** table (file / action / description)
- **Steps** — each with: what, files, verification level, implement/verify checklist
- **Risks** table (risk → impact → mitigation)

Present to user for approval.

## Step 5: Generate UVC Template (new UVC/VIP only)

Skip this step for existing environments and other component types. Use the
project's generator if provided. Otherwise use a writable cache outside the
installed skill. On first use, clone into a fresh directory and pin the tested revision.

```bash
rev=9b079dad2c6c13c573ea093b16ea8f9e2ce773db
tool="${XDG_CACHE_HOME:-$HOME/.cache}/ic-verifier/uvc_gen-$rev"
git clone --no-checkout https://github.com/HolmeXin2630/uvc_gen.git "$tool" &&
git -C "$tool" checkout --detach "$rev"
```

On reuse, verify the checkout and template directory. Run `python3 -c 'import jinja2, rich'`.
If imports fail, create a virtual environment with `python3 -m venv "$tool/.venv"`,
install using `"$tool/.venv/bin/python" -m pip install jinja2 rich` and use that
interpreter for generation. Stop generation on missing dependencies.

Run the absolute script path with the approved name, mode, counts and optional
flags. Use a fresh output directory to avoid overwriting an existing UVC.
For example, with `out` set to an absolute staging directory, choose one command.

```bash
python3 "$tool/uvc_gen.py" -n apb -m single --agent-num 2 --with-env --with-coverage --with-scoreboard -v v1.0 -o "$out"
python3 "$tool/uvc_gen.py" -n axi -m mstslv --mst-num 2 --slv-num 3 --with-env -v v1.0 -o "$out"
```

Check diagnostics, generated files, package includes and instance counts before
integrating. At this revision `xxx_uvc_mstslv/xxx_env_cfg.sv` defaults to 1/1
even when the CLI receives other counts. Set `master_num` and `slave_num` on the
configuration object **before** its `build()`, then inject it into the environment.
Record the actual template path for review (`templates/default/xxx_uvc` for
single or `templates/default/xxx_uvc_mstslv` for master/slave).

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
