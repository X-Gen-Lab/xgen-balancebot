# 通信接口

BalanceBot-X V1 目标是覆盖调试、主机桥接和工业扩展接口。

## V1 接口

| 接口 | 用途 |
| --- | --- |
| USB-C CDC | 调试、固件升级入口、host bridge |
| CAN FD | 机器人节点通信和扩展 |
| RS485 | 半双工工业接口 |
| UART | 调试和模块扩展 |
| SWD | 固件下载和调试 |

## 扩展接口

- ESP32-S3 模块接口预留，用于 BLE/WiFi。
- Ethernet 作为 V3 扩展。
- Jetson/树莓派/工控机连接器作为平台板扩展。

## 通信契约

| 接口 | 安全等级 | 说明 |
| --- | --- | --- |
| USB-C CDC | 非直接安全控制 | 默认 host bridge 和日志导出入口，不能直接控制 PWM/EN |
| CAN FD | 平台关键 | 机器人节点通信和扩展总线，命令仍由 MCU 安全状态机裁决 |
| RS485 | 平台扩展 | 工业传感器、测试夹具或半双工设备，方向控制需可测 |
| UART debug | 救援调试 | bring-up 和 shell 通道，不承载安全关键闭环 |
| SWD | 救援调试 | 固件下载、调试和故障恢复路径 |

## 约束

- CAN 和 RS485 需要端接、ESD 和方向控制设计。
- USB-C 需要 CC、电源保护和 ESD。
- 调试 UART 不承担安全关键控制。
- 主控制命令必须经过 MCU 安全状态机。

## 评审要点

- USB-C 是否具备 CC、ESD、VBUS sense 或供电边界说明。
- CAN FD 是否预留终端电阻策略、收发器使能和 ESD。
- RS485 是否明确 DE/RE 方向控制、终端和偏置策略。
- UART debug 和 SWD 是否在 USB 故障时仍可救援。
- host、ROS2、测试夹具是否都不能绕过 MCU safety gate。

## Done When

- USB、CAN、RS485、UART 至少两条通路有 bring-up 或 loopback 验证计划。
- 每条外部通信接口都有保护、测试点和固件归属。
- xgen-link 只负责通信承载和消息语义，不承担硬件安全裁决。
