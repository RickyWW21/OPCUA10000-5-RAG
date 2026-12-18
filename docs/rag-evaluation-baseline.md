# Part 5 FTS5 检索验收

在仓库根目录使用项目虚拟环境。执行 python tools/verify.py --evaluation 对比 evaluations/part5-fts.json。只看当前结果可用 python tools/evaluate_retrieval.py --top-k 3。

比较要求测试集、规范 manifest 中的 SHA256 和检索配置一致。退出码 0 表示通过，1 表示运行失败或不可比，2 表示正向题至少一项指标下降。comparison.gains 和 losses 按题列出 Hit@1、Hit@3、Recall@1、Recall@3、MRR 的变化。诊断题的非空召回不代表最终答案正确，需另查问答行为。

更新基线前保留原结果，检查逐题变化和证据，确认后再将新评测 JSON 保存为 UTF-8。不得以更新基线掩盖退化。


## 扩展评测

`python tools/verify.py --evaluation` 先检查原 21 题（`evaluations/part5-fts.json`），再以 `tests/fixtures/part5_100.json` 检查包含原题的 100 题（`evaluations/part5-100.json`）。两者均采用 Part 5 1.05.06 和 FTS5。单独运行扩展评测可执行：

```powershell
python tools/evaluate_retrieval.py --fixture tests/fixtures/part5_100.json --baseline evaluations/part5-100.json --audit-answers
```

83 道正向题按证据 ID 计算指标。10 道范围外、5 道上下文不足、2 道缺少对照版本的问题单独检验响应状态。范围和指代判断使用有限规则，无法覆盖任意自然语言问题。

离线问答核验使用默认 32000 字符预算，逐题要求所有预期证据均被引用，并核对引用标签、原文行范围、规范版本及文件 SHA256。在线模型默认仍使用 12000 字符。离线通过只说明固定样本的检索、证据和状态符合预期，不能证明模型生成的结论正确。新增题集参与过本次检索优化，需要另外留出未参与调优的新题来评估泛化能力。
