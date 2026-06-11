# 接口模型

## Topic 方向

建议后续 ROS2 bridge 提供：

- `balancebot/telemetry/imu`
- `balancebot/telemetry/encoder`
- `balancebot/telemetry/battery`
- `balancebot/telemetry/motor`
- `balancebot/state/fault`
- `balancebot/cmd/velocity`

## Service 方向

- enable。
- disable。
- clear fault。
- set parameter。
- get diagnostic summary。

## 约束

ROS2 接口是上层软件接口，不等同于 MCU 内部安全接口。任何 ROS2 命令都可能被 MCU 拒绝。

