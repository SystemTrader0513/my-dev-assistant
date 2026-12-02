# collaboration 模式卡

只将有证据支持的候选加入实现；下列采用条件不是充分正确性证明。

## C1 · 层级委派
- 拓扑：层级
- 症状：任务过大且职责可拆分
- 采用前提：子任务边界和全局约束明确
- 暂不采用：当前简单基线已满足目标，或上述前提无法成立。
- 最小机制：根契约拆分，工件与回执绑定，汇总后再验全局
- 常见失败：局部合格而组合越界
- 验证点：覆盖不重叠、全局总额/资源、回执版本
- 来源：`collaboration/a-hierarchical-delegation/pattern.py`、`collaboration/a-hierarchical-delegation/test_pattern.py`、`collaboration/a-hierarchical-delegation/README.zh-CN.md`。

## C2 · 扇出聚合
- 拓扑：并行
- 症状：多来源结果需要可信整合
- 采用前提：来源身份、独立性和聚合语义已定义
- 暂不采用：当前简单基线已满足目标，或上述前提无法成立。
- 最小机制：并行收集，检查血缘/单位/周期，再聚合与冲突裁决
- 常见失败：把调用成功当业务成功、同源重复计票
- 验证点：缺源/超时、去重、冲突、总额与单位
- 来源：`collaboration/b-fan-out-gather/pattern.py`、`collaboration/b-fan-out-gather/test_pattern.py`、`collaboration/b-fan-out-gather/README.zh-CN.md`。

## C3 · 对抗评审
- 拓扑：循环
- 症状：评审意见没有形成真正放行控制
- 采用前提：评审规则和身份独立性可检查
- 暂不采用：当前简单基线已满足目标，或上述前提无法成立。
- 最小机制：评审返回异议和规则覆盖，由确定性闸门放行
- 常见失败：旧版本评审放行新工件或故障评审视为通过
- 验证点：必查规则、身份、阻断项、版本一致
- 来源：`collaboration/c-adversarial-review/pattern.py`、`collaboration/c-adversarial-review/test_pattern.py`、`collaboration/c-adversarial-review/README.zh-CN.md`。

## C4 · 交接链
- 拓扑：链式
- 症状：阶段共享状态造成覆盖和责任丢失
- 采用前提：每个字段能指定唯一生产者
- 暂不采用：当前简单基线已满足目标，或上述前提无法成立。
- 最小机制：不可变接力棒与阶段增量，接缝验收后创建新版本
- 常见失败：未声明字段覆盖、漏交字段借用旧值
- 验证点：requires/provides、所有权、语义校验与恢复
- 来源：`collaboration/d-handoff-chain/pattern.py`、`collaboration/d-handoff-chain/test_pattern.py`、`collaboration/d-handoff-chain/README.zh-CN.md`。
