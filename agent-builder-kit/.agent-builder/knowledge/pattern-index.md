# 模式索引

按失败症状选候选，再用代表性负载验证。下表是本地来源的工程提炼，不承诺模型效果。

| ID | 类别 | 模式 | 症状 |
|---|---|---|---|
| P1 | perception | [上下文分诊](patterns/perception.md#p1--上下文分诊) | 关键信息被无关材料挤出 |
| P2 | perception | [语义压缩](patterns/perception.md#p2--语义压缩) | 长会话丢失决策和已排除方案 |
| P3 | perception | [渐进发现](patterns/perception.md#p3--渐进发现) | 陌生仓库或资料太多无法全读 |
| P4 | perception | [多模态融合](patterns/perception.md#p4--多模态融合) | 图表、文字、表格转换后失真 |
| M1 | memory | [分层保留](patterns/memory.md#m1--分层保留) | 跨会话事实与当前工作互相污染 |
| M2 | memory | [检索增强生成](patterns/memory.md#m2--检索增强生成) | 回答缺少外部知识或证据 |
| M3 | memory | [进度追踪](patterns/memory.md#m3--进度追踪) | 调试后遗忘剩余任务 |
| M4 | memory | [失败日记](patterns/memory.md#m4--失败日记) | 同类事故在不同会话反复发生 |
| R1 | reasoning | [思维链与推理生命周期](patterns/reasoning.md#r1--思维链与推理生命周期) | 复杂决策缺少可审计的结果依据 |
| R2 | reasoning | [复杂度路由](patterns/reasoning.md#r2--复杂度路由) | 简单请求过度花费或复杂任务能力不足 |
| R3 | reasoning | [并行探索](patterns/reasoning.md#r3--并行探索) | 单一路径陷入局部错误 |
| R4 | reasoning | [迭代假设验证](patterns/reasoning.md#r4--迭代假设验证) | 根因不明需要逐步证伪 |
| A1 | action | [工具调度](patterns/action.md#a1--工具调度) | 工具选错或参数越界 |
| A2 | action | [规划执行](patterns/action.md#a2--规划执行) | 多步任务顺序、恢复和依赖混乱 |
| A3 | action | [提示链](patterns/action.md#a3--提示链) | 一次生成混合了多个可分离职责 |
| A4 | action | [护栏三明治](patterns/action.md#a4--护栏三明治) | 行动前后缺少确定性限制 |
| F1 | reflection | [生成评审](patterns/reflection.md#f1--生成评审) | 产物表面流畅但违背业务规则 |
| F2 | reflection | [技能包](patterns/reflection.md#f2--技能包) | 可重复工作每次重做 |
| F3 | reflection | [经验回放](patterns/reflection.md#f3--经验回放) | 已有教训无法改变后续决策 |
| F4 | reflection | [自愈循环](patterns/reflection.md#f4--自愈循环) | 可检测错误仍需多轮补丁修复 |
| C1 | collaboration | [层级委派](patterns/collaboration.md#c1--层级委派) | 任务过大且职责可拆分 |
| C2 | collaboration | [扇出聚合](patterns/collaboration.md#c2--扇出聚合) | 多来源结果需要可信整合 |
| C3 | collaboration | [对抗评审](patterns/collaboration.md#c3--对抗评审) | 评审意见没有形成真正放行控制 |
| C4 | collaboration | [交接链](patterns/collaboration.md#c4--交接链) | 阶段共享状态造成覆盖和责任丢失 |
| G1 | governance | [审批门](patterns/governance.md#g1--审批门) | 高风险动作需要人审或拒绝 |
| G2 | governance | [影响范围控制](patterns/governance.md#g2--影响范围控制) | 并发局部操作合计超预算 |
| G3 | governance | [渐进承诺](patterns/governance.md#g3--渐进承诺) | 新系统或升级后权限缺少证据支持 |
| X1 | governance | [可观测性](patterns/governance.md#x1--可观测性) | 日志无法证明控制链完整 |

## 版本差异

公开 README 列 27 核心模式；可观测性为横切 X1，旧目录仍在 governance/d-observability-harness。部分历史文档写 28 或把技能包等标为占位，当前本地代码已提供相应实现。记忆分层等拓扑在旧 README 存在差异；这里沿用顶层公开矩阵，不据此推断某种实现唯一正确。扩展模式未作为核心收录。

[组合选型](composition.md) · [来源与许可](source-map.md)
