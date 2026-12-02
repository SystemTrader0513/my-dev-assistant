# perception 模式卡

只将有证据支持的候选加入实现；下列采用条件不是充分正确性证明。

## P1 · 上下文分诊
- 拓扑：路由
- 症状：关键信息被无关材料挤出
- 采用前提：可估算预算并区分关键项与可延迟项
- 暂不采用：当前简单基线已满足目标，或上述前提无法成立。
- 最小机制：给信息分级，预算内选择，错误证据保留并将大资料转引用
- 常见失败：预算溢出被静默忽略或关键证据被删
- 验证点：必需事实覆盖、超预算行为、延迟项可取回
- 来源：`perception/a-context-triage/pattern.py`、`perception/a-context-triage/test_pattern.py`、`perception/a-context-triage/README.zh-CN.md`。

## P2 · 语义压缩
- 拓扑：链式
- 症状：长会话丢失决策和已排除方案
- 采用前提：有原文索引和可检查摘要
- 暂不采用：当前简单基线已满足目标，或上述前提无法成立。
- 最小机制：先清理输出，再聚合锚点，保留错误及排除项
- 常见失败：摘要篡改结论、重复尝试旧方案
- 验证点：原文可追溯、排除项保留、压缩前后关键任务一致
- 来源：`perception/b-semantic-compaction/pattern.py`、`perception/b-semantic-compaction/test_pattern.py`、`perception/b-semantic-compaction/README.zh-CN.md`。

## P3 · 渐进发现
- 拓扑：循环
- 症状：陌生仓库或资料太多无法全读
- 采用前提：可按需搜索并跟踪引用
- 暂不采用：当前简单基线已满足目标，或上述前提无法成立。
- 最小机制：广搜候选、聚焦关键文件、追调用链，设置轮数预算
- 常见失败：无界搜索或只读摘要漏掉调用关系
- 验证点：搜索轨迹、退出条件、目标调用链覆盖
- 来源：`perception/c-progressive-discovery/pattern.py`、`perception/c-progressive-discovery/test_pattern.py`、`perception/c-progressive-discovery/README.zh-CN.md`。

## P4 · 多模态融合
- 拓扑：并行
- 症状：图表、文字、表格转换后失真
- 采用前提：能辨别空间信号和结构信息
- 暂不采用：当前简单基线已满足目标，或上述前提无法成立。
- 最小机制：按模态选表示，保留图表空间关系和表格结构，再绑定来源合成
- 常见失败：单位错位、OCR丢布局或数字失真
- 验证点：单位/表头/页码可追溯，数值交叉检查
- 来源：`perception/d-multimodal-fusion/pattern.py`、`perception/d-multimodal-fusion/test_pattern.py`、`perception/d-multimodal-fusion/README.zh-CN.md`。
