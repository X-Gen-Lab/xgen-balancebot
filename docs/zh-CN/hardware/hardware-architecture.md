# V1 硬件架构

V1 硬件架构的目标是把 BalanceBot-X 从模块方向推进到原理图前评审状态。本文冻结功能域、信号职责、电源/安全优先级和测试入口，不冻结最终 pinout、连接器型号或完整 BOM。

## 架构目标

- 支撑两轮平衡车的实时控制闭环。
- 提供机器人 MCU 控制平台需要的电源、通信、存储、调试和工厂测试基础。
- 确保安全停车链路独立于上位机、ROS2 和正常平衡算法。
- 让 V1 原理图可以按模块分区评审，并能回溯到固件服务和验证计划。

## Block Diagram

```text
        3S/4S Battery
             |
   fuse / reverse / TVS / e-stop
             |
   +---------+----------+----------------+
   |                    |                |
 VMOT/12V              5V              3V3
   |                    |                |
Motor Drivers      USB / HMI       STM32H743/H750
   |                    |                |
 DC Motors          OLED / buzzer   SPI IMU
 Encoders                           W25Q64 Flash
                                      |
        +-------------+---------------+---------------+
        |             |               |               |
      USB-C         CAN FD          RS485          UART/SWD
        |             |               |               |
 Linux Host      Robot Bus      Test Fixture       Debug
        |
      xgen-link
        |
      ROS2 Bridge
```

## 功能域

| 功能域 | 硬件职责 | 固件依赖 | 评审重点 |
| --- | --- | --- | --- |
| 电源域 | 3S/4S 输入、保护、12V/5V/3V3 电源轨、采样点 | battery service、safety service | 保护路径、回流路径、测试点、欠压/过流阈值入口 |
| 控制域 | STM32H743/H750、时钟、复位、boot、SWD | Zephyr board config、watchdog、shell | 启动可靠性、调试救援路径、关键外设余量 |
| 运动域 | 两路有刷电机驱动、使能、方向、PWM、编码器 | motor service、encoder driver、control loop | PWM 关闭路径、编码器抗干扰、电机电流监测 |
| 传感域 | SPI IMU、INT、低速扩展传感器 | imu service、sensor API、fusion | IMU 噪声隔离、安装方向、采样抖动 |
| 通信域 | USB-C、CAN FD、RS485、UART | comm service、xgen-link bridge | host 命令边界、ESD、终端、方向控制 |
| 安全域 | 急停、低压、过流、过温、堵转、watchdog | safety state machine、fault log | 安全优先级、硬件关断、故障不可自动恢复 |
| 存储/测试域 | W25Q64、测试点、工厂测试入口 | storage service、factory_test_app | 参数/日志持久化、测试夹具可访问性 |

## 信号优先级

| 优先级 | 信号或资源 | 原则 |
| --- | --- | --- |
| P0 | 急停、电机使能关闭、watchdog、安全 ADC | 任何扩展功能不得占用或阻塞 |
| P1 | IMU SPI/INT、编码器、控制周期 Timer、电机 PWM | 控制闭环优先，避免共享低优先级链路 |
| P2 | USB-C、CAN FD、RS485、UART debug、Flash | 诊断和平台通信必须可用，但不能绕过安全 |
| P3 | OLED、蜂鸣器、用户按键、环境传感器 | 可调整，不影响 V1 核心目标 |

## 数据与控制流

1. IMU 和编码器进入 MCU，形成姿态、速度和里程计输入。
2. 电池电压、电流、温度和急停输入进入 safety service。
3. control loop 只输出目标电机命令，最终通过 safety gate 才能到达电机驱动。
4. Host/ROS2 通过 xgen-link 发送意图命令，不直接控制 PWM、使能或安全恢复。
5. factory_test_app 使用同一硬件入口验证通道，但不复用正常平衡应用的控制逻辑。

## 原理图评审清单

- 电源输入保护、反接保护、TVS、保险丝、急停路径是否完整。
- 12V、5V、3V3 是否都有测试点、负载边界和故障采样入口。
- 电机使能是否能被安全状态机快速关闭。
- IMU 是否拥有独立 SPI/INT 资源，并远离 DCDC 和电机功率回路。
- USB-C、CAN FD、RS485 是否具备 ESD、终端/方向控制和 bring-up 可测性。
- SWD、UART debug、boot mode、reset 是否能在通信故障时救援。
- 工厂测试点是否覆盖电源、通信、传感器、电机、Flash 和急停。

## Done When

- 每个功能域都有明确输入、输出、测试点和失败模式。
- 每条安全相关路径都能映射到硬件入口和固件处置。
- 原理图评审可以按电源、运动、传感、通信、安全、测试六类逐项检查。
- 文档仍保持 V1 范围，不引入完整 PCB 文件、FOC、视觉 AI 或自主导航。
