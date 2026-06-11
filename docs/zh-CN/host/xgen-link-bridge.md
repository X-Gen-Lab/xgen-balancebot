# xgen-link Bridge

BalanceBot-X 复用 `xgen-link` 作为设备链路，不在本仓库重新实现可靠传输、CRC、分片或路由。

## 本仓库定义

- BalanceBot-X 命令语义。
- 遥测消息类别。
- 故障状态含义。
- 参数读写边界。
- Host bridge 职责。

## 首批消息

| 方向 | 消息 |
| --- | --- |
| Host -> MCU | enable、disable、velocity command、balance mode、factory test command、clear fault |
| MCU -> Host | heartbeat、imu telemetry、encoder telemetry、battery state、motor state、fault state、diagnostic summary |

