# Workflow Goal Mode

[Chinese](README.md) | [English](README_EN.md)

A Codex skill that turns project execution logic into an editable browser workflow, asks AI to review the workflow for gaps, and then executes the confirmed process in goal mode.

![Workflow Goal Mode overview](docs/images/workflow-loop-en.svg)

## Short Introduction

`workflow-goal-mode` is a workflow planning skill for Codex. It first creates a local browser editor where users can freely define nodes, rename steps, connect branches, and describe inputs, outputs, and acceptance criteria. Codex then reviews the exported workflow JSON for structural gaps, ambiguous branches, missing dependencies, unsafe assumptions, and high-risk operations. Once blockers are resolved, Codex converts the confirmed workflow into a goal-mode execution plan and works through the project according to the user-approved logic.

## What Problem It Solves

For complex tasks, the hardest part is often not the execution itself. The real risk is starting before the project logic is aligned:

- Where does the workflow begin?
- Which steps require manual user decisions?
- Are branch conditions clear enough to choose safely?
- Do all important steps have acceptance criteria?
- Could AI keep working down the wrong path without noticing?

`workflow-goal-mode` moves these questions into an editable browser workflow before execution starts. Users can customize node names, descriptions, inputs, outputs, acceptance criteria, and arbitrary branching connections. Codex then reviews the workflow JSON for structure and risk before beginning goal-mode work.

## Highlights

- Visual browser editing: change nodes, edges, branch labels, inputs, outputs, and acceptance criteria.
- Self-contained HTML: no frontend build step or dependency install required.
- Workflow JSON contract: export a reusable JSON workflow that Codex can review and execute.
- AI review checklist: catches missing entry points, dead ends, orphan nodes, loops, ambiguous branches, high-risk actions, and weak acceptance criteria.
- Goal-mode bridge: after review passes, Codex can convert the workflow into a goal objective and milestones.

## Editor Preview

![Workflow editor preview](docs/images/editor-preview-en.svg)

## Installation

Clone this repository into your Codex skills directory:

```bash
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
git clone https://github.com/Syking-of-Sky/workflow-goal-mode.git \
  "${CODEX_HOME:-$HOME/.codex}/skills/workflow-goal-mode"
```

Restart Codex so it can load the new skill.

## Usage

In Codex, say:

```text
Use $workflow-goal-mode to turn this project into an editable workflow and then enter goal mode.
```

Codex will generate a workflow workspace:

```bash
python3 scripts/create_workflow_editor.py --output work/workflow-plan --title "My project workflow"
```

Generated files:

- `workflow-editor.html`: browser workflow editor.
- `workflow.json`: initial workflow JSON.
- `workflow-instructions.md`: short editing instructions for the user.

After editing in the browser, export the JSON and give it back to Codex. Codex reviews it with [review-checklist.md](references/review-checklist.md), reports blockers or ambiguities, and starts execution only after the workflow is confirmed.

## Workflow Loop

1. AI drafts the initial workflow.
2. The user edits nodes and branches in the browser.
3. AI reviews whether the workflow can be executed safely.
4. If blockers remain, the workflow returns to editing; otherwise it becomes a goal-mode plan.
5. AI advances node by node, evaluating decision nodes, pausing at manual nodes, and verifying review nodes.

## Workflow JSON

Minimal shape:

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

See [Workflow JSON Contract](docs/workflow-json.md) for the full schema notes.

## Repository Structure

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

## Good Use Cases

- Code changes where the execution path should be reviewed before implementation.
- Deployments, migrations, or automation tasks that require manual approval points.
- Content production, retouching agents, and data pipelines where users want to edit the process.
- Any task where AI should inspect the plan logic before it starts doing the work.

## License

MIT
