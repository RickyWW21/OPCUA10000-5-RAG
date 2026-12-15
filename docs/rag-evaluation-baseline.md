# Part 5 FTS5 检索验收

在仓库根目录使用项目虚拟环境。执行 python tools/verify.py --evaluation 对比 evaluations/part5-fts.json。只看当前结果可用 python tools/evaluate_retrieval.py --top-k 3。

比较要求测试集、规范 manifest 中的 SHA256 和检索配置一致。退出码 0 表示通过，1 表示运行失败或不可比，2 表示正向题至少一项指标下降。comparison.gains 和 losses 按题列出 Hit@1、Hit@3、Recall@1、Recall@3、MRR 的变化。诊断题的非空召回不代表最终答案正确，需另查问答行为。

历史 FTS 和 hybrid 文件仅用于复盘。更新基线前保留原结果，检查逐题变化和证据，确认后再将新评测 JSON 保存为 UTF-8。不得以更新基线掩盖退化。
