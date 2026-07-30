<div align="center">

<br />

# resume-interview-skill

<img src="assets/hero.png" alt="resume-interview-skill：从简历证据到个性化技术面试问题" width="100%" />

<h3>让每一道面试题，都能追溯到你的真实经历。</h3>

[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-Compatible-22c55e)](https://agentskills.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-f43f5e.svg)](LICENSE)
![Pure Skill](https://img.shields.io/badge/Runtime-Pure%20Skill-6366f1)
![No API Key](https://img.shields.io/badge/API%20Key-Not%20Required-0ea5e9)
![No Python](https://img.shields.io/badge/Python-Not%20Required-f59e0b)

**面向 Coding Agent 的简历与本地项目驱动型技术面试准备 Skill**

[核心能力](#核心能力) · [怎么使用](#怎么使用) · [工作原理](#工作原理) · [安装](#安装) · [项目结构](#项目结构)

[English](README.md) · **简体中文**

</div>

---

## 为什么需要它

普通题库只会问“React 的原理是什么”，真实面试却会顺着简历继续追问：

> 你为什么在这个项目里选择 React？替代方案是什么？  
> 首屏从 4.2 秒降到 2.1 秒，指标如何定义，又如何证明是你的方案带来的？

`resume-interview-skill` 会从简历以及当前项目中的代码、文档、配置和测试提取证据，再生成更接近真实面试现场的问题与参考回答。默认不会替你编造经历；当你明确允许实习经历进行适度包装时，它会把未验证内容单独标记，避免和真实项目事实混在一起。

---

## 核心能力

| 模式 | 它会做什么 | 适合什么时候使用 |
| --- | --- | --- |
| **准备计划** | 按证据强度和岗位相关性排列最值得准备的问题 | 面试前集中准备 |
| **项目问答** | 阅读当前仓库，生成项目专属问题和可口述的参考回答 | 在项目目录中使用 Codex 准备项目深挖 |
| **JD 对齐** | 区分已匹配、部分匹配和简历中缺少证据的岗位要求 | 投递或面试前查缺补漏 |
| **模拟面试** | 一次只问一个问题，根据回答进行真实追问 | 练习临场表达和技术深挖 |
| **回答复盘** | 评价背景、个人贡献、技术深度、权衡、证据和反思 | 找出回答中最容易被追穿的地方 |

每道问题都可以包含：

- 对应的简历证据
- 准备优先级
- 面试官的考察点
- 推荐回答结构
- 基于项目证据的参考回答
- 缺失信息和经授权的实习演练细节
- 可能继续追问的问题

问题与回答默认使用固定结构：题目信息区之后依次输出“一句话总结、核心要点、
实现或执行过程、面试完整答案”。完整口述内容只在“面试完整答案”中展开，避免
同一观点反复解释。

> 优先级用于安排准备顺序，不代表经过统计校准的真实出现概率。

---

## 怎么使用

安装完成后，把简历交给宿主 Agent，并说明目标岗位即可：

```text
使用 $resume-interview-skill 分析我的简历，目标岗位是高级前端工程师，
生成最值得准备的 10 个问题。
```

也可以直接在本地项目目录中运行 Codex：

```text
使用 $resume-interview-skill 分析当前项目，
生成最可能被问到的 10 道项目面试题，并给出可口述的参考回答。
```

如果希望对实习经历进行有限度的模拟包装，请明确说明范围：

```text
分析当前项目和我的简历，生成面试问题与回答。
实习经历允许补充少量合理的演练细节，但必须单独标注；
不要虚构公司、精确指标、线上事故或无法由代码支持的个人贡献。
```

也可以同时提供岗位 JD：

```text
使用 $resume-interview-skill 对比 resume.pdf 和 jd.md，
先分析岗位匹配情况，再生成面试准备计划。
```

准备好后直接开始模拟：

```text
现在开始模拟面试。每次只问一个问题，
在我回答前不要展示答案或回答思路。
```

回答结束后继续复盘：

```text
评价我刚才的回答。指出哪些内容有证据，
哪些地方仍然模糊，并给出更好的回答结构。
```

### 简历文件

Skill 使用宿主 Agent 已有的文件读取能力，可以分析宿主能够访问的 PDF、DOCX、Markdown 或纯文本简历。文件解析能力取决于宿主环境；扫描件、加密文件或复杂双栏 PDF 可能需要 OCR 或文本版本。

---

## 工作原理

```text
简历 + 当前项目 + 可选岗位 JD
        ↓
提取代码、架构、职责、技术、指标与模糊描述
        ↓
建立岗位要求与简历证据之间的映射
        ↓
按个人贡献、技术深度、权衡、故障与业务影响生成问题
        ↓
准备计划 / 项目问答 / 模拟面试 / 回答复盘
```

这个 Skill 坚持三条原则：

1. **证据优先**：重要问题必须能够追溯到简历、项目仓库或 JD。
2. **事实分层**：区分已验证事实、合理推断、经授权的演练细节和缺失信息。
3. **回答可追问**：生成可口述的第一人称参考回答，但不虚构精确指标、公司事实或核心贡献。

---

## 纯 Agent Skill

本项目直接使用 Codex、Claude Code、Cursor 等宿主 Agent 的模型能力，因此不需要：

- Python 或本地 CLI
- OpenAI API Key
- `.env` 配置
- 本地服务器
- 再调用一个外部 LLM

核心产品是 [`SKILL.md`](SKILL.md) 中的工作流，以及 [`references/`](references/) 中按需加载的面试方法论。

---

## 安装

### 一行命令

```bash
npx skills add ztygod/resume-interview-skill
```

### 手动安装

克隆或下载仓库，将以下内容复制到宿主 Agent 的 Skill 目录：

```text
resume-interview-skill/
├── SKILL.md
├── agents/
└── references/
```

安装后建议创建一个新任务，并使用 `$resume-interview-skill` 显式调用一次，确认宿主已经发现 Skill。

---

## 开源许可证

本项目基于 [MIT License](LICENSE) 开源。

---

## 项目结构

```text
resume-interview-skill/
├── SKILL.md                         # 核心触发条件、工作流与行为约束
├── agents/
│   └── openai.yaml                 # Skill 名称、简介和默认提示词
├── references/
│   ├── interview-methodology.md    # 证据提取、问题覆盖和排序方法
│   ├── project-analysis.md         # 本地仓库检查和项目证据分级
│   ├── answer-generation.md        # 参考回答与受控演练细节规则
│   ├── answer-format.md            # 固定题目与四段回答格式
│   ├── evaluation-rubric.md        # 模拟面试与回答评价标准
│   ├── output-schema.md            # 结构化输出协议
│   └── examples.md                 # 典型交互模式
├── assets/
│   └── hero.png                    # README 视觉横幅
├── LICENSE                         # MIT 开源许可证
└── dist/
    └── resume-interview-skill.zip  # 可分发的纯 Skill 安装包
```

---

<div align="center">

**把简历上的一句话，准备成经得住连续追问的完整回答。**

如果这个 Skill 对你有帮助，欢迎点一个 ⭐。

</div>
