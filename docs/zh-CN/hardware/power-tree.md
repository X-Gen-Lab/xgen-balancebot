# 电源树

V1 电源树要同时满足平衡控制、通信调试和安全停车。

## 建议结构

```text
Battery 3S/4S
  -> input protection (fuse, reverse protection, TVS, e-stop)
  -> motor power rail (12V nominal)
  -> 5V rail (logic / peripherals)
  -> 3.3V rail (MCU / sensors / logic)
```

## 轨道职责

| 电源轨 | 作用 | 备注 |
| --- | --- | --- |
| BAT | 电池输入 | 3S/4S 锂电 |
| VMOT / 12V | 电机供电 | 受急停和驱动使能控制 |
| 5V | 外设和中间层供电 | USB、显示、模块、部分传感器 |
| 3.3V | MCU、IMU、逻辑 | 核心数字电源 |

## 采样与保护

- 电池电压采样必须带分压、滤波和输入保护。
- 电流采样建议放在系统侧，必要时再预留电机侧扩展点。
- 温度采样优先覆盖电源区和电机驱动区。
- 低压和过流阈值应可配置，默认值由文档定义并在 factory test 中复核。

## 设计提醒

- 产品版主 3.3V 不使用 AMS1117。
- DCDC 噪声源要远离 IMU 和模拟采样区。
- 电机电源回路和逻辑地回路要明确规划。
- 急停应优先切断电机有效输出路径，并同步让驱动进入禁止态。

