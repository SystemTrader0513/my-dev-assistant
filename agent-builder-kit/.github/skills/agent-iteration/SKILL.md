---
name: agent-iteration
description: Take over a partially built AI agent, establish its actual baseline and deliver incremental changes while preserving agreed compatibility.
---

# Agent iteration

这是接手他人代码或继续改造已有 Agent 的入口，不要求有本工具包历史记录。先调查，再提出增量计划。

1. 从入口跟踪提示词、模型、工具、编排/状态、记忆/检索、API 和部署。按 [渐进发现](../../../.agent-builder/knowledge/patterns/perception.md) 缩小范围，检查版本、现有规则、相关 Git 历史与未提交改动。
2. 用 [接手记录](../../../.agent-builder/templates/takeover.md) 区分已验证、部分实现、缺失、已知失败和未知。README 声称完成不等于代码可运行；缺凭证不等于代码缺陷。
3. 在相关范围运行可安全执行的原有检查。没有测试时，补关键行为的特征测试或最小复现；原有行为需对照业务契约，不能把现有 bug 固定为正确预期。记录原有失败及输出。用 task snapshot --baseline 固定相关文件；环境不足时记录 baseline.unavailable_reason，继续独立离线工作。
4. 明确用户本轮增量目标，用 [变更计划](../../../.agent-builder/templates/change-plan.md) 标出保留、修改、新增、移除的组件。优先沿用架构与依赖；必要重构写明与目标的关系。检查 API、工具 schema、提示词、持久状态、记忆索引、数据与部署配置的影响。
5. 持久状态或对外契约有变化时给出兼容策略、迁移与回退方案。不要回滚或覆盖他人的未提交变更。按需加载 architecture、implementation、debugging、evaluation。
6. 在可比较的负载、模型和参数下检查新目标与相关旧能力。区分原有失败、新增回归和已修复问题；明确要求改变的旧行为应记录预期变化理由。简单修复运行针对性回归；架构/质量优化增加基线对照。
7. 完成后用 delivery 输出下一轮交接，包含仍未完成和无法核实的部分。恢复旧任务时先核对文件再继续；外部动作状态不明时先对账。

用户仅要求“评估现在进展”时，只交付调查和建议，不自动进入实现。
