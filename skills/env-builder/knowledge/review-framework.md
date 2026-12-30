# Review Framework

## Verdict

Review output starts with a verdict:

- **pass**: No blocking issues in the reviewed scope. Report simulation evidence separately.
- **pass-with-nits**: Minor suggestions, non-blocking
- **changes-required**: Blocking issues found, must fix before completion
- **blocked**: Cannot proceed without user decision (missing spec, ambiguous requirement)

## Finding Categories

### Blocking Correctness Issues
Issues that will cause simulation failures, data corruption, or protocol violations.

**必须检查的阻塞性问题：**
- 接口信号方向、采样时序或驱动冲突
- 协议违规
- 事务丢失、覆盖或重复匹配
- 死锁风险

### Methodology Issues
Violations of UVM best practices that cause maintainability or reuse problems.
- Wrong phase usage
- Missing factory registration
- Improper config_db usage
- TLM connection errors
- Objection handling errors

### API/Design Issues
Interface design problems that affect usability or reusability.
- Inconsistent naming
- Leaking implementation details
- Missing or unclear public API
- Poor parameterization

### Verification Gaps
Missing or insufficient verification coverage.
- Test cases not defined
- Edge cases not covered
- Non-runnable environment not reported

### Maintainability Suggestions
Non-blocking suggestions for long-term code health.
- Code organization
- Comment quality
- Duplication
- Complexity

## Finding Format

Each finding must include:
- **Location**: file path and line number
- **Issue**: what is wrong
- **Why it matters**: why this is important in SV/UVM context
- **Fix**: suggested fix
- **Blocking**: yes/no

## Review Checklist Reference

The reviewer applies the following checks (domain-specific checks are in each skill's references):

### 必须检查的项目

#### 1. Interface 与采样时序

- [ ] 按协议逐项核对采样沿、驱动沿、clocking block 的 skew 和信号方向。
- [ ] 检查多驱动、竞争、复位和接口类型不匹配。存在这些正确性问题时阻塞交付。
- [ ] 本仓库的 UVC 模板约定只用 clocking block 访问信号，不声明 modport。
      评审已有项目时先读取其约定。仅凭 modport 出现不能推断存在竞争。

#### 2. UVC 框架符合性

- [ ] 验证 driver 和 monitor 的任务确实被当前基类和 phase 调度。
- [ ] 对采用本模板的项目，检查 `run()`、通过 config 传递 VIF、在构造函数创建
      `broadcaster`、agent 不管理 run phase 及 `extern` 声明约定。
- [ ] 对其他环境，根据项目规则检查生命周期、配置和 TLM 连接，分别报告风格和正确性问题。

#### 3. UVM 方法论 (Methodology)
检查项：
- [ ] Factory registration 正确
- [ ] Config_db 使用正确
- [ ] Phase 行为正确
- [ ] Objection 处理正确
- [ ] TLM 连接正确

#### 4. 代码质量 (Maintainability)
检查项：
- [ ] 命名规范一致
- [ ] 注释质量良好
- [ ] 无重复代码
- [ ] 复杂度合理

### 其他检查项

5. Transaction lifecycle safe (copy/clone/randomize)
6. Driver/monitor/sequencer responsibilities separated
7. Scoreboard matching keys, outstanding limits, ordering, snapshots and reset policy agree with the protocol. Test loss, duplication, allowed reordering and end-of-test leftovers.
8. API is usable and stable
9. Verification coverage defined
10. No race conditions or implicit timing assumptions
11. **Assertion verification** (if assertions are present):
    - Assertions use proper timing conditions
    - Positive and negative controls demonstrate assertion activity and error reporting
    - Verification script checks for assertion errors
    - No false passes due to assertion error reporting
