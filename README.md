# SP3-Viz

精密星历文件（SP3）读取与可视化工具

## 功能

- SP3 文件格式解析（支持 GNSS 多系统）
- 卫星轨道 3D 可视化
- 轨道误差分析

## 安装

```bash
pip install -r requirements.txt
```

## 使用

```bash
python src/main.py data/example.sp3
```

## 项目结构

```
sp3-viz/
├── src/
│   ├── sp3_parser.py    # SP3 文件解析
│   ├── visualizer.py     # 可视化模块
│   └── main.py           # 主程序
├── tests/                # 测试文件
├── data/                 # 示例数据
└── docs/                 # 文档
```
