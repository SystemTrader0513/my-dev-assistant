---
name: agent-debugging
description: Reproduce and diagnose failing agent behavior, apply bounded fixes and retain verified lessons for later iterations.
---

# Agent debugging

先读失败输出、任务基线和本轮变更，再改代码。

1. 保存请求、模型/参数、相关 trace、工具输入输出、状态版本与外部结果；脱敏。区分确定性程序错误、工具/环境故障和模型质量波动。
2. 做最小复现，比较可用的正常案例。沿调用边界定位首个偏离契约的节点，提出可证伪假设和下一项检查；不要连续改多个无关部件。
3. 用失败案例锁定修复目标，做最小补丁并运行相关回归。不得削弱测试或取消审批来制造通过。涉及状态迁移/写入时检查部分完成、重复提交和恢复。
4. 为每次尝试记下假设、证据、补丁、结果和排除原因。同一失败三次无新证据修复后停止，报告需要的输入/权限或下一实验；有新证据可继续。回退仅针对自己本轮的修改，保留他人工作。
5. 在 journal 记录可检索的失败签名、触发条件、根因、验证和适用范围；未证实猜测不能晋升为通用规则。

按需读 [失败与记忆](../../../.agent-builder/knowledge/patterns/memory.md) 和 [反思](../../../.agent-builder/knowledge/patterns/reflection.md)。修复后回 evaluation；依然未知的外部动作先对账，不能自动重放。
