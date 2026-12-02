# Agent Builder · VS Code Copilot Chat

一套开发 AI Agent 的 Copilot 工具包：一个主 Agent，七个按需加载的 Skills，以及从 Agent Design Patterns 提炼的模式知识。支持从零开发、接手他人半成品、增量迭代和跨会话恢复。

## 安装到业务项目

需要已登录并可正常使用的 VS Code GitHub Copilot Chat，建议使用当前稳定版。脚本建议 Python 3.11+，无第三方依赖（本地也验证了 Python 3.9 兼容性）。不需要安装 Teamroom 或新的扩展，不改变全局 VS Code 设置。

解压本工具包，在其目录运行以下命令。将路径换成已有业务仓库的真实绝对路径：

```sh
python3 scripts/install.py --target /absolute/path/to/business-project
python3 scripts/install.py --target /absolute/path/to/business-project --apply
```

第一条仅预览；第二条才写入。新文件安装、相同内容跳过、不同内容整体报冲突，不覆盖或自动合并。先整体预检再写入；普通写入异常尝试回滚本次新增内容。不要在安装时并发修改目标配置；本工具不是文件系统沙箱，进程被强制终止/断电后的残留需核查。路径及祖先拒绝符号链接；macOS 的 /tmp、/var 等别名可先用 `pwd -P` 获取实际路径。

安装结果：

```text
business-project/
  .github/agents/agent-builder.agent.md
  .github/skills/agent-{requirements,iteration,architecture,implementation,evaluation,debugging,delivery}/SKILL.md
  .agent-builder/
    knowledge/        # 27 个核心模式 + X1/X2/X3 横切工程面
    templates/        # 任务/架构/接手/变更/评测/交付与状态协议
    examples/         # 四份任务与人工验收演练
    scripts/          # 任务记录和结构检查工具
    LICENSE
    THIRD_PARTY_NOTICES.md
```

本工具包的资源直接放在 `.agent-builder/`，因此安装前后 Skill 的相对链接一致；打包时必须包含隐藏目录。源码包的顶层 scripts/ 用于安装及开发测试，安装后以 `.agent-builder/scripts/` 为工具入口。不将工具包本身作为业务 Agent runtime。

## 在 VS Code 使用

1. 打开安装后的业务项目文件夹，确认工作区信任与 Copilot 登录。
2. 打开 Copilot Chat，在 Agent 选择器中选择 **Agent Builder**。若有 harness 选择，使用 Copilot。
3. 发送需求。观察工具活动，确认它读取对应 SKILL.md、项目文件并执行实际检查。
4. 若未显示，运行 **Chat: Open Customizations**，检查 Agents 和 Skills 的发现/启用状态，再开启新会话；必要时 Reload Window。组织策略、版本和可用工具也可能限制执行，文件格式检查不能替代运行验证。

主 Agent 没有固定模型或工具内部名称，沿用会话能力；工作流要求文件读取、编辑、搜索和终端。权限审批仍由 VS Code/Copilot 执行。它不会自动调度其他 Agent；你开发的业务系统可以按需使用多 Agent。

### 新建

> 帮我开发售后 Agent，查询订单、解释退货政策，退款需要人工审批。沿用仓库技术栈，提供 API、离线测试和真实模型评测方案。

### 接手与迭代

> 接手这个 Agent，先分析当前开发进度，再补齐工具超时和失败恢复。保持现有 HTTP API 兼容，保留我的未提交修改，区分原有问题与本轮回归。

也可只请求“盘点进度并给建议”，主入口应停留在分析范围。

已有代码会优先进入 iterate，先核对入口/提示/工具/状态/记忆/依赖与原有测试。没有旧 state、交接文档或模型凭证也能先做仓库调查与离线工作。已有实现作为基线，普通修改不默认重新选框架。

### 恢复

> 继续 .agent-builder/tasks/refund-timeout 的任务，核对实际文件与原有证据，再推进下一步。

关闭 VS Code 后不保证后台继续执行；恢复依赖磁盘任务记录。外部动作结果未知时先核查，不自动重放。

## 七个 Skills

| Skill | 何时加载 |
|---|---|
| agent-requirements | 明确业务目标与编号验收条目 |
| agent-iteration | 接手半成品、保留兼容性、规划增量 |
| agent-architecture | 从最小基线出发，比较模式与接缝 |
| agent-implementation | 适配现有框架，实现工具与状态契约 |
| agent-evaluation | 确定性测试、模拟、真实模型与回归 |
| agent-debugging | 复现失败、诊断、小步修复、记录经验 |
| agent-delivery | 核对当前证据、启动说明、下一轮交接 |

主入口显式读取相关 Skill。可以自然语言要求加载某个 Skill；不要把“已安装”当作“模型一定会调用”。需求澄清以必要问题为限，普通可逆步骤记录假设后自动推进。

## 本地检查与任务证据

源码包检查：

```sh
python3 -B -m unittest discover -s tests -v
python3 scripts/validate.py --root .
```

业务仓库安装检查：

```sh
python3 .agent-builder/scripts/validate.py --root .
```

任务工具见 `.agent-builder/templates/task-protocol.md`，包括 init、snapshot、record 与交付检查。它将当前显式选择的业务文件、brief、验收定义、需求修订和输出内容绑定，不执行 record 中的命令。主 Agent 需要真实运行命令并保存结果，不能拿旧输出补登记。

结构验证不认证命令真实性、快照是否包含全部依赖、模型行为或业务语义。mock 成功不能满足 live 验收。真实模型未跑时必须写明；如果它是必需验收，任务不能设为 DELIVERED。

任务记录可能含业务上下文，按项目规则决定是否提交 `.agent-builder/tasks/`；不要记录密钥。工具包安装不会修改 .gitignore、copilot-instructions 或已有项目规则。

## 升级与卸载

升级先 dry-run；差异文件将报冲突。审阅并备份需要调整的工具包文件后再手动合并或移走，重新安装。不能使用强制覆盖参数，因为没有该参数。

卸载时先保存任务记录，再仅删除本包安装的 agent-builder.agent.md、七个同名 Skills 与 `.agent-builder/` 的包资源。不要直接删除整个 `.github/`，也不要删除其他人的自定义配置。

## 来源与许可

知识与工作流来自用户提供的 agent-design-patterns-main 本地快照，包含 27 个核心模式、横切工程面与组合选型，独立提炼为开发指导，没有打包上游整个工程。原快照无 Git commit，映射见 `.agent-builder/knowledge/source-map.json`。MIT 许可和上游版权保留在 `.agent-builder/LICENSE` 与 THIRD_PARTY_NOTICES.md。

原仓库的固定数据教学实验不能作为真实模型收益证据，模式卡也不继承其价格、阈值或生产指标。

官方格式核对日期：2026-12-02。参考 [Custom Agent 格式](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference)、[Agent Skills](https://code.visualstudio.com/docs/agent-customization/agent-skills)、[Copilot 定制功能](https://docs.github.com/en/copilot/reference/customization-cheat-sheet)。未通过本工具在用户已登录的 VS Code 中自动执行 Copilot 验收；请按 examples/ 演练检查发现、Skill 加载、实际开发与恢复。
