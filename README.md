# Workflow Goal Mode

[中文](README.md) | [English](README_EN.md)

一个 Codex skill，用浏览器工作流把项目执行逻辑先画清楚，再让 AI 审查漏洞，最后按确认后的流程进入目标模式执行。

![Workflow Goal Mode overview](docs/images/workflow-loop.svg)

## 简短介绍

`workflow-goal-mode` 是一个面向 Codex 的工作流规划 skill。它会先生成一个本地浏览器工作流编辑器，让用户自由创建节点、改节点名称、添加分支连接、填写输入输出和验收标准；随后 AI 会审查整个 workflow 是否存在结构漏洞、分支歧义、缺失依赖或高风险操作。确认没有 blocker 后，Codex 再把这套流程转换成目标模式执行计划，按用户确认的逻辑推进项目。

## 它解决什么问题

很多复杂任务不是“直接开始干”最难，而是开始之前的执行逻辑没有对齐：

- 哪一步是入口？
- 哪些步骤需要用户手动决策？
- 分支条件是否清楚？
- 有没有缺少验收标准的节点？
- AI 是否会在错误路径上一路执行下去？

`workflow-goal-mode` 把这些问题前置到一个可编辑的浏览器工作流里。用户可以自定义节点名称、节点说明、输入输出、验收标准和任意分支连接；AI 再根据 workflow JSON 做结构审查和风险审查，确认整体 OK 后再开始目标模式工作。

## 功能亮点

- 浏览器可视化编辑：节点、连线、分支标签、输入输出、验收标准都可以改。
- 自包含 HTML：不需要前端依赖，生成后直接打开 `workflow-editor.html`。
- JSON 工作流契约：用户编辑结果可以导出成标准 JSON，方便 AI 审查和复用。
- AI 审查清单：检查入口、出口、孤岛节点、循环、分支歧义、高风险步骤和验收标准。
- 目标模式衔接：审查通过后，Codex 可以把 workflow 转成 goal objective 和 milestones。

## 编辑器预览

![Workflow editor preview](docs/images/editor-preview.svg)

## 安装

把整个仓库复制到 Codex skills 目录：

```bash
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
git clone https://github.com/Syking-of-Sky/workflow-goal-mode.git \
  "${CODEX_HOME:-$HOME/.codex}/skills/workflow-goal-mode"
```

然后重启 Codex，让新 skill 被加载。

## 使用方式

在 Codex 里直接说：

```text
使用 $workflow-goal-mode 帮我把这个项目变成可编辑工作流并进入目标模式
```

Codex 会先运行脚本生成一个工作流编辑区：

```bash
python3 scripts/create_workflow_editor.py --output work/workflow-plan --title "My project workflow"
```

生成文件：

- `workflow-editor.html`：浏览器工作流编辑器。
- `workflow.json`：初始工作流 JSON。
- `workflow-instructions.md`：给用户的编辑说明。

用户在浏览器里编辑完成后，导出 JSON 给 Codex。Codex 会根据 [review-checklist.md](references/review-checklist.md) 做审查，指出 blocker、歧义和优化建议。没有 blocker 后，再按确认后的 workflow 进入执行。

## 工作流循环

1. AI 生成初始 workflow。
2. 用户在浏览器里调整节点和分支。
3. AI 审查 workflow 是否可安全执行。
4. 有问题就回到编辑；没问题就转换成目标模式。
5. AI 按节点推进，遇到 decision/manual/review 节点时做分支判断、等待用户或验证验收标准。

## Workflow JSON

最小结构如下：

```json
{
  "version": 1,
  "title": "Project workflow",
  "entryNodeId": "node-1",
  "nodes": [
    {
      "id": "node-1",
      "name": "Clarify outcome",
      "type": "start",
      "description": "State the final outcome and constraints.",
      "inputs": [],
      "outputs": ["Confirmed objective"],
      "acceptance": ["The objective is specific enough to execute"],
      "owner": "user+ai"
    }
  ],
  "edges": [
    {
      "from": "node-1",
      "to": "node-2",
      "label": "objective clear"
    }
  ]
}
```

更完整的说明见 [Workflow JSON Contract](docs/workflow-json.md)。

## 仓库结构

```text
workflow-goal-mode/
├── SKILL.md
├── agents/openai.yaml
├── assets/workflow-editor.html
├── references/review-checklist.md
├── scripts/create_workflow_editor.py
├── docs/
├── examples/
├── README_EN.md
└── README.md
```

## 适合的场景

- 多步骤代码改造前，先把执行路径画清楚。
- 部署、迁移、自动化任务，需要提前标出人工确认点。
- 内容生产、修图 Agent、数据处理 pipeline，需要用户参与修改流程。
- 任何“AI 不应该马上开干，而应该先审查计划逻辑”的任务。

## License

MIT
