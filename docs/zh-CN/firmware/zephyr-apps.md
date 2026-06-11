# Zephyr 应用

首版定义三个应用入口。

| 应用 | 用途 |
| --- | --- |
| `balance_app` | 正常平衡控制和遥测 |
| `shell_app` | 调试、参数、诊断 |
| `factory_test_app` | 工厂测试、校准、硬件 bring-up |

## 先读文档

- [Zephyr 应用模型](app-model.md)
- [服务层](services.md)
- [驱动层](drivers.md)

## 任务模型

建议任务：

- IMU sampling task。
- Encoder update path。
- Control loop task。
- Safety monitor task。
- Communication task。
- Diagnostic/log task。

控制环和安全监控必须有明确优先级。通信任务不能阻塞控制环。

## 约束

- 三个应用都要默认进入安全禁止态。
- `balance_app` 是首个完整控制路径，其他应用不能偷用它的控制状态。
- `factory_test_app` 的测试逻辑必须和正常运行逻辑分离。
- 任何应用都不能让 host 直接绕过 safety gate。
