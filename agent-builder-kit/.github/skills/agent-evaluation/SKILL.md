---
name: agent-evaluation
description: Evaluate agent correctness and quality with deterministic tests, mocked tools, live model runs and version-bound regression evidence.
---

# Agent evaluation

使用 [评测计划](../../../.agent-builder/templates/evaluation-plan.md) 定义样本和指标，再执行测试。读取 [任务协议](../../../.agent-builder/templates/task-protocol.md) 绑定当前代码证据。

1. 将每个验收条目对应到测试层：确定性单测、模拟工具集成、真实模型评测、人工观察。模拟成功不能满足 required_kind=live。
2. 样本覆盖正常请求、边界、拒绝、工具超时/无效输出/重复调用、恢复，以及适用的提示注入和跨租户泄漏。检查工具选择、参数、最终任务结果、停止条件、权限与预算，不能只看回答文字相似度。
3. 质量评测固定数据集版本、模型/参数、评测规则和样本量；记录重复运行差异，避免用少量固定样例证明总体质量。参考答案和人工标注优先，模型评委需校准且不能自己给自己宣布通过。
4. 迭代任务记录改动前后结果；相同失败分为既有缺陷或新增回归。模型变更和数据漂移单独解释，不能把它们混入纯代码收益。
5. 运行前 snapshot 当前相关业务文件（包含提示词、配置、测试）；保存实际命令输出与退出码，再 record。不得先改代码再把旧输出登记为新结果。snapshot 只绑定显式列举文件，人工检查相关依赖是否遗漏。
6. 失败输出同样保留；缺凭证标为未运行，继续离线检查。若真实验证是必需验收，任务留在 EVALUATE/WAITING_INPUT，不能宣布完成。

报告任务成功率、关键切片、延迟、token/调用量和成本中本轮实际测到的项目。代码/提示/模型配置/需求变化后重新验证受影响条目。结构校验不验证输出真实性，也不替代阅读测试内容。
