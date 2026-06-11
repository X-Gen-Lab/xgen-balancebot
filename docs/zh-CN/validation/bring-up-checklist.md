# Bring-up Checklist

## V0

- Zephyr hello/shell 可运行。
- IMU 可读并有稳定时间戳。
- 编码器计数方向正确。
- 电机低占空比点动可控。
- 急停能禁止电机。
- 电池电压采样可读。
- Host 能接收 heartbeat。

## V1

- 所有电源轨电压正确。
- SWD、UART、USB-C 可用。
- CAN 或 RS485 至少一条链路可用。
- IMU 中断可用。
- 编码器计数无明显丢脉冲。
- 电机输出经过 safety gate。
- 故障日志可导出。

