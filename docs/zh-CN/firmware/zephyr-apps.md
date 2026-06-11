# Zephyr 应用

首版定义三个应用入口。

| 应用 | 用途 |
| --- | --- |
| `balance_app` | 正常平衡控制和遥测 |
| `shell_app` | 调试、参数、诊断 |
| `factory_test_app` | 工厂测试、校准、硬件 bring-up |

## 任务模型

建议任务：

- IMU sampling task。
- Encoder update path。
- Control loop task。
- Safety monitor task。
- Communication task。
- Diagnostic/log task。

控制环和安全监控必须有明确优先级。通信任务不能阻塞控制环。

