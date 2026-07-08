# Workflow Review Checklist

Use this checklist before converting an edited workflow into goal-mode execution.

## Structural Checks

- Confirm `entryNodeId` exists and points to one node.
- Confirm every edge references existing `from` and `to` node IDs.
- Confirm all reachable execution paths can eventually reach a `terminal` or `done` node.
- Flag orphan nodes unless they are explicitly marked as optional backlog.
- Flag cycles that do not include a clear exit condition or review checkpoint.
- Flag duplicate node IDs, empty node names, and unknown node types.

## Node Quality Checks

- Each task node should have a concrete output.
- Each review node should have acceptance criteria that can be verified.
- Each decision node should have outgoing edges with mutually understandable labels.
- Each manual node should state exactly what the user must provide or do.
- Each terminal/done node should state the final deliverable or completed state.
- Inputs should either come from a previous node output, the user, the repo, or an external system named in the node.

## Branching Checks

- Decision branches should be exclusive enough that Codex can pick one from evidence.
- Branch labels like `yes`, `no`, or `next` are acceptable only when the decision question is explicit in the node.
- Error, fallback, retry, or blocked paths should exist for risky external operations.
- Branches that skip validation should be flagged unless the user explicitly wants speed over safety.

## Execution Risk Checks

- Flag destructive actions, production deploys, account changes, billing changes, or data deletion as high-risk manual approval points.
- Flag workflows that require credentials or secrets without explaining where they come from.
- Flag steps that depend on current internet facts, live APIs, or external dashboards and require verification.
- Flag workflows that hide important user decisions inside AI-only nodes.

## Output Format

Return review findings as:

```text
Blockers
- [node or edge] Issue. Why it matters. Repair suggestion.

Ambiguities
- [node or edge] Issue. Why it matters. Repair suggestion.

Suggestions
- [node or edge] Improvement. Benefit. Suggested change.

Pass Criteria
- What must be true before goal-mode execution starts.
```

If there are no blockers, say so explicitly and list the remaining assumptions.
