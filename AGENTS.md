# OPC UA Part 5 开发约定

- 仅在本仓库工作。Plan 是独立学习项目，不作为知识库输入。
- 以 source 中规范原文及其 manifest 为依据。问答使用 Part 5 FTS5，Wiki 只作静态参考。多 Part 设计见 docs/multi-part-database-plan.md。
- 修改检索或公共接口后运行 python tools/verify.py --quick。交付前运行 --full。Web 改动另按 README 构建和检查。
- 逐题检查新增和丢失的证据。核验来源、版本、引用及内容哈希。不得为通过检查直接重写基线或弱化预期。
- 新增真实失败用例时同步审查测试集和基线。更改 CLI 参数时同步更新 README 与 docs/rag-evaluation-baseline.md。
