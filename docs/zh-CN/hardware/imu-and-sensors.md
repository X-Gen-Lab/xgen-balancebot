# IMU 与传感器

IMU 是平衡控制的核心传感器，V1 以 SPI IMU 为主。

## IMU

推荐器件：

- ICM-42688-P。
- BMI088。
- MPU6050 仅作为低成本验证选项。

接口要求：

- SPI 优先。
- 预留 I2C。
- 预留 INT 引脚。
- 远离 DCDC、电机驱动和大电流回路。
- 固定安装方向，文档记录坐标系。

## 扩展传感器

V1 只保留接口，后续逐步接入：

- TOF：VL53L1X。
- 气压计：BMP280。
- 磁力计：QMC5883L。
- 温湿度：SHT30。
- 光照：BH1750。

## 校准

IMU 零偏、安装方向、电机振动影响和温漂需要进入 bring-up checklist。校准结果应保存到外部 Flash 或 Zephyr settings。

