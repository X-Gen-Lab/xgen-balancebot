# 驱动层

驱动层负责把具体外设适配到服务层。

## V1 驱动边界

- motor driver：PWM、方向、enable、brake。
- encoder driver：AB 相计数和速度估计输入。
- imu driver：SPI 读写、中断、数据就绪。
- current driver：INA226 或等价电流采样。
- display driver：SSD1306 状态显示。
- buzzer driver：故障提示。
- tof driver：扩展传感器预留。

## 约束

- ISR 保持短小，复杂处理下放到线程或 work queue。
- 驱动错误必须向服务层显式返回。
- 不在驱动层实现业务状态机。
- 不在 V1 首版写不可验证的半成品驱动。

