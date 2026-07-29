# resume-interview-skill

面向技术岗位的简历驱动型模拟面试 Skill。它从候选人的项目经历、技术栈和业务背景出发，生成更接近真实面试的问题，而不是通用八股题。

## MVP 能力

- 接收 UTF-8 纯文本或 Markdown 简历
- 识别前端、AI Agent、Rust 等技术关键词与项目线索
- 生成包含概率、考察点、回答思路和追问的结构化问题
- 提供可替换的简历分析器与问题生成器接口
- 提供离线启发式实现，未配置任何 LLM 也能运行

第一阶段刻意不实现 PDF/DOCX 解析、向量检索、具体 LLM SDK 和多 Agent 编排。这些能力会通过适配器逐步加入。

## 架构

```text
CLI / future API / MCP
          |
    InterviewService              应用编排
      /          \
ResumeAnalyzer  QuestionGenerator  端口（抽象接口）
      \          /
 Heuristic adapters               当前离线实现
          |
      Domain models               稳定输入输出契约
```

核心模块：

- `domain`：简历画像、问题、概率等业务模型，不依赖外部服务。
- `ports`：分析器和生成器协议，是 LLM、本地模型和 Agent Framework 的接入点。
- `application`：串联分析、生成、排序和数量限制。
- `adapters`：当前提供确定性的规则实现；后续增加 OpenAI、Ollama、MCP 等适配器。
- `cli`：最小可用入口。

## 目录

```text
.
├── agents/openai.yaml
├── references/
│   └── output-schema.md
├── src/resume_interview/
│   ├── adapters/heuristic.py
│   ├── application/service.py
│   ├── domain/models.py
│   ├── cli.py
│   ├── ports.py
│   └── settings.py
├── tests/
├── .env.example
├── .gitignore
├── pyproject.toml
└── SKILL.md
```

## 快速开始

需要 Python 3.11+。

```bash
python -m pip install -e ".[dev]"
resume-interview examples/resume.md --limit 8
pytest
```

也可以直接传入标准输入：

```bash
printf '负责 React 管理后台性能优化，首屏耗时降低 35%%' |
  resume-interview - --format json
```

输出格式支持 `json` 和便于阅读的 `markdown`。

## 安装到 Coding Agent

本仓库遵循开放的 Agent Skills 格式。安装后，Coding Agent 会按需读取 `SKILL.md`
和 `references/`；Python CLI 是可选的，不是 Skill 生效的前置条件。

### 从 GitHub 一键安装

仓库发布后，可使用通用 Skills CLI：

```bash
npx skills add <github-owner>/resume-interview-skill
```

或者克隆仓库后使用内置安装器：

```bash
python3 tools/install_skill.py --agent claude --scope user
python3 tools/install_skill.py --agent codex --scope user
python3 tools/install_skill.py --agent all --scope project --project-dir /path/to/project
```

| Agent | 用户级目录 | 项目级目录 |
| --- | --- | --- |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Codex | `~/.codex/skills/` | `.codex/skills/` |
| Cursor | `~/.cursor/skills/` | `.cursor/skills/` |
| Gemini CLI | `~/.gemini/skills/` | `.gemini/skills/` |
| GitHub Copilot | `~/.copilot/skills/` | `.github/skills/` |
| Windsurf | `~/.codeium/windsurf/skills/` | `.windsurf/skills/` |
| OpenCode | `~/.config/opencode/skills/` | `.opencode/skills/` |

安装器只复制 Agent 执行所需的 `SKILL.md`、`references/` 和 `agents/`，不会复制开发源码，
也不会在未指定 `--force` 时覆盖已有安装。

### 下载 ZIP

```bash
python3 tools/package_skill.py
```

产物位于 `dist/resume-interview-skill.zip`。解压后把其中的
`resume-interview-skill/` 复制到对应 Agent 的 skills 目录即可。推送 `v0.1.0`
形式的 Git tag 后，GitHub Actions 会自动创建 Release 并附加该 ZIP。

## 配置

复制 `.env.example` 为 `.env` 后按需配置。MVP 不会读取或要求 API Key；这些变量先作为后续适配器的统一约定。

## 设计原则

1. 领域模型稳定，模型供应商可替换。
2. 生成结论必须能追溯到简历证据，证据不足时用澄清型问题。
3. “出现概率”是排序启发，不冒充统计学预测。
4. 回答思路提供结构和证据提示，不替候选人编造经历。
5. 所有外部模型输出在进入领域层前必须校验。

## 迭代计划

- Phase 2：增加 PDF/DOCX 解析、中文分词、项目边界识别和技术实体归一化。
- Phase 3：实现统一 `LLMClient` 适配器、结构化输出重试、Prompt 版本管理和离线评测集。
- Phase 4：增加岗位 JD 对齐、多轮追问状态、难度分级和面试报告。
- Phase 5：暴露 FastAPI、MCP Server，并接入可选 Agent Framework。

## 当前限制

启发式适配器只用于打通端到端流程，其概率是基于证据强度的等级映射，不代表真实面试数据。建议在接入 LLM 前先用脱敏简历建立评测样本。

仓库尚未发布到 GitHub 或 Skill Registry 前，其他用户无法通过仓库名远程下载；但可以使用
Release ZIP、Git clone 或内置安装器进行本地安装。
