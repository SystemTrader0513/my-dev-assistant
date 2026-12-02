# governance 模式卡

只将有证据支持的候选加入实现；下列采用条件不是充分正确性证明。

## G1 · 审批门
- 拓扑：路由
- 症状：高风险动作需要人审或拒绝
- 采用前提：可信身份、策略和执行层集成
- 暂不采用：当前简单基线已满足目标，或上述前提无法成立。
- 最小机制：自动/人审/拒绝分流，票据绑定提案工件策略与有效期
- 常见失败：自报身份、审批过期或工件改后沿用
- 验证点：角色解析、职责分离、超时拒绝、版本失效
- 来源：`governance/a-approval-gate/pattern.py`、`governance/a-approval-gate/test_pattern.py`、`governance/a-approval-gate/README.zh-CN.md`。

## G2 · 影响范围控制
- 拓扑：层级
- 症状：并发局部操作合计超预算
- 采用前提：可在副作用前预留资源
- 暂不采用：当前简单基线已满足目标，或上述前提无法成立。
- 最小机制：父子预算预留、一次性动作许可、结果未知时对账
- 常见失败：先执行后记账、重复重试、并发透支
- 验证点：原子预留、祖先预算、幂等、kill switch
- 来源：`governance/b-blast-radius/pattern.py`、`governance/b-blast-radius/test_pattern.py`、`governance/b-blast-radius/README.zh-CN.md`。

## G3 · 渐进承诺
- 拓扑：链式
- 症状：新系统或升级后权限缺少证据支持
- 采用前提：可信晋级身份与新鲜评测窗口
- 暂不采用：当前简单基线已满足目标，或上述前提无法成立。
- 最小机制：观察到建议、影子、受限、自治逐级晋升，事故降权
- 常见失败：运行时间替代质量证明、旧版本成绩升权
- 验证点：证据切片/时效、逐级授权、旧凭证失效
- 来源：`governance/c-progressive-commitment/pattern.py`、`governance/c-progressive-commitment/test_pattern.py`、`governance/c-progressive-commitment/README.zh-CN.md`。

## X1 · 可观测性
- 拓扑：横切
- 症状：日志无法证明控制链完整
- 采用前提：trace与工件/策略可绑定且能脱敏
- 暂不采用：当前简单基线已满足目标，或上述前提无法成立。
- 最小机制：记录因果事件、决策回执和证据，审计缺失控制
- 常见失败：日志有记录却缺关键闸、敏感数据外泄
- 验证点：因果完整、摘要一致、缺失控制与脱敏
- 来源：`governance/d-observability-harness/pattern.py`、`governance/d-observability-harness/test_pattern.py`、`governance/d-observability-harness/README.zh-CN.md`。

## X2 · 评测与验证
固定任务集、可追踪指标、工具/业务结果分开验收；避免只看回答流畅或调用成功。来源：`docs/publications/zh/patterns/x2-evals-and-testing.md`。

## X3 · 安全与身份
执行层检查身份、权限、租户和工具范围，检索材料按不可信输入处理，日志脱敏。来源：`docs/publications/zh/patterns/x3-security-and-identity.md`。
