# BalanceBot-X

BalanceBot-X is the modular robot MCU control platform for X-Gen-Lab.

The current source of truth is the Chinese documentation under `docs/zh-CN`. English documentation starts with this overview and will be expanded after the Chinese architecture, hardware, firmware, control, safety, and validation notes stabilize.

## Confirmed Direction

| Item | Decision |
| --- | --- |
| Repository | `xgen-balancebot` |
| Project name | BalanceBot-X |
| V1 MCU | STM32H743 / STM32H750 |
| RTOS | Zephyr |
| Device link | Reuse `xgen-link` |
| Role | Robot integration repository |

## Scope

BalanceBot-X connects motor control, IMU-based balance, encoders, power monitoring, safety, diagnostics, factory test, Linux host bridging, and ROS2 boundaries.

