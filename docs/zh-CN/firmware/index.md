# 固件设计

BalanceBot-X 固件以 Zephyr 为主线，采用应用、服务、驱动、中间件分层。

```text
app
services
drivers
middleware
Zephyr + board support
```

## 分层职责

| 层 | 职责 |
| --- | --- |
| app | balance、shell、factory test 等入口 |
| services | motor、imu、battery、comm、safety、storage、diagnostic |
| drivers | 具体外设适配 |
| middleware | PID、滤波、运动学、黑匣子、协议消息语义 |

通用 Zephyr 平台能力应沉淀到 `xgen-zephyr-platform`。本仓库只保留 BalanceBot-X 应用集成相关内容。

## 先读入口

- [Zephyr 应用模型](app-model.md)
- `firmware/app/balance_app`
- `firmware/app/shell_app`
- `firmware/app/factory_test_app`
