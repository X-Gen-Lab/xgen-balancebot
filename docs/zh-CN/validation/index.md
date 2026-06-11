# 验证计划

BalanceBot-X 从首版文档开始定义验证方法。

## 验证层级

- 文档验证：MkDocs 能构建。
- 硬件评审：电源、接口、保护、测试点。
- 固件验证：任务频率、数据路径、故障处理。
- 控制验证：IMU、编码器、电机和 PID 闭环。
- 安全验证：故障注入和受控停车。
- 工厂验证：测试点、校准、日志导出。

## 先读页面

- [M1 验收清单](m1-acceptance.md)
- [V0 Bring-up Plan](v0-bring-up-plan.md)
- [Bring-up Checklist](bring-up-checklist.md)
- [控制测试计划](control-test-plan.md)
- [安全测试计划](safety-test-plan.md)
- [工厂测试计划](factory-test-plan.md)

## 当前优先级

1. 先把 V0 bring-up 跑通，确认电源、MCU、IMU、编码器、电机、安全和 host。
2. 再用故障注入验证 safety state machine。
3. 最后把测试结果回填到 V1 评审和工厂测试计划里。
