---
name: workflow-goal-mode
description: Create an editable browser workflow for a project, let the user define nodes, branches, dependencies, and success criteria, then review the workflow for logic gaps before converting it into goal-mode execution. Use when the user wants to design project run logic visually, says they want workflow nodes or arbitrary branching, asks the AI to audit a project process before execution, or wants Codex to start target/goal-mode work from a confirmed workflow.
---

# Workflow Goal Mode

## Overview

Use this skill to turn fuzzy project execution logic into a visible, editable workflow before doing the work. The workflow is the contract: Codex drafts it, the user edits it in a browser, Codex reviews it for gaps, and only then execution begins.

## Workflow

1. Clarify the target only enough to create a useful first workflow draft.
2. Create a workflow workspace with `scripts/create_workflow_editor.py`.
3. Give the user the generated HTML editor path and ask them to edit nodes, branches, connections, and acceptance criteria.
4. Read the exported workflow JSON when the user is done.
5. Review the workflow using `references/review-checklist.md`.
6. If review finds blockers, present the blockers and suggested repairs; wait for the user to revise or approve AI-assisted edits.
7. If review passes, summarize the confirmed workflow and ask for permission to start goal-mode execution.
8. Start goal mode when the `create_goal` tool is available; otherwise run a visible execution plan that follows the workflow.

## Create The Editor

Run the script from this skill directory:

```bash
python3 scripts/create_workflow_editor.py --output <workspace-dir> --title "<project title>"
```

The script creates:

- `workflow-editor.html`: browser editor for nodes, edges, branch labels, and JSON import/export.
- `workflow.json`: seed workflow JSON.
- `workflow-instructions.md`: short handoff instructions for the user.

Prefer creating the workspace under the current project, such as `work/workflow-plan` or another temporary planning directory. If the user needs the workflow as a deliverable, create it in the requested output directory.

## Workflow JSON Contract

The exported JSON should follow this shape:

```json
{
  "version": 1,
  "title": "Project workflow",
  "entryNodeId": "node-1",
  "nodes": [
    {
      "id": "node-1",
      "name": "Understand goal",
      "type": "task",
      "description": "Define the desired outcome and constraints.",
      "inputs": [],
      "outputs": ["Confirmed objective"],
      "acceptance": ["Objective is concrete enough to execute"],
      "owner": "ai"
    }
  ],
  "edges": [
    {
      "from": "node-1",
      "to": "node-2",
      "label": "ready"
    }
  ]
}
```

Allowed node types are `start`, `task`, `decision`, `review`, `manual`, `terminal`, and `done`. Treat unknown node types as `task` during review, but suggest normalizing them.

## Review Rules

Load `references/review-checklist.md` before reviewing a workflow. Report findings in this order:

1. Blockers that prevent safe execution.
2. Ambiguities that could cause wrong work.
3. Efficiency or maintainability suggestions.
4. Optional improvements.

For each issue, include the affected node or edge, why it matters, and one concrete repair. Do not start execution while blockers remain unless the user explicitly accepts the risk.

## Goal-Mode Execution

After the user approves the reviewed workflow:

1. Convert the workflow into a concise goal objective and milestones.
2. If `create_goal` is available, create a goal whose objective names the workflow and desired final outcome.
3. Use `update_plan` when available to mirror active workflow nodes and statuses.
4. Execute node by node from `entryNodeId`.
5. At decision nodes, evaluate the branch condition against current evidence; if evidence is missing, gather it before choosing a branch.
6. At manual nodes, pause for the specific user action required.
7. At review nodes, verify the node acceptance criteria before continuing.
8. Mark the goal complete only when the terminal/done node acceptance criteria are satisfied.

Keep the workflow visible in status updates. Name the current node, what evidence was gathered, and why the next branch was chosen.
