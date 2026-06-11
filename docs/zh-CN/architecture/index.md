# 系统架构

BalanceBot-X 采用 MCU 实时控制、Linux host 桥接、ROS2 高层集成的三层结构。

```text
ROS2 / tools / diagnostics
        |
Linux host bridge
        |
USB / CAN FD / UART / RS485
        |
STM32H743 BalanceBot-X MCU board
        |
motors / encoders / IMU / battery / sensors / safety
```

## 设计原则

- MCU 负责实时控制和安全保护。
- Linux host 负责桥接、日志、诊断和 ROS2 对接。
- ROS2 负责高级行为，不绕过 MCU 安全层。
- 通信链路复用 `xgen-link`，本仓库只定义机器人消息语义。
- 通用 Zephyr 平台能力归 `xgen-zephyr-platform`，本仓库保留机器人集成内容。

