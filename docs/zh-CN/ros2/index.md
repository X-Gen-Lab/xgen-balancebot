# ROS2 边界

ROS2 是 BalanceBot-X 的高级机器人软件边界。V1 只定义接口模型，不实现完整 ROS2 package。

## 原则

- ROS2 发布高级命令。
- MCU 保留最终安全裁决权。
- ROS2 订阅遥测和诊断。
- Host bridge 负责 MCU 链路适配。

