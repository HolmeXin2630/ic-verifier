# Assertion verification

Use this guide when adding, changing or reviewing assertions. Keep the checker
self-test separate from the DUT regression. A deliberate violation belongs in
the self-test. The same violation in an ordinary DUT run is a failure.

## Establish the timing contract

- Identify the specification rule, clock, sampled signals, reset polarity,
  cancellation policy and the exact cycles where the rule applies.
- Check the first and last cycles of a transfer, back-to-back transfers, and
  stalls. A sampled-value function such as `$stable` compares against the
  previous sample. Check which transition the property actually observes.
- Name the property and give its failure a stable identifier. In UVM use the
  project's reporting macros. Outside UVM, simulator diagnostics such as
  `$error` and `$fatal` can appear independently of the UVM summary.

## Test the checker

For the [APB address property](coding-standards.md#assertion-and-checker-style),
drive away from the sampling edge and count reports from this property per
sample. Run with assertions enabled.

| Scenario | Expected result |
|---|---|
| Address changes on entry to SETUP | No error |
| Address held from SETUP through stalled ACCESS and completion | No error |
| Address changes on the first ACCESS | One report on that sample |
| Address changes during a stall or on the completion sample | One report per illegal transition |
| Reset aborts a pending transfer | No stale error, then detect a fresh violation after reset |

Check that the activating condition actually occurred. A zero failure count
with no attempted checks cannot demonstrate the behavior. Record attempts or
cover the activating sequence explicitly. For example, measure wait-state
activity separately from the stability assertion.

```systemverilog
apb_wait_seen: cover property (@(posedge clk) disable iff (!rst_n)
    psel && penable && !pready);
```

For each negative control, require the expected identifier, count and timing.
Fail if the report is missing or if any unrelated error occurs. Never waive all
assertion errors to make a negative test pass.

## Verify a project run

Use the consuming project's configured `sim_cmd` or `regression_cmd` in
`work_dir`. Check the local build files before relying on custom targets.
This skill does not provide a simulator log parser or a DUT regression script.

1. Record the source revision, configuration, test, seed and command. Save the
   complete output, including stderr, and preserve the simulator exit status.
2. Confirm the intended test ran to completion and assertion checking was
   enabled. Verify the expected stimulus, checker activity and scoreboard drain.
3. Check the simulator's assertion report, tool diagnostics and UVM summary.
   A clean UVM summary alone cannot rule out simulator errors. Text searches
   help locate diagnostics but cannot establish a pass.
4. Report unexpected assertion failures, mismatches or test timeouts as failures.
   If a required tool, license, log or completion record is missing, identify the
   blocker and leave that check unverified. List unexecuted tests separately.
5. After a change, rerun the affected controls and regressions on the new code.
   Preserve the first failing log and the replay command.
