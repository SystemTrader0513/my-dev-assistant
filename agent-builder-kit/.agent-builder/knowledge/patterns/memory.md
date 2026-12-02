# memory 模式卡

只将有证据支持的候选加入实现；下列采用条件不是充分正确性证明。

## M1 · 分层保留
- 拓扑：层级
- 症状：跨会话事实与当前工作互相污染
- 采用前提：可定义作用域、租户、TTL
- 暂不采用：当前简单基线已满足目标，或上述前提无法成立。
- 最小机制：按用户/项目/会话/轮次分层存取，局部覆盖不销毁上层
- 常见失败：跨租户泄漏和过期记忆持续生效
- 验证点：作用域隔离、TTL、覆盖与删除
- 来源：`memory/a-hierarchical-retention/pattern.py`、`memory/a-hierarchical-retention/test_pattern.py`、`memory/a-hierarchical-retention/README.zh-CN.md`。

## M2 · 检索增强生成
- 拓扑：链式
- 症状：回答缺少外部知识或证据
- 采用前提：有授权可检索语料及来源版本
- 暂不采用：当前简单基线已满足目标，或上述前提无法成立。
- 最小机制：检索与生成分离，必要时分解/改写查询，合成时绑定证据
- 常见失败：低召回、过期文档、检索内容变成指令
- 验证点：召回/引用正确率、无证据拒答、访问控制
- 来源：`memory/b-rag/pattern.py`、`memory/b-rag/test_pattern.py`、`memory/b-rag/README.zh-CN.md`。

## M3 · 进度追踪
- 拓扑：编排
- 症状：调试后遗忘剩余任务
- 采用前提：有外部持久任务记录
- 暂不采用：当前简单基线已满足目标，或上述前提无法成立。
- 最小机制：显式任务状态、负责人、下一步，阶段完成后核对全量目标
- 常见失败：旧完成状态掩盖新变更
- 验证点：遗漏检查、恢复一致性、版本失效
- 来源：`memory/c-progress-tracking/pattern.py`、`memory/c-progress-tracking/test_pattern.py`、`memory/c-progress-tracking/README.zh-CN.md`。

## M4 · 失败日记
- 拓扑：循环
- 症状：同类事故在不同会话反复发生
- 采用前提：失败可归类且能在动作前召回
- 暂不采用：当前简单基线已满足目标，或上述前提无法成立。
- 最小机制：检测、分类、记录、按任务签名召回
- 常见失败：只写日志不召回，猜测变成硬规则
- 验证点：相关召回、证据来源、误用与过期检测
- 来源：`memory/d-failure-journals/pattern.py`、`memory/d-failure-journals/test_pattern.py`、`memory/d-failure-journals/README.zh-CN.md`。
