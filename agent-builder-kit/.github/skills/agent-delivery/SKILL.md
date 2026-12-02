---
name: agent-delivery
description: Check current evidence against agent acceptance criteria and deliver runnable instructions, limitations and an iteration handoff.
---

# Agent delivery

读取 brief、架构/变更计划、state 和真实测试输出，逐项核对验收。使用 [交付模板](../../../.agent-builder/templates/delivery.md)。

- 对应每项 AC 给出本次代码版本的文件/测试/结果。检查行为正确、工具与权限边界、停止/恢复、运行步骤与配置是否覆盖约定范围。
- 当前代码、提示词、配置、样本或需求变化后，不能复用不适用的旧结果。读取而非仅引用 evidence；验证是否真正覆盖业务语义。
- 按 [任务协议](../../../.agent-builder/templates/task-protocol.md) 运行结构检查。工具不能认证命令真实性、自动发现全部相关依赖、证明业务质量；检查成功也需工程判断。
- 所有必需验收达标且无未解决问题才设 DELIVERED。缺少必需的真实评测时保留 EVALUATE/WAITING_INPUT；说明已交付的离线部分。范围外欠账写在交付中的后续项，不伪造通过或删除失败记录。
- 迭代模式补充 takeover/change-plan、原有失败、已修复/新增问题、兼容影响、迁移/回退及下一轮建议。
- 最终给出改了什么、如何运行、验证结果、未验证范围和后续动作。默认不提交、推送或部署；这些动作以用户授权为准。

保留 journal 和最终 state 供后续恢复；不把交付结论当作永久认证。
