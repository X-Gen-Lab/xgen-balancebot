# xgen-link 消息语义

BalanceBot-X 复用 `xgen-link` 做传输和可靠性，本页只定义业务语义。

机器可读契约位于 `protocol/balancebot_messages.json`。本文档用于解释语义，字段、单位、方向和安全级别以该 JSON 文件为准。

## 基本原则

- Host 发命令，MCU 最终裁决。
- 遥测由 MCU 主动上报。
- 故障状态具有最高解释权。
- 工厂测试和调试命令不能绕过安全状态机。

## 初版消息表

| 消息 | 方向 | 语义 | 安全级别 |
| --- | --- | --- | --- |
| heartbeat | MCU -> Host | 在线状态、版本、运行状态 | 低 |
| enable | Host -> MCU | 请求进入 active | 高 |
| disable | Host -> MCU | 请求退出 active | 高 |
| velocity command | Host -> MCU | 平移/转向/目标速度 | 中 |
| balance mode | Host -> MCU | 选择平衡控制模式 | 中 |
| clear fault | Host -> MCU | 请求故障清除后重新进入 ready | 高 |
| factory test command | Host -> MCU | 进入工厂测试流程 | 中 |
| imu telemetry | MCU -> Host | 姿态、角速度、有效性 | 中 |
| encoder telemetry | MCU -> Host | 计数、速度、方向 | 中 |
| battery state | MCU -> Host | 电压、电流、温度、阈值 | 中 |
| motor state | MCU -> Host | PWM、方向、限幅、enable | 高 |
| fault state | MCU -> Host | 当前故障、原因、等级 | 高 |
| diagnostic summary | MCU -> Host | 关键状态摘要和复位原因 | 低 |

## 契约约束

- 每条消息必须有稳定的 `id`、`name`、`direction`、`safety_level` 和字段列表。
- 字段必须声明类型；涉及物理量时必须声明单位。
- 周期性遥测必须声明目标频率，事件类消息必须声明触发条件。
- Host 命令只表达意图，MCU 安全状态机可以拒绝、限幅或忽略。

## 约束

- `velocity command` 在 fault 状态下可被忽略或限幅。
- `clear fault` 只允许在故障条件消失且人工确认后生效。
- `factory test command` 只能切入测试态，不应自动恢复平衡控制。
