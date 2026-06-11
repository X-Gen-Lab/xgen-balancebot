# 平衡闭环

V1 平衡闭环建议采用固定周期控制任务。

## 建议频率

| 环节 | 初始目标 |
| --- | --- |
| IMU 采样 | 500 Hz - 1 kHz |
| 姿态融合 | 200 Hz - 500 Hz |
| 平衡控制 | 200 Hz - 500 Hz |
| 遥测上报 | 20 Hz - 100 Hz |
| 安全监控 | 100 Hz 以上，严重故障可中断触发 |

具体数值以后续实测为准，但文档和测试必须记录实际频率、抖动和最坏响应时间。

## 控制路径

```text
IMU + encoder
    -> state estimation
    -> balance PID
    -> velocity correction
    -> motor command limit
    -> safety gate
    -> PWM output
```

