# 测试点布局草图

这份草图描述 V1 canonical 控制板上测试点应该如何分区和布置。它不定义最终 PCB 外形，但定义测试点必须能覆盖的对象、优先级和访问方式。

## 布置原则

1. 高压/大电流测试点与弱信号测试点分区。
2. 安全输入测试点必须可独立触达。
3. 关键通信测试点必须可夹具访问。
4. IMU 相关测试点靠近传感器区，但远离 DCDC。
5. 工厂测试点优先于装饰性 HMI。

## 分区草图

```text
 [Power In]   [Motor L]      [MCU / IMU]      [Motor R]   [Comm]
     |            |               |               |          |
  BAT/VBAT     PWM/ENC         SPI/INT/ADC      PWM/ENC   USB/CAN/RS485
     |            |               |               |          |
 [Factory TP] -- [Safety TP] -- [Debug TP] -- [Factory TP] -- [Host TP]
```

## 测试点分类

| 类别 | 必需测试点 | 说明 |
| --- | --- | --- |
| 电源类 | BAT+, BAT-, VMOT, 5V, 3V3, GND | 先验证供电再上电机 |
| 安全类 | E-stop, fault, watchdog observe | 必须可单独触发和观测 |
| 控制类 | NRST, BOOT0, SWDIO, SWCLK, debug UART | 救援和下载入口 |
| 传感类 | IMU SPI, IMU INT, ADC sense | 采样与中断验证 |
| 运动类 | PWM, DIR, EN, FAULT, ENC_A/B | 电机和编码器验证 |
| 通信类 | USB D+/D-, CANH/CANL, RS485 A/B, UART TX/RX | loopback 与方向控制 |
| 存储类 | Flash CS/SCK/MISO/MOSI | 读写和擦除验证 |

## 访问等级

| 等级 | 含义 | 典型对象 |
| --- | --- | --- |
| P0 | 必须外露 | 电源、安全、救援 |
| P1 | 应外露 | IMU、编码器、电机、通信 |
| P2 | 可夹具接触 | Flash、扩展 ADC、扩展 GPIO |
| P3 | 可选 | HMI、状态灯、蜂鸣器 |

## 测试点间距与形态

- P0/P1 测试点应支持探针或弹针夹具接触。
- 连续高速信号要预留更稳定的接触形态。
- 电源和安全点应有清晰丝印或网名标识。
- 同类测试点应成组，便于工厂和 bring-up。

## 评审关注

- 是否存在只能靠拆件才能测的关键网络。
- 是否存在安全输入被藏到不可触达区域的风险。
- 是否存在调试口和电源口彼此遮挡的问题。
- 是否存在工厂夹具无法稳定接触的细长飞线风险。

## 与 bring-up 的关系

| 阶段 | 需要的测试点 |
| --- | --- |
| 电源上电 | BAT, VMOT, 5V, 3V3, GND |
| MCU 启动 | NRST, BOOT0, SWDIO, SWCLK, debug UART |
| 传感器验证 | IMU SPI, IMU INT, ADC |
| 运动验证 | PWM, DIR, EN, FAULT, ENC_A/B |
| 通信验证 | USB, CAN, RS485, UART |
| 工厂测试 | Flash, logs, fault, loopback |

## Done When

- 测试点分区足以支持一次样机 bring-up。
- 工厂测试和调试路径不互相抢占。
- 安全相关节点都有直接可测入口。
- 测试点布局可以作为 PCB 评审输入，而不是临时补丁。
