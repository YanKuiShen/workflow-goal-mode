# Quickstart

## 1. Install

```bash
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
git clone https://github.com/Syking-of-Sky/workflow-goal-mode.git \
  "${CODEX_HOME:-$HOME/.codex}/skills/workflow-goal-mode"
```

Restart Codex after installation.

## 2. Invoke

```text
使用 $workflow-goal-mode 帮我规划这个项目
```

## 3. Generate Editor

Codex will run:

```bash
python3 scripts/create_workflow_editor.py --output work/workflow-plan --title "Project workflow"
```

## 4. Edit Workflow

Open `workflow-editor.html`, edit the nodes and edges, then export `workflow.json`.

## 5. Review And Execute

Give the exported JSON back to Codex. Codex reviews it with `references/review-checklist.md`. After blockers are resolved, Codex converts the workflow into goal-mode execution.
