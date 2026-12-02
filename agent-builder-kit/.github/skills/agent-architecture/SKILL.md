---
name: agent-architecture
description: Select and validate AI agent architectures and pattern combinations against a minimal baseline and measurable constraints.
---

# Agent architecture

先读 [模式索引](../../../.agent-builder/knowledge/pattern-index.md)，只加载与症状有关的类别，再读 [组合选型](../../../.agent-builder/knowledge/composition.md)。

1. 定义这次决策及最小可行基线：固定流程/单次模型调用/单 Agent 哪个足够？已有工程把当前实现作为基线。
2. 将失败诊断绑定样本和指标；尚未运行时明确标为假设。不要根据业务名直接宣称某模式有效。
3. 只提出少量有差异的候选，写明输入形态、依赖关系、并行独立性、工具权限、状态/记忆归属、预算和停止条件。简单流水线可直接编排，确需图状态恢复才考虑图框架。
4. 用 [architecture 模板](../../../.agent-builder/templates/architecture.md) 定义每个接缝的生产者、消费者、类型、版本、唯一写入者、可变性和验收条件，避免共享字典互相覆盖。
5. 用同一代表性负载比较基线和候选；复杂组合按需要做消融，证明新增机制解决了什么。未运行的结论标为 proposed，不承诺生产效果。
6. 记录采用/拒绝理由和重开条件，例如规模、依赖、模型、数据或风险边界变化。

不把原仓库示例中的模型名、价格、比例和阈值视为当前事实或通用默认值。
