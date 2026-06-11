# OpenHTF 电池测试 Demo 流程图与结构图

这份文档用于快速理解项目的 **测试流程**、**模块结构** 和 **数据流向**。  
如果你的 Markdown 预览器支持 `Mermaid`，图会直接渲染；如果不支持，也可以直接阅读下方文字说明。

## 1. 项目整体定位

这个项目是一个 **本地可运行的电池测试工步自动化 demo**，目标不是复现工业现场系统，而是证明以下能力：

- 能把测试需求拆成标准化工步
- 能做自动 pass/fail 判定
- 能覆盖正常场景和异常场景
- 能输出结构化测试结果
- 能为后续真实硬件接入预留接口

---

## 2. 测试流程图

```mermaid
flowchart TD
    A[开始运行 run_test.py] --> B[选择场景 scenario]
    B --> C[配置 MockBatteryPlug]
    C --> D[station_setup<br/>测试站初始化]
    D --> E[read_ocv<br/>读取开路电压]
    E --> F[charge_step<br/>执行充电工步]
    F --> G[discharge_step<br/>执行放电工步]
    G --> H[temperature_check<br/>执行温度检查]
    H --> I[final_judgement<br/>汇总并判定 PASS/FAIL]
    I --> J[export_report<br/>导出 JSON/CSV 结果]
    J --> K[结束]
```

### 说明

- `run_test.py` 是项目入口，负责选择场景、准备输出目录、组装测试流程。
- 每个 `phase` 都对应一个具体测试工步。
- `final_judgement` 会根据前面各项测量结果得出最终 `PASS/FAIL`。
- `export_report` 负责输出 `record.json`、`summary.json`、`telemetry.csv`。

---

## 3. 场景判断图

```mermaid
flowchart TD
    A[选择测试场景] --> B{scenario}
    B -->|normal| C[正常工况]
    B -->|over_temp| D[温度超阈值]
    B -->|low_voltage| E[开路/放电电压偏低]

    C --> F[预期结果: PASS]
    D --> G[预期结果: FAIL]
    E --> H[预期结果: FAIL]
```

### 说明

- `normal`
  - 所有关键测量值都在阈值范围内
- `over_temp`
  - 温度超出上限，最终判定失败
- `low_voltage`
  - 开路电压或放电截止电压偏低，最终判定失败

这个设计的重点是：**不仅验证正常路径，也验证异常路径**，更贴近可靠性测试思路。

---

## 4. 项目结构图

```mermaid
flowchart LR
    A[run_test.py<br/>项目入口] --> B[battery_demo/criteria.py<br/>阈值规则]
    A --> C[battery_demo/plugs/mock_battery.py<br/>设备模拟层]
    A --> D[battery_demo/phases/<br/>测试工步层]

    D --> D1[station_setup]
    D --> D2[read_ocv]
    D --> D3[charge_step]
    D --> D4[discharge_step]
    D --> D5[temperature_check]
    D --> D6[final_judgement]
    D --> D7[export_report]

    C --> E[sample_output/<run_id>/]
    D7 --> E
    E --> E1[record.json]
    E --> E2[summary.json]
    E --> E3[telemetry.csv]
```

### 说明

- `run_test.py`
  - 入口脚本，负责把各个模块串起来
- `criteria.py`
  - 集中管理阈值范围
- `mock_battery.py`
  - 模拟设备接口和测试数据
- `phases/`
  - 具体的测试工步实现
- `sample_output/`
  - 测试结果输出目录

---

## 5. 核心分层结构图

```mermaid
flowchart TD
    A[测试工步层 Phase] --> B[判定规则层 Criteria]
    A --> C[设备访问层 Plug]

    A1[station_setup] --> A
    A2[read_ocv] --> A
    A3[charge_step] --> A
    A4[discharge_step] --> A
    A5[temperature_check] --> A
    A6[final_judgement] --> A
    A7[export_report] --> A

    B1[电压阈值] --> B
    B2[电流阈值] --> B
    B3[温度阈值] --> B

    C1[MockBatteryPlug] --> C
    C2[后续真实串口/BMS/仪器接口] --> C
```

### 说明

这个项目最重要的设计点就是三层解耦：

1. **Phase 层**
   - 负责描述测试流程和工步顺序
2. **Criteria 层**
   - 负责集中管理阈值和判定标准
3. **Plug 层**
   - 负责设备访问和数据来源

这三层拆开以后，后续如果要接真实硬件，只需要重点替换 `Plug` 层，而不是重写整个测试流程。

---

## 6. 数据流向图

```mermaid
flowchart LR
    A[MockBatteryPlug<br/>提供电压/电流/温度] --> B[各个 Phase 读取数据]
    B --> C[Measurement 记录测量值]
    C --> D[Criteria 阈值判定]
    D --> E[final_judgement 汇总]
    E --> F[summary.json]
    E --> G[telemetry.csv]
    E --> H[record.json]
```

### 说明

数据流的关键路径是：

- `Plug` 提供原始测试数据
- `Phase` 消费数据并写入 `Measurement`
- `Criteria` 负责阈值判断
- `final_judgement` 给出最终结论
- `export_report` 输出结构化结果

---

## 7. 面试时怎么利用这份图

建议你按这个顺序讲：

1. 先打开 **测试流程图**
   - 讲清楚整个测试流程顺序
2. 再讲 **核心分层结构图**
   - 讲清楚为什么要拆 `Phase / Criteria / Plug`
3. 最后讲 **数据流向图**
   - 说明数据怎么流动、怎么判定、怎么输出

这样讲会比直接从代码开始更容易让面试官快速理解你的项目。

---

## 8. 建议配合查看的文件

- `README.md`
- `application_materials.md`
- `battery_demo/plugs/mock_battery.py`
- `battery_demo/criteria.py`
- `battery_demo/phases/`

---

## 9. 一句话总结

如果只用一句话概括这套图想表达的内容：

> 这个项目把电池测试需求拆成了标准化测试工步，用 OpenHTF 的 `Phase + Measurement + Plug` 结构完成本地自动化验证，并为后续真实硬件接入预留了清晰的扩展路径。
