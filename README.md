# 异步系统调度策略性能研究

这是一个运筹学课程研究项目，用于探索并量化不同调度策略对异步系统性能指标（平均任务等待时间、系统吞吐量）的影响。

## 项目概述

本项目通过离散事件仿真模拟基于事件循环的异步系统，研究三种不同的调度策略在不同系统负载下的性能表现：

1. **FIFO (先进先出)** - 基准策略，按照任务到达顺序处理
2. **SPT (最短处理时间优先)** - 优先执行预估处理时间短的任务
3. **Priority (优先级调度)** - 根据任务优先级进行调度

## 核心模型

### 事件循环模型

项目模拟了基于 `epoll_wait` 的事件循环机制：

```python
while(true) {
    ready_handles = epoll_wait();
    for handle in ready_handles {
        executor_pool.execute(handle);
    }
}
```

### 性能指标

- **平均任务等待时间 (Average Task Wait Time)**: 任务从就绪到开始执行的平均等待时间
- **系统吞吐量 (Throughput)**: 单位时间内完成的任务数
- **系统负载 (System Load ρ)**: `ρ = λ / (c * μ)`，其中：
  - λ (lambda) = 任务平均到达率
  - μ (mu) = 任务平均服务率
  - c = 执行器线程数

## 项目结构

```
async_research/
├── main.py              # 主程序入口
├── utils.py             # 工具函数（系统负载计算）
├── task.py              # 任务模型和生成器
├── schedulers.py        # 三种调度策略实现
├── metrics.py           # 性能指标收集和计算
├── simulator.py         # 事件循环模拟器
├── experiment.py        # 实验配置和执行
├── tests/               # 测试文件
│   ├── test_utils.py
│   ├── test_task.py
│   ├── test_task_generator.py
│   ├── test_schedulers.py
│   ├── test_metrics.py
│   ├── test_simulator.py
│   └── test_experiment.py
├── prototype/           # 项目规划文档
│   ├── structure.yaml   # 代码结构规划
│   └── ...              # 各模块的测试规划
└── requirements.txt     # Python 依赖包
```

## 安装和设置

### 1. 创建虚拟环境

```bash
python3 -m venv .venv
source .venv/bin/activate  # Linux/Mac
# 或
.venv\Scripts\activate  # Windows
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 运行测试

```bash
pytest tests/ -v
```

## 使用方法

### 运行完整实验

```bash
python main.py
```

这将：
1. 在不同系统负载下运行三种调度策略的仿真
2. 收集平均任务等待时间数据
3. 生成对比折线图 `scheduling_comparison.png`

### 自定义实验配置

修改 `main.py` 中的 `ExperimentConfig` 参数：

```python
config = ExperimentConfig(
    arrival_rate=10.0,      # 基础到达率
    service_rate=5.0,       # 服务率
    num_executors=2,        # 执行器线程数
    load_range=(0.1, 0.9, 0.1),  # (最小负载, 最大负载, 步长)
    num_tasks=1000,         # 每个实验的任务数
    simulation_time=1000.0  # 最大仿真时间
)
```

### 单独使用模块

```python
from task import Task, TaskGenerator
from schedulers import fifo, spt, priority
from simulator import run_simulation

# 生成任务
generator = TaskGenerator(arrival_rate=10.0, service_rate=5.0)
tasks = [generator.generate_task(i*0.1) for i in range(100)]

# 运行仿真
metrics = run_simulation(
    tasks=tasks,
    scheduler=fifo(),
    num_executors=2,
    simulation_time=100.0
)

print(f"Average wait time: {metrics['average_wait_time']}")
```

## 输出结果

运行实验后会生成一个折线图，展示三种调度策略在不同系统负载下的平均任务等待时间对比：

- **X轴**: 系统负载 ρ (0 到 1+)
- **Y轴**: 平均任务等待时间
- **三条线**: 分别代表 FIFO、SPT 和 Priority 策略

## 依赖包

- `numpy>=1.24.0` - 数值计算和随机数生成
- `matplotlib>=3.7.0` - 数据可视化
- `scipy>=1.10.0` - 科学计算（用于统计分布）
- `pytest>=7.4.0` - 测试框架

## 理论背景

### 排队论

本项目基于排队论（Queueing Theory）的理论基础：

- **M/M/c 队列模型**: 泊松到达过程，指数服务时间，c 个服务器
- **Little's Law**: L = λW，其中 L 是系统中平均任务数，λ 是到达率，W 是平均等待时间
- **调度策略优化**: SPT 策略在理论上可以最小化平均等待时间

### 异步系统

- **事件循环**: 使用 `epoll_wait` 等待 I/O 就绪事件
- **非阻塞 I/O**: 避免线程阻塞，提高系统并发能力
- **任务调度**: 在就绪任务中选择下一个执行的任务

## 贡献

本项目是课程研究作业，用于学习和研究异步系统调度策略的性能影响。

## 许可证

本项目仅用于学术研究目的。

