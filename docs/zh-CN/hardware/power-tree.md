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

## 详细电源路径

```text
BAT+
  -> fuse / resettable fuse
  -> reverse protection
  -> TVS / surge clamp
  -> e-stop controlled motor enable path
  -> VMOT/12V motor rail
  -> buck 5V rail
  -> buck/LDO post-regulated 3V3 rail

BAT sense
  -> divider
  -> RC filter
  -> ADC protection
  -> MCU ADC safety sample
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

## 设计约束

- 12V/VMOT 可以随电池电压变化，但必须有欠压和过流判定入口。
- 5V 供 USB、显示、部分外设和模块扩展，不应承载电机功率负载。
- 3V3 供 MCU、IMU、Flash 和逻辑接口，必须优先保证噪声和压降。
- 电池电压、电流、温度采样进入安全闭环，不能只作为遥测。
- 电源测试点必须能在工厂测试和 bring-up 中安全触达。

## 评审要点

| 项目 | 问题 |
| --- | --- |
| 输入保护 | 反接、浪涌、保险丝和急停路径是否完整 |
| 负载分配 | 电机、外设、MCU 电源是否分域清晰 |
| 采样路径 | 分压、滤波、ADC 保护和采样周期是否明确 |
| 噪声控制 | DCDC、电机回流和 IMU/ADC 区域是否隔离 |
| 测试入口 | BAT、VMOT、5V、3V3、GND 是否有可访问测试点 |

## Done When

- 每条电源轨都有供电对象、保护策略、采样入口和测试点。
- 欠压、过流、过温阈值能进入固件配置或工厂校准流程。
- 急停能让电机输出进入禁止或受控停车状态。
