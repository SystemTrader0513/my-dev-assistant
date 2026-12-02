# 任务文件协议

所有命令在业务仓库根目录运行，先核对当前目录。`--root .` 指该仓库。工具使用 Python 标准库，建议 Python 3.11+。工具只做文件记录，不调用模型、不执行传入命令、不签发可信认证。

## 初始化与阶段

```sh
python3 .agent-builder/scripts/tasks.py init --root . --id refund-timeout --mode iterate
```

ID 为 1–64 个小写字母、数字或连字符，首位为字母/数字。不覆盖已有任务。恢复时读取已有 state.json 与 journal.md，跳过 init。

在 `.agent-builder/tasks/refund-timeout/` 维护 brief.md、state.json、journal.md、evidence/。按需从本目录复制 architecture/evaluation-plan/delivery/takeover/change-plan 模板。可合并简单任务文档；DELIVERED 最少要求 delivery.md，迭代另需 takeover.md 和 change-plan.md。

state schema_version=1；mode=new|iterate；phase=DISCOVER|DESIGN|BUILD|EVALUATE|DELIVERED|WAITING_INPUT|BLOCKED。revision 为正整数，需求变更递增。target 说明业务 Agent/组件。acceptance 是数组：

```json
[{"id":"AC1","description":"工具超时后返回约定错误，不重复提交","required_kind":"deterministic"}]
```

每项 required_kind 只选 deterministic/mock/live/manual 之一；同一目标需多层证据时拆成独立验收项。open_issues 数组为未解决问题（可用字符串）；next_step 必须说明下一步或交付后的恢复提示。历史/范围外欠账记在交付文档，不假装它们在本轮被解决。

## 改动前与当前快照

先保存原有测试输出和失败，再固定改动前的业务文件：

```sh
python3 .agent-builder/scripts/tasks.py snapshot --root . --id refund-timeout --baseline --file src/agent.py --file tests/test_agent.py
```

--baseline 只固定改动前文件，不替代 takeover 中的执行记录；环境不足时 baseline 可记录 `{"unavailable_reason":"具体缺少条件"}`，仍需诚实记录未验证范围。

验证本轮代码前创建当前快照（不加 --baseline）：

```sh
python3 .agent-builder/scripts/tasks.py snapshot --root . --id refund-timeout --file src/agent.py --file tests/test_agent.py
```

每个 --file 为相对仓库的普通文件路径；包括受影响代码、提示词、非敏感配置、依赖锁定文件、测试和评测样本。不要快照密钥。工具不自动扫描依赖，遗漏依赖会削弱失效检测，主 Agent 必须审阅范围。跨平台使用文件内容 SHA-256 与 brief/revision 标识版本，不依赖 Git；Git commit 可在 journal 补充。

## 真实执行后登记

例如实际运行 `python3 -m unittest discover -s tests -v`，将 stdout/stderr 原样存入本任务 `evidence/tests-001.txt`，保存真实退出码；每次使用新输出文件，不覆盖历史。随后登记（下例 0 必须替换为实际退出码）：

```sh
python3 .agent-builder/scripts/tasks.py record --root . --id refund-timeout --command 'python3 -m unittest discover -s tests -v' --output .agent-builder/tasks/refund-timeout/evidence/tests-001.txt --exit-code 0 --kind deterministic --criterion AC1
```

record 只登记观察到的输出，不执行 --command，不确认输出来自该命令。失败也可登记为非零退出码。kind=manual 时 --command 写人工检查步骤，输出文件保存观察与证据路径；live 必须来自真实模型/工具运行。凭证不足不能填 live 成功。

每份记录绑定当前 snapshot 和输出摘要；只接受本任务 evidence 下的普通文件。不自动使旧记录通过；代码变化后重新 snapshot 并重新运行检查。

## 验证与交付

```sh
python3 .agent-builder/scripts/validate.py --root . --task refund-timeout
```

非 DELIVERED 只检查基本状态结构；DELIVERED 额外要求：非空代码快照仍匹配、需求仍匹配、每项 AC 有相同快照/类型的成功证据、证据内容未变、无 open_issues、交付文档存在，迭代有基线说明和接手/变更文档。

这是结构一致性检查，不能证明样本足够、业务语义正确、命令真实或模型遵守流程。设置 DELIVERED 前，必须先人工/Agent 阅读证据并核对验收；设置后再运行结构检查。失败时恢复到 EVALUATE 等适当阶段并解释原因。未知外部动作先对账，不能把状态文件当作动作未执行的证明。
