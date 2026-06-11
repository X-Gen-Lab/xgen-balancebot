# V1 工程文件结构

这份文档说明 `hardware/v1-canonical-board/` 如何承载后续原理图、PCB、BOM 和 release 文件。它的目标是把硬件文档中的合同落实到仓库里的工程文件结构。

## 目录结构

```text
hardware/v1-canonical-board/
├── README.md
├── board-contract.md
├── schematic/
│   ├── README.md
│   ├── page-plan.md
│   ├── net-naming.md
│   ├── signal-inventory.md
│   ├── sheet-net-draft.md
│   └── review-record-template.md
├── pcb/
│   ├── README.md
│   └── layout-constraints.md
├── bom/
│   ├── README.md
│   └── critical-parts.md
└── release/
    ├── README.md
    └── release-manifest.md
```

## 文件职责

| 文件 | 职责 |
| --- | --- |
| `board-contract.md` | 板级冻结范围、未冻结范围和权威文档引用 |
| `schematic/page-plan.md` | 原理图页表和每页评审重点 |
| `schematic/net-naming.md` | 网络命名规则，连接原理图、PCB、固件和工厂测试 |
| `schematic/signal-inventory.md` | V1 第一版信号清单，连接接口矩阵、原理图、固件和测试 |
| `schematic/sheet-net-draft.md` | 每张原理图页的 owned / imported / exported 网络草案 |
| `schematic/review-record-template.md` | 原理图评审记录模板 |
| `pcb/layout-constraints.md` | PCB 版图局部约束和 layout gate |
| `bom/critical-parts.md` | 关键器件类别、替代规则和 release 要求 |
| `release/release-manifest.md` | 制造 release 包清单和签核表 |

## 工程流转

1. 先确认 `board-contract.md` 没有和文档站冲突。
2. 按 `schematic/page-plan.md` 拆分原理图页。
3. 按 `schematic/net-naming.md` 命名安全、电源、运动、通信和测试网络。
4. 用 `schematic/signal-inventory.md` 建立第一版信号清单。
5. 用 `schematic/sheet-net-draft.md` 确认跨页连接。
6. 用 `schematic/review-record-template.md` 记录原理图评审结论。
7. 用 `pcb/layout-constraints.md` 指导 PCB 初版布局。
8. 用 `bom/critical-parts.md` 逐项确认关键器件。
9. 用 `release/release-manifest.md` 收敛制造、装配和测试交付物。

## 与文档站关系

- 文档站负责解释设计意图、评审标准和系统边界。
- `hardware/v1-canonical-board/` 负责承载真实工程文件和 release 记录。
- 如果工程文件与文档站冲突，必须在进入 layout 或制造 release 前关闭冲突。

## 当前状态

| 区域 | 状态 |
| --- | --- |
| board contract | 已建立 |
| schematic source | 待创建，页表、命名规则和网络草案已建立 |
| PCB source | 待创建 |
| BOM export | 待创建 |
| release package | 待填充 |

## Done When

- 原理图、PCB、BOM 和 release 文件都有明确落点。
- 工程文件能回溯到硬件文档中的合同和评审门禁。
- 后续创建 EDA 工程时不需要重新发明目录结构。
