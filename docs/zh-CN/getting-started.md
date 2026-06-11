# 快速开始

本仓库首版以文档和骨架为主，先建立 BalanceBot-X 的系统边界。

## 本地文档

安装 MkDocs Material 后可启动文档站点：

```powershell
pip install mkdocs-material
mkdocs serve
```

生成静态站点：

```powershell
mkdocs build
```

## 推荐阅读顺序

1. [系统架构](architecture/index.md)
2. [V1 canonical 控制板](hardware/v1-canonical-board.md)
3. [电源系统](hardware/power-system.md)
4. [固件设计](firmware/index.md)
5. [平衡闭环](control/balance-loop.md)
6. [安全设计](safety/index.md)
7. [验证计划](validation/index.md)

## 当前状态

当前阶段是 M0/M1：建立仓库、文档站点、目录骨架和 V1 技术方案。实际驱动、PCB 和 ROS2 package 后续按验证节奏加入。

