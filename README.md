# Battery OpenHTF Demo

## 项目简介

这是一个基于 **OpenHTF** 的本地电池测试流程示例项目，使用模拟数据演示电池测试工步编排、阈值判定和结果导出。

项目当前面向 **Linux / WSL2** 本地环境运行，不依赖真实硬件。重点在于用清晰的工程结构表达测试流程，而不是复现完整工业现场系统。

## 功能概览

当前示例流程包含以下测试工步：

1. 测试站初始化
2. 开路电压检测
3. 充电步骤
4. 放电步骤
5. 温度检测
6. 最终判定
7. 测试结果导出

内置三种模拟场景：

- `normal`
- `over_temp`
- `low_voltage`

## 项目结构

```text
battery-openhtf-demo/
  README.md
  requirements.txt
  run_test.py
  battery_demo/
    criteria.py
    plugs/
      mock_battery.py
    phases/
      station_setup.py
      read_ocv.py
      charge_step.py
      discharge_step.py
      temperature_check.py
      final_judgement.py
      export_report.py
  docs/
  sample_output/
```

## 核心设计

### Phase 层

每个测试步骤都实现为独立的 OpenHTF phase，便于维护、扩展和复用。

### Criteria 层

[`battery_demo/criteria.py`](./battery_demo/criteria.py) 统一管理电压、电流、温度等阈值，避免判定逻辑分散在不同工步中。

### Plug 层

[`battery_demo/plugs/mock_battery.py`](./battery_demo/plugs/mock_battery.py) 负责模拟设备行为，并导出本次测试的摘要结果与遥测数据。

## 环境要求

- Python 3.10+
- 推荐 Linux 或 WSL2

## 安装依赖

将依赖安装到项目本地目录：

```bash
cd ~/battery-openhtf-demo
python3 -m pip install --target .packages --break-system-packages -r requirements.txt
```

## 运行方法

运行正常场景：

```bash
cd ~/battery-openhtf-demo
python3 run_test.py --scenario normal
```

运行异常场景：

```bash
python3 run_test.py --scenario over_temp
python3 run_test.py --scenario low_voltage
```

可选参数：

- `--dut-id`：指定逻辑设备编号
- `--output-root`：指定输出目录

## 输出结果

每次运行都会在 `sample_output/<run_id>/` 下生成一个独立目录。

输出文件包括：

- `record.json`：OpenHTF 原始测试记录
- `summary.json`：简要测试结果摘要
- `telemetry.csv`：按工步导出的测量数据

当前预期结果：

- `normal` -> `PASS`
- `over_temp` -> `FAIL`
- `low_voltage` -> `FAIL`

## 流程示意

```text
开始
  -> 测试站初始化
  -> 读取开路电压
  -> 执行充电步骤
  -> 执行放电步骤
  -> 执行温度检测
  -> 汇总并做最终判定
  -> 导出结果摘要与遥测数据
结束
```

## 说明

- 当前版本仅使用模拟数据。
- 本项目是轻量级工程示例，不是生产级电池测试系统。
- 现有结构便于后续将 mock plug 替换为真实串口、CAN、SCPI 或厂商 SDK 接口。

## 后续扩展方向

- 增加更多电池异常场景
- 接入真实硬件适配层
- 增加导出结果的自动回归校验
- 扩展报告展示和可视化能力
