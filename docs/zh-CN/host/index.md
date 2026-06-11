# Host Bridge

Linux host 连接 MCU 与 ROS2，是调试、日志、诊断和上层接口的边界。

## 职责

- 运行 `xgen-link` host bridge。
- 接收 MCU 遥测。
- 下发模式、速度和测试命令。
- 导出故障日志。
- 与 ROS2 节点交换数据。

## 先读页面

- [xgen-link Bridge](xgen-link-bridge.md)
- [消息语义](message-semantics.md)

Host 不直接控制电机驱动。所有控制命令都必须经过 MCU 安全状态机。

