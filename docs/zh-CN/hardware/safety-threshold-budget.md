# 安全阈值与实时预算

这份文档定义 V1 安全链路的初始阈值、响应时间和验证口径。这里的数值是工程起点，用于原理图、固件和工厂测试对齐；最终产品值必须根据实测电池、电机、驱动器、散热和结构结果复核。

## 目标

- 让安全事件不只停留在名称层面，而是能进入采样、状态机和测试流程。
- 让硬件采样点、固件阈值和工厂测试判定使用同一套预算。
- 让 host / ROS2 命令无法绕过 MCU safety gate。
- 让 V1 bring-up 时能尽早发现安全链路缺口。

## 阈值原则

- 阈值分为 `warn`、`limit`、`fault` 三层。
- `warn` 只记录和上报，不应立即切断。
- `limit` 降低输出能力或进入受控停车。
- `fault` 禁止电机输出，需要显式清除和人工确认。
- 所有数值必须可配置，并能导出当前配置。

## 电池电压阈值

| 项目 | 初始建议 | 行为 |
| --- | --- | --- |
| 单节 warn | 3.5 V / cell | 上报低压预警，限制高占空动作 |
| 单节 limit | 3.3 V / cell | 进入降级或受控停车 |
| 单节 fault | 3.1 V / cell | 禁止继续平衡输出 |
| 3S warn / limit / fault | 10.5 V / 9.9 V / 9.3 V | 按 3S 电池判定 |
| 4S warn / limit / fault | 14.0 V / 13.2 V / 12.4 V | 按 4S 电池判定 |

> V1 不替代 BMS。这里的阈值只用于控制板安全策略和日志记录。

## 电流与堵转阈值

| 项目 | 初始建议 | 行为 |
| --- | --- | --- |
| 连续电流 | `I_CONT`，来自电机和驱动热设计 | 超过后限功率 |
| 峰值电流 | `I_PEAK`，来自驱动和保险设计 | 短时允许，必须计时 |
| 过流 fault | `I_FAULT = min(driver_limit, fuse_limit, wiring_limit)` | 立即关断或受控停车 |
| 堵转判定 | 高电流 + 编码器速度低于阈值持续 `T_STALL` | fault 或限流停车 |
| 堵转初始时间 | 200 ms - 500 ms | bring-up 后按实测调整 |

## 温度阈值

| 区域 | warn | limit | fault |
| --- | --- | --- | --- |
| 电源区 NTC | 60 C | 70 C | 85 C |
| 电机驱动区 | 70 C | 85 C | 由器件保护或热设计决定 |
| MCU / 传感区 | 60 C | 75 C | 85 C |

> 温度阈值必须结合 PCB 铜皮、外壳散热、环境温度和电机负载实测复核。

## 通信与控制超时

| 项目 | 初始建议 | 行为 |
| --- | --- | --- |
| host command timeout | 200 ms - 500 ms | 退出 active command，进入停车策略 |
| telemetry gap warn | 1 s | 上报链路异常 |
| factory command timeout | 1 s - 2 s | 停止当前工厂动作 |
| IMU sample gap | 超过 2 个采样周期 | 标记 IMU 数据异常 |
| encoder no-update | 控制周期内无有效变化且存在运动命令 | 进入一致性检查 |

## 响应时间预算

| 事件 | 目标响应 | 路径 |
| --- | --- | --- |
| 急停 | <= 50 ms | 硬件输入 / EXTI -> safety gate -> motor disable |
| 驱动 fault | <= 50 ms | FAULT input -> safety gate -> motor disable |
| watchdog reset 后启动 | 电机默认禁能 | reset default -> self-test -> explicit unlock |
| 通信超时 | <= 1 个 timeout 周期 | comm service -> controlled stop |
| 低压 / 过温 | <= 100 ms - 500 ms | ADC / NTC sample -> safety state |
| IMU 无效 | <= 2 - 5 个控制周期 | sample validity -> balance output inhibit |

## 采样频率预算

| 采样项 | 目标频率 |
| --- | --- |
| IMU | 500 Hz - 1 kHz |
| 状态估计 / 控制 | 200 Hz - 500 Hz |
| 编码器更新 | 与控制周期同步或更高 |
| 电池 / 电流 / 温度安全采样 | >= 100 Hz，温度可降频但必须滤波 |
| 遥测上报 | 20 Hz - 100 Hz |
| 安全状态机 | >= 100 Hz，事件输入可中断触发 |

## 工厂测试判定

- 工厂测试必须能读取当前阈值配置。
- 低压、过流、过温、急停、通信超时都必须有模拟或注入路径。
- 任一 `fault` 后电机不得自动重新使能。
- 清除 fault 必须记录清除来源、版本和时间。

## 原理图影响

- VBAT、current、NTC 必须进入可校准采样链路。
- 急停、driver fault、watchdog reset 必须可观测。
- 电机 EN 必须能被 safety gate 可靠关闭。
- 测试点必须覆盖安全输入和关键采样节点。

## 与其他文档关系

- [安全与保护](safety-and-protection.md)
- [电源树](power-tree.md)
- [电机系统](motor-system.md)
- [调试与工厂测试](debug-and-factory-test.md)
- [V1 最终验收](v1-final-acceptance.md)

## Done When

- 每个安全事件都有初始阈值、响应预算和验证路径。
- 固件配置、工厂测试和最终验收可以引用同一套预算。
- 阈值仍可实测调整，但不会影响安全链路架构。
