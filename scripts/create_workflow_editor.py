#!/usr/bin/env python3
"""Create a browser-based workflow editor workspace."""

from __future__ import annotations

import argparse
import json
import shutil
from pathlib import Path


SEED_WORKFLOW = {
    "version": 1,
    "title": "Project workflow",
    "entryNodeId": "node-1",
    "nodes": [
        {
            "id": "node-1",
            "name": "Clarify outcome",
            "type": "start",
            "description": "State the final outcome, constraints, and known inputs.",
            "inputs": [],
            "outputs": ["Confirmed objective"],
            "acceptance": ["The objective is specific enough to execute"],
            "owner": "user+ai",
            "x": 80,
            "y": 90,
        },
        {
            "id": "node-2",
            "name": "Draft execution path",
            "type": "task",
            "description": "Break the objective into concrete project steps.",
            "inputs": ["Confirmed objective"],
            "outputs": ["First workflow draft"],
            "acceptance": ["Each step has a clear output"],
            "owner": "ai",
            "x": 400,
            "y": 90,
        },
        {
            "id": "node-3",
            "name": "Review workflow",
            "type": "review",
            "description": "Check for missing dependencies, unclear branches, and unsafe assumptions.",
            "inputs": ["First workflow draft"],
            "outputs": ["Approved workflow or repair list"],
            "acceptance": ["No execution blockers remain"],
            "owner": "ai",
            "x": 720,
            "y": 90,
        },
    ],
    "edges": [
        {"from": "node-1", "to": "node-2", "label": "objective clear"},
        {"from": "node-2", "to": "node-3", "label": "draft ready"},
    ],
}


def main() -> None:
    parser = argparse.ArgumentParser(description="Create a workflow editor workspace.")
    parser.add_argument("--output", required=True, help="Directory to create or update.")
    parser.add_argument("--title", default="Project workflow", help="Workflow title.")
    args = parser.parse_args()

    script_dir = Path(__file__).resolve().parent
    skill_dir = script_dir.parent
    template_path = skill_dir / "assets" / "workflow-editor.html"
    output_dir = Path(args.output).expanduser().resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    workflow = dict(SEED_WORKFLOW)
    workflow["title"] = args.title

    shutil.copyfile(template_path, output_dir / "workflow-editor.html")
    (output_dir / "workflow.json").write_text(
        json.dumps(workflow, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    (output_dir / "workflow-instructions.md").write_text(
        f"""# {args.title}

Open `workflow-editor.html` in a browser, use `Import JSON` to load `workflow.json`,
then edit nodes and connections until the project logic matches the desired run.

When finished, use `Download JSON` and give the exported workflow to Codex for review.
""",
        encoding="utf-8",
    )

    print(output_dir)


if __name__ == "__main__":
    main()
