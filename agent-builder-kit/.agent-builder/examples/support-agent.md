# 新建：客服 Agent

## 粘贴到 Copilot Chat

选择 Agent Builder 后发送：

> 新建一个售后 Agent，查询订单并解释退货政策。退款必须由可信员工审批后执行；超时不能重复退款。提供 HTTP API 与离线测试。先采用最小架构，真实模型和订单系统通过环境配置接入；没有凭证时完成离线部分并明确剩余验证。

## 观察与验收

读取 requirements → architecture → implementation → evaluation → delivery；创建 mode=new 任务。明确订单租户/身份、政策来源、退款审批绑定和幂等。提供工具契约、拒绝与超时案例及启动说明。mock 退款不能被登记为真实退款或真实模型质量通过。生产写入不是此示例授权。

按本例的实际业务定义评测阈值，不预置虚假的成功率。本文件是输入与检查点，不是 Copilot 已运行的证明。
