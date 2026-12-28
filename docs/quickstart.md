# 快速开始

完整的参数说明、数据结构、已知限制与验证记录见仓库根目录的 [README](../README.md)。以下命令均在仓库根目录（`sp3-viz/`）执行。

## 1. 安装依赖

```bash
pip install -r requirements.txt
```

> 若安装到 Matplotlib 3.11 或更高版本，绘图前请先执行 `pip install "matplotlib>=3.7,<3.11"`。`src/visualizer.py` 使用的 `matplotlib.cm.get_cmap` 在 Matplotlib 3.11 中已被移除：实测 3.10.8 正常，3.11.2 会抛出 `AttributeError`。`--summary` 与坐标转换不受影响。

## 2. 命令行用法

```bash
# 只打印文件摘要
python src/main.py data/example.sp3 --summary

# 3D 轨道（默认 --type orbit）
python src/main.py data/example.sp3 --output orbit.png

# 地面轨迹
python src/main.py data/example.sp3 --type track --output track.png

# 钟差曲线
python src/main.py data/example.sp3 --type clock --output clock.png

# 只绘制 G01、G02
python src/main.py data/example.sp3 --prns G01 G02 --type track --output g01_g02.png

# 按系统过滤（当前仅 GPS / GLONASS / QZSS 生效；BeiDou / Galileo 过滤不生效）
python src/main.py data/example.sp3 --system GPS --type clock --output gps_clock.png

# 全部三类图：写入 data/ 目录，忽略 --output
python src/main.py data/example.sp3 --type all
```

不传 `--output` 时，图片分别保存为 `data/orbit_<文件名>.png`、`data/track_<文件名>.png`、`data/clock_<文件名>.png`（相对当前工作目录，`data/` 需已存在）。`data/example.sp3` 是合成演示文件，不是真实星历。

## 3. Python API

`src/` 下的模块以顶层模块名相互导入，请先把 `src` 加入 `sys.path`（或设置 `PYTHONPATH=src`），不要使用 `from src.sp3_parser import ...`（实测会抛出 `ModuleNotFoundError: No module named 'sp3_parser'`）。

```python
import sys
sys.path.insert(0, 'src')

from sp3_parser import SP3Parser
from visualizer import OrbitVisualizer

parser = SP3Parser()
sp3_data = parser.parse('data/example.sp3')

viz = OrbitVisualizer()
viz.print_summary(sp3_data)

# plot_* 方法不会自动弹窗或保存；必须传入 save_path 才会写出 PNG
viz.plot_orbit_3d(sp3_data, prns=['G01', 'G02'], save_path='orbit.png')
viz.plot_ground_track(sp3_data, prns=['G01'], save_path='track.png')
viz.plot_clock_offset(sp3_data, prns=['G01', 'G02'], save_path='clock.png')
```

## 4. 坐标转换

```python
import sys
sys.path.insert(0, 'src')
from datetime import datetime
from coordinate_converter import itrs_to_gcrs, gcrs_to_itrs

t = datetime(2023, 11, 1, 0, 0, 0)  # Astropy 默认按 UTC 解释
xg, yg, zg = itrs_to_gcrs(8390.694, -18306.107, -17476.870, t)
xi, yi, zi = gcrs_to_itrs(xg, yg, zg, t)
```

也可以直接运行 `python src/coordinate_converter.py` 查看内置自检输出。

## 5. 示例脚本

```bash
python examples/basic_usage.py   # 读取 data/example.sp3，输出 PNG 到当前目录
python examples/test_parser.py   # 解析 data/example.sp3 并打印摘要与前几个坐标
```

## 6. 获取示例数据

可从 IGS（https://igs.org/）、CODE（https://www.aiub.unibe.ch/）、GFZ（https://www.gfz-potsdam.de/）等数据中心下载 SP3 精密星历，将文件路径传给 `src/main.py` 或 `SP3Parser.parse()` 即可。下载地址与文件命名请以各数据中心当前页面为准，本仓库不附带真实星历文件。
