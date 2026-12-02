# reflection 模式卡

只将有证据支持的候选加入实现；下列采用条件不是充分正确性证明。

## F1 · 生成评审
- 拓扑：链式
- 症状：产物表面流畅但违背业务规则
- 采用前提：有独立于生成者的评价标准
- 暂不采用：当前简单基线已满足目标，或上述前提无法成立。
- 最小机制：生成候选、结构化批评、有限修订后复验
- 常见失败：自评自过、只改措辞不修规则
- 验证点：规则覆盖、版本绑定、修订后复验
- 来源：`reflection/a-generator-critic/pattern.py`、`reflection/a-generator-critic/test_pattern.py`、`reflection/a-generator-critic/README.zh-CN.md`。

## F2 · 技能包
- 拓扑：路由
- 症状：可重复工作每次重做
- 采用前提：工作流可验证且有触发边界
- 暂不采用：当前简单基线已满足目标，或上述前提无法成立。
- 最小机制：技能先试用，经黄金问题验证再允许路由；效果退化降级
- 常见失败：未验证技能污染库、触发误匹配
- 验证点：准入、路由fallback、复用成功率与降级
- 来源：`reflection/b-skill-package/pattern.py`、`reflection/b-skill-package/test_pattern.py`、`reflection/b-skill-package/README.zh-CN.md`。

## F3 · 经验回放
- 拓扑：层级
- 症状：已有教训无法改变后续决策
- 采用前提：经验有来源且能测量复用结果
- 暂不采用：当前简单基线已满足目标，或上述前提无法成立。
- 最小机制：分层存经验，任务前召回，结果反馈更新健康度
- 常见失败：错误归因变为永久规则
- 验证点：反馈绑定、过期/退化淘汰、确定性护栏准入
- 来源：`reflection/c-experience-replay/pattern.py`、`reflection/c-experience-replay/test_pattern.py`、`reflection/c-experience-replay/README.zh-CN.md`。

## F4 · 自愈循环
- 拓扑：循环
- 症状：可检测错误仍需多轮补丁修复
- 采用前提：有确定性失败信号与可回退的变更边界
- 暂不采用：当前简单基线已满足目标，或上述前提无法成立。
- 最小机制：诊断、补丁、审查、应用、复验，预算或无进展时停止
- 常见失败：改弱测试骗绿、反复叠加补丁
- 验证点：回归、重复失败检测、回退仅限自己改动
- 来源：`reflection/d-self-heal-loop/pattern.py`、`reflection/d-self-heal-loop/test_pattern.py`、`reflection/d-self-heal-loop/README.zh-CN.md`。
