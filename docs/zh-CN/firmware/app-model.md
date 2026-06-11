# Zephyr 应用模型

BalanceBot-X 首版把固件入口拆成三个 Zephyr 应用。它们共享同一套平台目标，但各自承担不同阶段的职责。

## 应用矩阵

| 应用 | 角色 | 输入 | 输出 | 不做什么 |
| --- | --- | --- | --- | --- |
| `balance_app` | 正常控制路径 | IMU、编码器、电源、安全输入、host 命令 | 电机控制、遥测、故障状态 | 不直接绕过安全状态机，不把调试命令当控制面 |
| `shell_app` | 调试和参数入口 | UART/USB shell、状态信息、故障日志 | 参数查询、诊断命令、救援输出 | 不承载正常闭环，不允许恢复严重 fault |
| `factory_test_app` | 工厂测试和 bring-up | 测试点、loopback、传感器、电机、Flash | pass/fail、校准结果、日志导出 | 不混入正常平衡控制逻辑 |

## 启动约束

- 默认上电态必须是电机禁止。
- 每个应用必须在启动日志里声明自己的角色和版本。
- 应用切换不允许保留旧控制状态，必须重新经过自检。
- 任何应用都不能绕过 MCU safety gate 直接驱动电机。

## 任务边界

| 任务 | 所属应用 | 频率/触发 | 说明 |
| --- | --- | --- | --- |
| IMU sampling | balance_app | 周期性 | 采样、时间戳、有效性检查 |
| Encoder update | balance_app | 中断或定时 | 速度/方向/里程计输入 |
| Control loop | balance_app | 固定周期 | 平衡控制和输出限幅 |
| Safety monitor | balance_app / shared concept | 固定周期 + 事件 | 独立优先级，优先关闭电机 |
| Communication | 三个应用都可能存在 | 事件驱动 | 命令、遥测、测试流 |
| Diagnostic/log | 三个应用都可能存在 | 周期或事件 | 故障摘要和导出 |

## 平台边界

- `balance_app` 面向 V0/V1 平衡验证，是首个可跑通的控制闭环。
- `shell_app` 面向 bring-up、诊断和参数检查，不能承担安全裁决。
- `factory_test_app` 面向量产、校准和通道验证，必须和正常应用隔离。
- host 和 ROS2 只通过消息语义参与控制，不直接接触硬件底层。

## Done When

- 三个应用的职责、输入、输出和禁区都清楚。
- 平衡、调试和工厂测试三条路径可以独立启动和验证。
- 文档能映射到 `firmware/app/*` 的目录结构和 Zephyr 启动入口。
