# 系统总览

BalanceBot-X 的 V1 系统由五个主要域组成：

| 域 | 内容 | 目标 |
| --- | --- | --- |
| 电源域 | 电池输入、电源轨、保护、采样 | 稳定供电并可诊断 |
| 控制域 | IMU、编码器、电机、PID | 实现可重复的平衡闭环 |
| 通信域 | USB-C、CAN FD、RS485、UART | 支持调试、控制和遥测 |
| 安全域 | 急停、低压、过流、过温、watchdog | 异常时进入受控停车 |
| 测试域 | 测试点、工厂模式、日志、校准 | 支持 bring-up 和量产测试 |

## 数据流

```text
IMU + encoder + battery/current
        |
sensor and driver layer
        |
state estimation + safety monitor
        |
balance control + motor service
        |
PWM output + brake/disable path
```

通信数据流：

```text
ROS2/tool -> Linux host bridge -> xgen-link -> MCU comm service
MCU telemetry -> xgen-link -> Linux host bridge -> ROS2/tool/log
```

