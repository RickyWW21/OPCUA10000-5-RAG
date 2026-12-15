# OPC UA 多 Part 统一数据库规划

当前可验证的问答范围为 Part 5。以下为目标设计，目录、节点及导入状态均为规划。

## 目标

将 OPC UA Parts 1–14 放入同一知识图谱。每个 Part 作为一级 `Part:<n>` 节点；规范中的对象、变量、事件、数据类型、引用类型和方法继续使用现有 `Kind:Name` 主键。

## 共享记录

- `kb/part_catalog.jsonl`：Part 元数据、状态、依赖和跨 Part 锚点。
- `kb/entities.jsonl`：规范实体及 Part 节点。
- `kb/relationships.jsonl`：原有模型关系，加上 `DEPENDS_ON` 和 `CROSS_PART_LINK`。
- `indexes/fts.sqlite`：统一全文检索。

计划先在独立目录构建各 Part 并核验来源，再验证合并后的实体冲突、引用和检索。目录中应将已核验的 Part 5 标为 ingested，其余部分逐项核验后再从 planned 转为 ingested。不要用单 Part 重建命令覆盖当前知识库。

## 连接规则

1. Part 之间通过 `DEPENDS_ON` 表达规范依赖。
2. Part 与已有实体通过 `CROSS_PART_LINK` 表达概念锚点；导入对应 Part 后，锚点可升级为实体间的 `USES_DATATYPE`、`HAS_TYPE_DEFINITION` 或服务关系。
3. 所有实体 ID 保持全局唯一，跨 Part 不复制节点。
