# IC Verifier

Agent skills for planning IC verification and building, modifying and reviewing SV/UVM verification environments.

## What It Does

Use [`/testplan`](skills/testplan/SKILL.md) to draft a verification plan from a specification or independently review an existing plan.

For a new component, `/env-builder` guides your agent through these steps.

1. **Clarify requirements** before writing any code
2. **Write a spec** for your approval
3. **Create an implementation plan** with verification strategy
4. **Implement with TDD** — test first, code second
5. **Review** against UVM methodology and coding standards
6. **Loop** until all checks pass

## Installation

使用 Node.js 和 npx 从 GitHub 安装发布版本。

```bash
npx skills add HolmeXin2630/ic-verifier -g
```

`-g` 表示全局安装（所有项目可用）。省略 `-g` 则仅当前项目可用。

要试用尚未推送的本地修改，在目标验证项目目录运行以下命令，将路径换成仓库的绝对路径。

```bash
npx skills add /path/to/ic-verifier --skill testplan --agent codex --project
npx skills add /path/to/ic-verifier --skill env-builder --agent codex --project
```

两个技能可以单独安装。Claude Code 项目可把 `--agent codex` 换成 `--agent claude-code`。

`env-builder` 自带[五份知识文档](skills/env-builder/knowledge/)，源码和安装目录均以 `SKILL.md` 所在位置为基准。升级后若缺少文档，请从修复后的版本重新安装。

首次创建 UVC/VIP 时，技能根据[生成步骤](skills/env-builder/references/full-flow.md)复用项目生成器或将指定版本的 `uvc_gen` 下载到用户缓存。下载需要 Git、Python 3 和网络访问。缺少 Jinja2 或 Rich 时使用独立虚拟环境。手写项目的静态审阅无需生成器或仿真器。

## Usage

### 生成或审查 Testplan

在支持斜杠命令的客户端使用 `/testplan`，在 Codex 中也可以用 `$testplan`。以下是给 Agent 的请求，`generate` 和 `review` 可换成自然语言。

```text
/testplan generate 从 block-spec.md 生成自研 UT 的验证计划，保存为 draft.md
/testplan generate 根据 integration.md、IP 配置和版本差异，规划本次 SoC 集成验证
/testplan review 对照 block-spec.md 独立审查 existing-plan.md，保留原 ID，给出最小修改建议
/testplan review 只有 existing-plan.md，检查内部一致性和检错能力
```

- **生成**会给出范围、规格去向、验证点、关联场景、检查方法、反例和缺口。复用 IP 和自研封装可分别选择深度，详见[验证责任与拆解方法](docs/testplan/TESTPLAN-METHOD.md)。
- **审查**会从原始依据独立推导，再比对已有计划。只有计划时标明内部审查范围，无法核定规格完整性。
- 默认不改原件，不需要 `.ic-verifier.yml`、仿真器或回归平台。见[可复现试用](tests/testplan/README.md)和[APB 教学示例](docs/testplan/TESTPLAN-APB.md)。
- 后续如何使用各项目的回归结果评估和补齐验证点，见[验证闭环设计草案](docs/testplan/TESTPLAN-DESIGN.md)。

### 使用 env-builder

在你的 AI agent 中运行：

```
> /env-builder
```

For builds and simulations, the skill helps create `.ic-verifier.yml` in your verification project. Confirm the simulator, working directory and commands for that project.

### Creating a New Component

```
> /env-builder
> Create an APB UVC with driver, monitor, and sequencer
```

The skill will walk you through requirements → spec → plan → implementation → review.

### Modifying Existing Code

```
> /env-builder
> Add error injection to the AXI driver
```

The skill will use the light flow: understand → clarify scope → TDD → implement → review.

### Reviewing Code

```
> /env-builder
> Review this UVM monitor for methodology issues
```

The skill will review against coding standards and UVM best practices.

## Skills

| Skill | Command | Status |
|-------|---------|--------|
| UVM Environment Builder | `/env-builder` | ✅ Available |
| Verification plan generation and review | `/testplan` | ✅ Available |
| Coverage Closure | `/coverage` | 🔜 Planned |
| Formal Property | `/formal` | 🔜 Planned |

## Project Configuration

The following project configuration applies to `env-builder` build and simulation tasks.

```yaml
simulator: vcs
compile_cmd: "vcs -full64 -sverilog +incdir+..."
elaborate_cmd: ""
sim_cmd: "./simv +UVM_TESTNAME=..."
lint_cmd: ""
regression_cmd: "make regression"
work_dir: "sim"
```

## 开发与回归测试

在本仓库根目录运行。需要 Python 3、Make、C++ 工具链、Verilator 和 Node.js。已测试 Verilator 5.052、Node.js 24 和 skills 1.12.1。

```bash
make test
make test UVM_HOME=/path/to/uvm-core
```

- `make test-install` 在临时项目和临时 HOME 中用真实 CLI 分别安装两个技能，检查 Codex、Claude Code 两种客户端的项目级和全局安装，逐份比对包内资源和引用。优先使用本地或 PATH 中的 `skills`，否则通过 npx 获取 1.12.1。离线运行前可用 `npm install --no-save --no-package-lock --ignore-scripts skills@1.12.1` 准备依赖。
- `make test-sv` 直接提取 Markdown 中的代码，运行 APB 地址断言、按 ID 匹配的记分板和多位宽 package 示例。前两项用最小 UVM 替身统计错误，包括故意注入的违规行为。
- 设置 `UVM_HOME` 后，额外用真实 UVM 库对文档中的 package、组件、序列和两个记分板做联合静态检查。该目录需包含 `src/uvm_pkg.sv`。未设置时明确跳过此项。GitHub Actions 指定 UVM 2020.3.1 运行完整测试。

这些检查验证技能安装和选定示例。目标芯片的 DUT 仿真及回归仍由项目配置提供。

## License

MIT
