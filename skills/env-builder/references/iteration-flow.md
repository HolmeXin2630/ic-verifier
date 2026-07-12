# Iteration Flow

For extending or completing a uvc_gen template that doesn't fully meet requirements.

**Triggers:** "template missing", "add to template", "extend template"

## Step 1: Analyze Template

Read the generated files. Identify: missing components, parts to extend, code style conventions.

## Step 2: Plan

Create completion plan following uvc_gen's template style. Define verification for each addition.

## Step 3: Implement

Add missing components. Extend existing functionality. Maintain style consistency.

## Step 4: Review

Read `references/review-step.md`. Follow the review process there.

## Step 5: Verify & Deliver

Compile check (L0) — must pass. If simulator available: elaborate (L1) — must pass, smoke test (L2). Report exactly which levels passed and which were skipped (with reason).
