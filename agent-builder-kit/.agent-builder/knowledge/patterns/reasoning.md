# reasoning 模式卡

只将有证据支持的候选加入实现；下列采用条件不是充分正确性证明。

## R1 · 思维链与推理生命周期
- 拓扑：链式
- 症状：复杂决策缺少可审计的结果依据
- 采用前提：模型能力与输出契约明确
- 暂不采用：当前简单基线已满足目标，或上述前提无法成立。
- 最小机制：管理推理预算与模型切换，记录公开结论和外部证据
- 常见失败：要求公开隐藏推理或跨模型转发私有格式
- 验证点：预算、输出依据、fallback兼容；不索取隐藏思维
- 来源：`reasoning/a-chain-of-thought/pattern.py`、`reasoning/a-chain-of-thought/test_pattern.py`、`reasoning/a-chain-of-thought/README.zh-CN.md`。

## R2 · 复杂度路由
- 拓扑：路由
- 症状：简单请求过度花费或复杂任务能力不足
- 采用前提：有可校准的复杂度信号和输出校验
- 暂不采用：当前简单基线已满足目标，或上述前提无法成立。
- 最小机制：按任务形状选档，输出不合格有限升级并记录原因
- 常见失败：低估难度、升级循环、质量退化不可见
- 验证点：分切片成功率、升级率、成本和延迟
- 来源：`reasoning/b-complexity-routing/pattern.py`、`reasoning/b-complexity-routing/test_pattern.py`、`reasoning/b-complexity-routing/README.zh-CN.md`。

## R3 · 并行探索
- 拓扑：并行
- 症状：单一路径陷入局部错误
- 采用前提：候选具有方法或证据多样性
- 暂不采用：当前简单基线已满足目标，或上述前提无法成立。
- 最小机制：多路独立探索，再通过外部校验聚合
- 常见失败：同源错误被多数票放大
- 验证点：候选多样性、独立性、确定性校验、预算
- 来源：`reasoning/c-parallel-exploration/pattern.py`、`reasoning/c-parallel-exploration/test_pattern.py`、`reasoning/c-parallel-exploration/README.zh-CN.md`。

## R4 · 迭代假设验证
- 拓扑：循环
- 症状：根因不明需要逐步证伪
- 采用前提：存在能区分假设的观测或工具
- 暂不采用：当前简单基线已满足目标，或上述前提无法成立。
- 最小机制：假设、最小实验、观测、更新，限定轮数
- 常见失败：重复无信息实验、把相关性当因果
- 验证点：假设证据绑定、反证、进展及停止条件
- 来源：`reasoning/d-iterative-hypothesis/pattern.py`、`reasoning/d-iterative-hypothesis/test_pattern.py`、`reasoning/d-iterative-hypothesis/README.zh-CN.md`。
