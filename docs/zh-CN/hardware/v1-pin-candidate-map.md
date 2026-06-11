# V1 pin 候选映射

这份文档只给出 V1 canonical 控制板的 pin 级候选方向，不冻结最终封装引脚或 PCB 走线。它的作用是让 schematic 阶段能开始做资源归位，而不是在原理图评审时才临时猜 pin。

## 冻结边界

- 冻结到 STM32H743/H750 外设族和功能簇。
- 不冻结最终封装 ball/pin 编号。
- 不冻结连接器型号和 PCB 位置。
- 不冻结最终复用策略以外的细节分配。

## 候选分配原则

1. 电机闭环优先。
2. IMU 采样优先。
3. 安全输入独立优先。
4. 调试/救援路径不与安全关键路径竞争。
5. 外部 Flash、显示和扩展外设只用剩余资源。

## 控制域候选

| 功能 | 候选外设 | 说明 |
| --- | --- | --- |
| 主时钟 | HSE + LSE 备选 | 为控制环和 RTC 留稳定基准 |
| 复位 | NRST | 作为独立救援入口 |
| 启动模式 | BOOT0 + boot strap | 支持恢复刷机 |
| 救援串口 | USARTx | 至少一条独立 debug UART |
| 调试口 | SWDIO / SWCLK | 长期保留 |
| 看门狗 | IWDG / WWDG | 由安全状态机看门 |

## 运动域候选

| 功能 | 候选外设 | 说明 |
| --- | --- | --- |
| 左电机 PWM | TIM1/TIM8 CHx | 互补和刹车能力优先 |
| 右电机 PWM | TIM1/TIM8 CHx | 与左电机一致的时序模型 |
| 电机使能 | GPIO + EXTI 关联 | 能被安全状态机快速切断 |
| 电机故障输入 | GPIO/EXTI | 直接进入 fault latch |
| 左编码器 | TIM2/TIM3 encoder mode | 硬件计数优先 |
| 右编码器 | TIM2/TIM3 encoder mode | 与左侧对称 |
| 电流采样 | ADC + DMA | 固定周期，带滤波 |

## 传感域候选

| 功能 | 候选外设 | 说明 |
| --- | --- | --- |
| 主 IMU | SPI1 | 作为最优先实时链路 |
| IMU 中断 | EXTI line | 需要独立中断路由 |
| 外部 Flash | SPI2/SPI3 | 不得挤占 IMU 的实时资源 |
| 扩展 I2C | I2C1/I2C2 | 只承载低速外设 |
| 扩展 SPI | SPI2/SPI3 剩余路由 | 仅作为后续扩展 |

## 通信域候选

| 功能 | 候选外设 | 说明 |
| --- | --- | --- |
| USB-C CDC | USB OTG FS/HS | 默认 host bridge 入口 |
| CAN FD | FDCAN1/FDCAN2 | 至少保证一条可用 |
| RS485 | USART/UART + DE GPIO | 方向控制必须显式 |
| 日志/救援 UART | USART/UART | USB 故障时仍可用 |
| 工厂 shell | USART/UART 或 USB CDC | 但不能绕过 safety gate |

## 采样域候选

| 功能 | 候选外设 | 说明 |
| --- | --- | --- |
| 电池电压 | ADCx | 进入低压保护链路 |
| 总电流 | ADCx + 放大/采样 | 进入过流与堵转判断 |
| 温度 | ADCx/NTC | 进入过温保护链路 |
| 扩展模拟量 | ADCx | 仅在安全闭环之外使用 |

## 资源冲突预案

| 冲突 | 预案 |
| --- | --- |
| PWM 与调试串口冲突 | PWM 优先，UART 退让到备用 USART |
| IMU 与 Flash 冲突 | IMU 独占 SPI1，Flash 迁到 SPI2/SPI3 |
| 编码器与普通 Timer 冲突 | 编码器优先使用 encoder mode |
| 安全输入与 HMI 冲突 | 安全输入独立 EXTI，不与 HMI 共用 |
| USB 与救援口冲突 | 保留独立 UART + SWD |

## 评审输出

- 哪些外设族已足够进入 schematic。
- 哪些外设族需要保留备选。
- 哪些功能必须通过硬件约束独立实现。
- 哪些只是后续 PCB 或平台版扩展。

## Done When

- 原理图工程师可以直接拿这份表开始画候选分配。
- 资源分配表能和 [V1 外设资源分配](v1-resource-allocation.md) 一一对应。
- 任何冲突项都已经有预案，不需要在画图现场拍脑袋。
