# Linux Host 角色

Linux host 可以是 Jetson、树莓派或工控机。

## V1 角色

- 设备发现和连接。
- `xgen-link` 数据转发。
- 日志采集。
- 参数读写工具入口。
- ROS2 bridge 进程宿主。

## 非职责

- 不承担实时平衡控制。
- 不直接输出 PWM。
- 不绕过 MCU safety gate。
- 不作为唯一故障判断来源。

