# ADR 0001: BalanceBot-X 仓库边界

## Status

Accepted

## Context

`xgen-balancebot` 最初可以被理解为两轮平衡车项目，但 X-Gen-Lab 需要一个能连接 MCU、RTOS、Linux、ROS2 和机器人系统的真实集成目标。

## Decision

对外项目名采用 BalanceBot-X，仓库名保持 `xgen-balancebot`。本仓库定位为模块化机器人 MCU 控制平台的集成仓库。

V1 采用 STM32H743/H750 canonical 控制板，优先验证有刷直流电机、编码器、IMU、Zephyr、xgen-link、Linux host 和 ROS2 边界。

## Consequences

- 平衡车是首个应用场景，不是唯一目标。
- 不在 V1 同时实现多个 MCU 家族。
- 不重写 `xgen-link`。
- 不替代 `xgen-zephyr-platform`。
- 不在首版实现完整 ROS2 package、视觉 AI 或自主导航。

