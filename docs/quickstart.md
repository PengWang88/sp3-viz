# 快速开始

## 安装依赖

```bash
cd /home/project/sp3-viz
pip install -r requirements.txt
```

## 使用示例

### 1. 基本用法

```bash
cd /home/project/sp3-viz
python src/main.py data/example.sp3
```

### 2. 只显示 GPS 卫星

```bash
python src/main.py data/example.sp3 --system GPS
```

### 3. 显示地面轨迹

```bash
python src/main.py data/example.sp3 --type track
```

### 4. 显示钟差曲线

```bash
python src/main.py data/example.sp3 --type clock
```

### 5. 指定特定卫星

```bash
python src/main.py data/example.sp3 --prns G01 G02 G03
```

### 6. 保存图片

```bash
python src/main.py data/example.sp3 --output orbit.png
```

## 下载 SP3 数据

从 IGS 下载示例数据:

```bash
wget https://files.igs.org/pub/data/2025/20250201/igs20250.sp3.Z -O data/igs20250.sp3.Z
uncompress data/igs20250.sp3.Z
```

## API 使用

```python
from src.sp3_parser import SP3Parser
from src.visualizer import OrbitVisualizer

# 解析 SP3 文件
parser = SP3Parser()
sp3_data = parser.parse('data/example.sp3')

# 可视化
viz = OrbitVisualizer()
viz.print_summary(sp3_data)
viz.plot_orbit_3d(sp3_data, prns=['G01', 'G02'])
```
