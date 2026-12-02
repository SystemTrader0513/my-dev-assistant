# action 模式卡

只将有证据支持的候选加入实现；下列采用条件不是充分正确性证明。

## A1 · 工具调度
- 拓扑：路由
- 症状：工具选错或参数越界
- 采用前提：有明确工具描述、schema和权限
- 暂不采用：当前简单基线已满足目标，或上述前提无法成立。
- 最小机制：按能力路由，校验参数、权限与结果
- 常见失败：工具描述误导、注入、任意参数透传
- 验证点：选工具准确率、参数校验、越权拒绝
- 来源：`action/a-tool-dispatch/pattern.py`、`action/a-tool-dispatch/test_pattern.py`、`action/a-tool-dispatch/README.zh-CN.md`。

## A2 · 规划执行
- 拓扑：编排
- 症状：多步任务顺序、恢复和依赖混乱
- 采用前提：目标可拆解且可观察执行结果
- 暂不采用：当前简单基线已满足目标，或上述前提无法成立。
- 最小机制：生成步骤与依赖，逐步执行检查，失败后局部重规划
- 常见失败：过期计划继续执行或已完成副作用重放
- 验证点：依赖、版本、重试幂等和恢复
- 来源：`action/b-plan-and-execute/pattern.py`、`action/b-plan-and-execute/test_pattern.py`、`action/b-plan-and-execute/README.zh-CN.md`。

## A3 · 提示链
- 拓扑：链式
- 症状：一次生成混合了多个可分离职责
- 采用前提：步骤间有稳定输入输出契约
- 暂不采用：当前简单基线已满足目标，或上述前提无法成立。
- 最小机制：拆成有校验的转换步骤，失败阻断下游
- 常见失败：中间语义丢失、错误被后续润色掩盖
- 验证点：每道接缝schema和业务语义，失败传播
- 来源：`action/c-prompt-chaining/pattern.py`、`action/c-prompt-chaining/test_pattern.py`、`action/c-prompt-chaining/README.zh-CN.md`。

## A4 · 护栏三明治
- 拓扑：层级
- 症状：行动前后缺少确定性限制
- 采用前提：执行层可阻断且校验规则可维护
- 暂不采用：当前简单基线已满足目标，或上述前提无法成立。
- 最小机制：动作前校验、受控执行、动作后验证
- 常见失败：只写提示词限制或校验异常默认放行
- 验证点：fail-closed、绕过路径、实际副作用上限
- 来源：`action/d-guardrail-sandwich/pattern.py`、`action/d-guardrail-sandwich/test_pattern.py`、`action/d-guardrail-sandwich/README.zh-CN.md`。
