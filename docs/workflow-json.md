# Workflow JSON Contract

`workflow-goal-mode` 用一个简单 JSON 描述项目执行流程。浏览器编辑器负责生成和修改它，Codex 负责审查并按它执行。

## Top-level Fields

- `version`: JSON contract version. 当前为 `1`。
- `title`: 工作流标题。
- `entryNodeId`: 入口节点 ID。
- `nodes`: 节点列表。
- `edges`: 节点之间的有向连接。

## Node Fields

- `id`: 节点唯一 ID，例如 `node-1`。
- `name`: 节点名称，应该是用户能理解的动作或检查点。
- `type`: 节点类型。
- `description`: 节点要做什么。
- `inputs`: 这个节点需要什么输入。
- `outputs`: 这个节点完成后产出什么。
- `acceptance`: 验收标准。
- `owner`: 执行责任方，例如 `ai`、`user`、`user+ai`。
- `x` / `y`: 编辑器里的节点位置。

## Node Types

- `start`: 入口节点。
- `task`: 普通执行节点。
- `decision`: 分支判断节点。
- `review`: 审查或验收节点。
- `manual`: 需要用户手动操作或确认的节点。
- `terminal`: 结束节点。
- `done`: 完成节点。

## Edge Fields

- `from`: 起点节点 ID。
- `to`: 终点节点 ID。
- `label`: 分支或连接说明，例如 `ready`、`approved`、`needs changes`。

## Review Expectations

Codex 在执行前应该检查：

- `entryNodeId` 是否存在。
- 所有 edge 是否引用存在的节点。
- 是否存在无法到达的孤岛节点。
- 所有执行路径是否能到达终点。
- decision 节点是否有清楚的分支条件。
- manual 节点是否说明用户必须提供什么。
- review 节点是否有可验证的验收标准。
- 高风险步骤是否需要用户确认。
