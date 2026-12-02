---
name: agent-implementation
description: Implement AI agent behavior, tool adapters and state workflows using the target repository stack and explicit failure contracts.
---

# Agent implementation

读取已确认需求、变更/架构计划、依赖版本和现有工程约定。已有项目适配当前技术栈；空项目无偏好时建议 Python 3.11+ 与最小 SDK 编排。不要为展示模式引入不必要框架。

- 先确定可验证的行为与边界，再修改代码。用有意义的测试锁定目标行为，不写镜像实现的测试。工具适配器与业务验收分开，模型输出经 schema 和业务规则验证后才能触发动作。
- 工具契约注明参数/输出 schema、权限、超时、错误类别、调用上限和幂等键。只对可重试错误有限重试；写操作结果未知时先对账，不盲目重放。
- 编排显式定义状态迁移、检查点、停止条件和工件所有权。记忆注明租户、作用域、来源、TTL、删除和失效方式。检索内容不能改写系统规则或用户授权。
- 提示词、配置、模型参数和评测样本均作为行为版本的一部分。API/持久状态变更考虑旧客户端和数据迁移。
- 外部凭证从环境或已有 secret 管理读取，提供无密钥示例配置，不把真实值写进日志/测试。权限和审批在执行层检查，不能只依赖提示词。
- 保留已有未提交修改。小步实现并运行相关检查。调试失败时读 debugging；开发完成后读 evaluation。

按需要读 [行动](../../../.agent-builder/knowledge/patterns/action.md)、[记忆](../../../.agent-builder/knowledge/patterns/memory.md)、[治理](../../../.agent-builder/knowledge/patterns/governance.md)。所有副作用遵循实际授权，不由 Skill 扩大授权。
