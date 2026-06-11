# V1 模块契约

模块契约用于连接硬件设计、Zephyr 固件服务和验证计划。它说明每个模块必须提供什么、依赖什么、如何测试，以及失败时应如何进入安全路径。

## 契约总表

| 模块 | 输入 | 输出 | 器件方向 | 固件依赖 | 测试点/验证入口 | 主要失败模式 |
| --- | --- | --- | --- | --- | --- | --- |
| 电源输入 | 3S/4S 电池、急停链路 | BAT、VMOT/12V、5V、3V3 | 保险丝、反接保护、TVS、DCDC | battery service、safety service | BAT、12V、5V、3V3、GND、ADC 采样 | 反接、欠压、过流、DCDC 失效、浪涌 |
| MCU 控制 | 3V3、时钟、reset、boot | GPIO、PWM、ADC、SPI、UART、CAN、USB | STM32H743/H750 | Zephyr board config、watchdog、shell | SWD、UART debug、reset、boot | 启动失败、时钟异常、watchdog reset |
| 电机驱动 | VMOT、PWM、DIR、EN | MOTOR_L/R 输出、电流反馈 | DRV8871/BTS7960 方向 | motor service、safety gate | EN、PWM、DIR、电机输出、电流采样 | 过流、堵转、驱动过温、失控输出 |
| 编码器 | 3V3/5V、AB 相 | 计数、方向、速度 | AB 相增量编码器 | encoder driver、control loop | ENC_A/B、GND、供电 | 断线、反向、抖动、计数丢失 |
| IMU | 3V3、SPI、INT | 加速度、角速度、中断 | ICM-42688-P/BMI088 | imu service、fusion、calibration | SPI SCK/MISO/MOSI/CS、INT | 通信失败、安装方向错误、振动噪声、温漂 |
| 通信 | USB/CAN/RS485/UART 物理链路 | xgen-link 帧、debug shell、工厂命令 | TCAN1042、MAX3485、USB-C | comm service、host bridge | USB D+/D-、CANH/L、A/B、UART TX/RX | ESD 损坏、终端错误、方向控制错误、超时 |
| 存储 | 3V3、SPI | 参数、校准、故障日志 | W25Q64 | storage service、settings、blackbox | SPI、CS、3V3 | 擦写失败、掉电损坏、日志不可导出 |
| HMI | GPIO/I2C/PWM | LED、蜂鸣器、OLED、按键 | SSD1306、LED、buzzer | diagnostic service、shell | I2C、LED、buzzer、key | 状态不可见、按键误触发 |
| 工厂测试 | 测试夹具、boot/test mode | 通道自检、校准、日志导出 | 测试点、loopback 夹具 | factory_test_app | 电源轨、接口 loopback、电机点动 | 测试覆盖不足、夹具接触不良、误进入运行模式 |

## 安全关键契约

| 契约 | 要求 |
| --- | --- |
| 急停 | 必须能独立触发安全停车；不能只依赖 host、ROS2 或正常控制任务 |
| 电机使能 | 必须有 MCU 可控关闭路径，并在 fault 状态默认禁止 |
| 电源采样 | 电池电压、电流、温度必须进入 safety service，遥测频率不能影响安全采样 |
| 通信命令 | host 命令只能表达目标或模式请求，最终执行由 MCU 安全状态机裁决 |
| 故障恢复 | 严重故障后必须显式清除和人工确认，不能自动恢复电机输出 |

## Bring-up 契约

| 阶段 | 必须验证 | 退出条件 |
| --- | --- | --- |
| 电源 | 空载电压、负载压降、DCDC 温升、ADC 读数 | 所有电源轨稳定且测试点可访问 |
| MCU | SWD、UART shell、reset、boot mode | 固件可下载、日志可见、救援路径可用 |
| 传感 | IMU WHOAMI、时间戳、编码器计数方向 | 数据稳定且坐标系记录完成 |
| 运动 | 低占空比点动、方向、编码器闭环 | 电机可控且安全关闭有效 |
| 通信 | USB heartbeat、CAN/RS485 loopback | 至少两条通路可复现 |
| 安全 | 急停、低压、过流/堵转模拟、通信超时 | 所有故障进入 fault 或受控停车 |

## Done When

- 每个模块都有明确硬件输入、输出和固件服务归属。
- 每个安全关键模块都有测试点或故障注入入口。
- 工厂测试模式与正常平衡应用职责分离。
- V1 原理图评审可以按本页逐项签核。
