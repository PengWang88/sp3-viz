# SP3-Viz · SP3 精密星历解析与可视化

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
![Version](https://img.shields.io/badge/version-0.1.0-blue.svg)

**TL;DR**：SP3-Viz 是一个面向 GNSS 精密星历（SP3）的轻量 Python 解析与可视化工具。它读取 SP3 文件中的卫星位置（km）与钟差（μs），输出 3D 地固系轨道、WGS84 经纬度地面轨迹和钟差曲线三类图，并基于 Astropy 提供 ITRS ↔ GCRS 坐标转换。核心代码约 750 行，只依赖 NumPy、Matplotlib 与 Astropy，适合星历数据初筛、GNSS 教学演示与轨道特征观察。

## 示例图库

以下 6 张图由作者使用 MGEX 多系统星历 `COD0MGXFIN_20233050000_01D_05M_ORB.SP3`（2023-11-01 起，5 分钟采样，约 24 小时）生成：图 1–4、图 6 来自 `generate_all_examples.py`，图 5 来自 `generate_clock_example.py`。源星历未随仓库提供，生成脚本中保留了作者本机路径，图片在本次文档修订中未重新生成、按原样保留。图中标题的起止时间来自解析器计算的 `start_time` / `end_time`，`end_time` 由 `##` 头行推算，可能与实际历元跨度不一致（见[已知限制](#已知限制与后续改进)）。

### 图 1：GPS 3D 轨道（ITRS 地固系）

![GPS 3D 轨道（ITRS）](examples/img_gps_3d_itrs.png)

G01–G10 共 10 颗 GPS 卫星在 ITRS 地心坐标中的 3D 轨迹。每颗卫星一种颜色，轨迹分布在约 55° 倾角的 MEO 壳层上，可以直观看出同一时段内 GPS 星座多个轨道面的分布。

### 图 2：北斗混合星座（ITRS 地固系）

![北斗混合星座](examples/img_beidou_mixed.png)

图中实际绘出 C06、C11、C12、C13 四颗北斗卫星。C06 为 IGSO 卫星，C11–C13 为 MEO 卫星：在 3D 地固系视图中，MEO 轨迹环绕地球，IGSO 轨迹相对收拢并呈周期性回环。生成脚本同时请求了 C01，但它不在源文件的解析结果中，因此图例里没有 GEO 卫星。北斗系统整体采用 GEO / IGSO / MEO 混合星座，IGSO 与 GEO 的设计用于增强亚太地区的覆盖。

### 图 3：多 GNSS 地面轨迹

![多 GNSS 地面轨迹](examples/img_multi_gnss_ground_track.png)

G01、G02（GPS，约 55° 倾角）、R01（GLONASS，约 65° 倾角）、E02（Galileo，约 56° 倾角）与 C06（北斗 IGSO，8 字形）的经纬度散点。每个散点对应一个 5 分钟采样历元，可以对比不同星座的纬度覆盖范围与地面轨迹形态。

### 图 4：多 GNSS 钟偏对比

![多 GNSS 钟偏](examples/img_multi_gnss_clock.png)

G01、G02、R01、E02、C06 的钟偏曲线（横轴 0–24 小时）。在图中纵轴尺度下各曲线接近水平：G01 约 +160 μs，G02 约 −550 μs，R01、E02、C06 约 +50～+60 μs。不同卫星的钟偏基准差异明显；具体数值以原始星历为准，本图仅用于观察相对量级。

### 图 5：单颗卫星钟偏细节（G01）

![单星钟偏（G01）](examples/img_clock_offset.png)

G01 单颗卫星约 24 小时的钟偏曲线。纵轴为局部放大（偏移量标注 `+1.632e2`），钟偏从约 163.284 μs 缓慢变化到约 163.270 μs，沿途可见细小的分段起伏。这类单星视图适合检查钟偏序列的短期形态与数据连续性。

### 图 6：GPS 轨道在 GCRS 惯性系中

![GPS 轨道在 GCRS](examples/img_gps_gcrs.png)

将 GPS 卫星 G01–G05 的每个历元由 ITRS 转换到 GCRS（惯性系）后绘制的 3D 轨迹。与图 1 的地固系视角相比，惯性系中的轨迹呈平滑的椭圆/闭合曲线，不再随地球自转在地固系中“缠绕”。这种惯性系视图常用于轨道传播与空间态势感知分析；本图的逐历元转换逻辑见 `generate_all_examples.py`，转换函数即 `coordinate_converter.itrs_to_gcrs()`。

## 核心亮点

- **文本到结构化数据**：`SP3Parser.parse()` 逐行解析 SP3 的 `P` 位置记录，把每颗卫星的 X/Y/Z（km）与钟差（μs）转为 NumPy 数组，保存为 `SP3File` / `SatellitePosition` dataclass，支持按 PRN 过滤（按系统过滤的现状见[已知限制](#已知限制与后续改进)）。
- **三类无头可视化**：`OrbitVisualizer` 基于 Matplotlib，支持 3D 轨道（三轴同尺度、可选透明地球球面）、WGS84 经纬度地面轨迹（ECEF → 大地坐标迭代求解）和钟差曲线（自动跳过 `clock >= 999900` 的缺失值，标准缺失标记为 `999999.999999`），默认输出 300 dpi PNG。
- **ITRS ↔ GCRS 坐标转换**：`coordinate_converter.py` 基于 Astropy 的 `ITRS` / `GCRS` 坐标类完成转换，输入输出均为 km；对转换示例点做往返检查，绝对误差约 3.6×10⁻¹² km（浮点舍入量级，属于自洽性检查）。
- **命令行一键出图**：`src/main.py` 用 argparse 提供 `--type`、`--prns`、`--system`、`--output`、`--no-earth`、`--summary`，在仓库根目录执行即可解析 `data/example.sp3` 并输出摘要或 PNG。
- **示例资产与生成脚本**：仓库保留 6 张覆盖 GPS、GLONASS、Galileo、北斗四系统的示例图，以及对应的生成脚本，便于了解各绘图方法的实际效果。

## 技术栈

| 层面 | 选型 | 用途 |
|------|------|------|
| 语言 | Python 3.8+（本次实测使用 3.12.14） | 运行环境 |
| 数值 | NumPy >= 1.24.0 | 存储历元数组、向量化坐标与角度计算 |
| 绘图 | Matplotlib >= 3.7.0（实测 3.9.4 / 3.10.8 可绘图；3.11.2 存在兼容问题，见[已知限制](#已知限制与后续改进)） | 3D / 2D 绘图与 PNG 导出 |
| 坐标转换 | Astropy >= 5.0.0（本次实测 8.0.3） | ITRS ↔ GCRS 参考系转换 |
| 命令行 | argparse（Python 标准库） | 解析命令行参数 |

## 架构与工作流程

```mermaid
flowchart LR
    A["SP3 文件 (.sp3)"] --> B["SP3Parser.parse()"]
    B --> C["SP3File<br/>start_time / interval / sats"]
    C --> D["OrbitVisualizer"]
    D --> E["plot_orbit_3d()<br/>3D 轨道"]
    D --> F["plot_ground_track()<br/>WGS84 经纬度"]
    D --> G["plot_clock_offset()<br/>钟偏曲线"]
    E --> H["PNG（save_path）"]
    F --> H
    G --> H
    C --> K["itrs_to_gcrs() / gcrs_to_itrs()"]
    K --> L["GCRS / ITRS 坐标 (km)"]
    L --> N["自定义脚本绘制 GCRS 轨道图"]
    M["main.py CLI"] --> B
    M --> D
```

| 文件 | 关键对象 | 职责 |
|------|----------|------|
| `src/sp3_parser.py` | `SP3Parser`、`SP3File`、`SatellitePosition` | 逐行扫描文本：`#` / `##` 头行、`*` 历元行、`P` 位置记录；按系统或 PRN 过滤 |
| `src/visualizer.py` | `OrbitVisualizer` | `plot_orbit_3d()`、`plot_ground_track()`、`plot_clock_offset()`、`print_summary()` |
| `src/coordinate_converter.py` | `itrs_to_gcrs()`、`gcrs_to_itrs()` | 基于 Astropy 的 ITRS ↔ GCRS 转换，单位 km，时间为 `datetime` |
| `src/main.py` | `main()` | argparse 命令行入口，串联解析、过滤与三类出图 |
| `src/__init__.py` | `__version__ = '0.1.0'` | 导出 `SP3Parser`、`SP3File`、`SatellitePosition`、`OrbitVisualizer` |

数据流很直接：`SP3Parser.parse()` 返回 `SP3File`，其中 `sats` 是 `{PRN: SatellitePosition}` 字典；`OrbitVisualizer` 直接消费这些数组出图；`coordinate_converter` 是独立的转换模块，CLI 与 `OrbitVisualizer` 均不会调用它，GCRS 轨道图需要自行逐历元转换后绘制（示例见 `generate_all_examples.py`）。

## 快速开始

### 环境要求

- Python 3.8+（本次实测环境为 Python 3.12.14；3.8–3.11 未逐一实测）
- NumPy >= 1.24.0、Matplotlib >= 3.7.0、Astropy >= 5.0.0（见 `requirements.txt`）

### 安装

```bash
git clone https://github.com/PengWang88/sp3-viz.git
cd sp3-viz
pip install -r requirements.txt
```

> **Matplotlib 版本提示**：`requirements.txt` 当前只写了 `matplotlib>=3.7.0`，没有上限。Matplotlib 3.11 已移除 `matplotlib.cm.get_cmap`，而 `src/visualizer.py` 仍在调用它：实测 Matplotlib 3.11.2 下绘图抛出 `AttributeError: module 'matplotlib.cm' has no attribute 'get_cmap'`，3.9.4 与 3.10.8 正常。若安装到了 3.11+，请先执行 `pip install "matplotlib>=3.7,<3.11"` 再绘图；仅使用 `--summary` 或坐标转换不受影响。

### 命令行（CLI）

以下命令均在仓库根目录执行（`data/example.sp3` 为相对路径）：

```bash
# 查看参数说明
python src/main.py --help

# 只打印文件摘要，不绘图
python src/main.py data/example.sp3 --summary

# 解析并绘制 3D 轨道（默认 --type orbit；不传 --output 时保存到 data/orbit_example.png）
python src/main.py data/example.sp3 --output orbit.png

# 绘制地面轨迹 / 钟差曲线
python src/main.py data/example.sp3 --type track --output track.png
python src/main.py data/example.sp3 --type clock --output clock.png

# 只绘制指定卫星（不存在的 PRN 会被静默跳过）
python src/main.py data/example.sp3 --prns G01 G02 --type track --output g01_g02.png

# 按系统过滤（当前仅 GPS / GLONASS / QZSS 生效，见“已知限制”）
python src/main.py data/example.sp3 --system GPS --type clock --output gps_clock.png

# 同时输出三类图（固定写入 data/ 目录，且忽略 --output）
python src/main.py data/example.sp3 --type all
```

说明：

- 不传 `--output` 时，三类图分别写入 `data/orbit_<文件名>.png`、`data/track_<文件名>.png`、`data/clock_<文件名>.png`（相对当前工作目录，`data/` 目录需已存在）。
- 3D 轨道默认绘制透明地球球面；加 `--no-earth` 可关闭（仅影响 `orbit`）。
- CLI 在解析后总会先打印摘要；加 `--summary` 则打印完摘要立即退出，不执行过滤与绘图。
- 实测中 `--type all` 不会采用 `--output` 指定的路径。

### 命令行参数

| 参数 | 取值 / 默认 | 说明 |
|------|-------------|------|
| `file`（位置参数） | 必填 | SP3 文件路径；文件不存在时打印错误并以退出码 1 结束 |
| `--type`、`-t` | `orbit`（默认）、`track`、`clock`、`all` | 可视化类型：3D 轨道 / 地面轨迹 / 钟差曲线 / 全部 |
| `--prns`、`-p` | 一个或多个 PRN，如 `--prns G01 R02` | 指定要绘制的卫星；缺省绘制全部已解析卫星 |
| `--system`、`-s` | `GPS`、`GLONASS`、`BeiDou`、`Galileo`、`QZSS` | 按系统过滤。实测 `GPS` / `GLONASS` / `QZSS` 生效；`BeiDou` / `Galileo` 因大小写映射问题返回全部卫星 |
| `--output`、`-o` | 输出 PNG 路径 | 缺省保存到 `data/<type>_<文件名>.png`；`--type all` 时被忽略 |
| `--no-earth` | 开关，默认关闭 | 仅对 3D 轨道有效：不绘制地球球面（默认绘制半径为 6371 km 的半透明球面） |
| `--summary` | 开关，默认关闭 | 只打印文件摘要后退出，不绘图 |

### Python API

仓库没有通过 `pyproject.toml` 打包，`src/` 下的模块以顶层模块方式相互导入（例如 `visualizer.py` 中写的是 `from sp3_parser import ...`）。因此需要先把 `src` 加入 `sys.path`，并在仓库根目录运行（示例使用相对路径）：

```python
import sys
sys.path.insert(0, 'src')

from sp3_parser import SP3Parser
from visualizer import OrbitVisualizer

parser = SP3Parser()
sp3_data = parser.parse('data/example.sp3')

viz = OrbitVisualizer()
viz.print_summary(sp3_data)

# plot_* 方法不会弹窗，也不会自动保存；必须传入 save_path 才会写出 PNG
viz.plot_orbit_3d(sp3_data, prns=['G01', 'G02'], save_path='orbit.png')
viz.plot_ground_track(sp3_data, prns=['G01'], save_path='track.png')
viz.plot_clock_offset(sp3_data, prns=['G01', 'G02'], save_path='clock.png')
```

也可以通过环境变量把 `src` 加入模块搜索路径（例如 `PYTHONPATH=src`；Windows PowerShell 为 `$env:PYTHONPATH='src'`）。

> **导入方式注意（实测）**：在仓库根目录直接写 `from src.sp3_parser import SP3Parser` 会失败并抛出 `ModuleNotFoundError: No module named 'sp3_parser'`——导入 `src` 包时 `src/__init__.py` 会加载 `.visualizer`，而 `visualizer.py` 以顶层模块名导入 `sp3_parser`。请使用上面的 `sys.path.insert(0, 'src')` 写法（或 `PYTHONPATH=src`），不要使用 `from src.sp3_parser import ...`。

### 运行仓库自带示例脚本

```bash
# 在仓库根目录运行；输出图片会写到当前目录
python examples/basic_usage.py   # 读取 data/example.sp3，生成 example_orbit.png / example_ground_track.png / example_clock_offset.png
python examples/test_parser.py   # 解析 data/example.sp3 并打印版本、起始时间、卫星数、前几个坐标
```

`examples/` 中其余脚本、根目录的 `generate_*.py` 与 `example.py` 是作者开发期使用的脚本，硬编码了本机数据路径 `/home/project/GREAT-PVT/...`，不能直接运行；它们保留在仓库中用于说明示例图的生成方式。

### 坐标转换用法

```python
import sys
sys.path.insert(0, 'src')
from datetime import datetime
from coordinate_converter import itrs_to_gcrs, gcrs_to_itrs

t = datetime(2023, 11, 1, 0, 0, 0)  # naive datetime 由 Astropy 按 UTC 解释
xg, yg, zg = itrs_to_gcrs(8390.694, -18306.107, -17476.870, t)
xi, yi, zi = gcrs_to_itrs(xg, yg, zg, t)
```

也可以直接运行内置自检：`python src/coordinate_converter.py`，会打印一组 ITRS → GCRS 的转换结果与反向转换误差。

## 使用指南

### 主要类与方法

| 接口 | 参数 | 行为 |
|------|------|------|
| `SP3Parser.parse(filepath)` | 文件路径 | 返回 `SP3File`；解析开始时打印 `正在解析: <路径>` |
| `SP3Parser.get_satellite_system(prn)` | 如 `G01` | 按首字母返回 `GPS` / `GLONASS` / `BeiDou` / `Galileo` / `QZSS`，其他为 `Unknown` |
| `SP3Parser.filter_by_system(sp3_data, system)` | 系统名 | 返回过滤后的 `{PRN: SatellitePosition}` 字典。实测仅 `GPS`、`GLONASS`、`QZSS` 正常；`BeiDou`、`Galileo` 及未知名称返回全部卫星 |
| `OrbitVisualizer.print_summary(sp3_data)` | — | 打印版本、起止时间、采样间隔、历元总数、卫星总数、坐标系、数据类型，以及按系统统计的卫星数 |
| `OrbitVisualizer.plot_orbit_3d(sp3_data, prns=None, show_earth=False, save_path=None)` | `prns` 为 PRN 列表或 `None` | 绘制 3D 轨迹；注意 API 默认 `show_earth=False`，而 CLI 默认显示地球。`save_path` 为 `None` 时不保存任何文件 |
| `OrbitVisualizer.plot_ground_track(sp3_data, prns=None, save_path=None)` | 同上 | 将 ECEF 坐标按 WGS84 椭球转为经纬度并绘制散点，经度范围固定为 [-180°, 180°]、纬度 [-90°, 90°] |
| `OrbitVisualizer.plot_clock_offset(sp3_data, prns=None, save_path=None)` | 同上 | 绘制钟差（μs）随小时数变化的曲线；`clock >= 999900` 的点被视为缺失并跳过；横轴为 `历元序号 × interval / 3600` 小时 |
| `itrs_to_gcrs(x_km, y_km, z_km, time_utc)` / `gcrs_to_itrs(x_km, y_km, z_km, time_utc)` | km；`datetime` | 返回转换后的 km 三元组，内部通过 Astropy `ITRS` / `GCRS` 坐标对象完成转换 |

### 数据结构

`SP3File`：

| 字段 | 含义 | 来源 / 默认值 |
|------|------|---------------|
| `version` | 版本字符串 | 任何 `#` 开头的行都会置为 `'c'`（不区分 a/b/c） |
| `start_time` | 起始时间 | 仅在存在 `#d` 开头的头行时解析，否则为 `None` |
| `end_time` | 结束时间 | `start_time + interval × (epoch_count − 1)`（秒）；缺少起始时间或间隔时为 `None` |
| `interval` | 采样间隔（秒） | 仅从 `##` 头行读取，缺省为 `0` |
| `epoch_count` | 历元数 | 仅从 `##` 头行按 `数据跨度 / 采样间隔 + 1` 推算，缺省为 `0` |
| `sats` | `{PRN: SatellitePosition}` | 由实际解析到的 `P` 记录生成 |
| `sat_count` | 卫星数 | 解析结束后取 `len(sats)` |
| `coord_system` | 坐标系 | 默认 `'IGS14'`，不从文件头解析 |
| `data_type` | 数据类型 | 默认 `'P'`，不从文件头解析 |

`SatellitePosition`：`prn`、`x` / `y` / `z`（`np.ndarray`，km）、`clock`（`np.ndarray`，μs），以及预留给精度估计的 `sigma_x`、`sigma_y`、`sigma_z`、`sigma_clock`（当前始终为 `None`，未填充）。

### SP3 格式支持边界

代码与 docstring 中出现「支持 SP3-a/b/c」的表述，但按当前源码逐行核对，解析器实际只读取位置与钟差，并不处理各版本之间的差异字段：

| 文件内容 | 是否解析 | 实际行为 |
|----------|----------|----------|
| `P` 位置记录 | 是 | 解析 PRN、X/Y/Z（km）和钟差（μs）；后续字段忽略 |
| `#d` 起始时间行 | 是（条件） | 仅当行以 `#d` 开头时解析年月日时分秒 |
| `##` 间隔 / 跨度行 | 是（条件） | 取第 4 个字段为 `interval`，并用第 3、4 个字段推算 `epoch_count` |
| 版本标识 | 否 | 任何 `#` 开头的行都会把 `version` 置为 `'c'`；`#a` / `#b` / `#c` 头不会被区分 |
| `*` 历元行 | 仅扫描，不落库 | 局部计数会自增，但该计数没有写入 `SP3File.epoch_count` |
| `V` 速度记录 | 否 | 直接跳过 |
| sigma 精度估计 | 否 | `SatellitePosition.sigma_*` 字段始终为 `None` |
| 坐标系 / 数据类型 | 否 | `coord_system`、`data_type` 始终为默认值，不随文件变化 |

因此：只要 SP3 文件使用标准的 `P` 记录格式，就可以读取其中的位置与钟差；但本工具目前不能识别版本、不能读取速度或精度估计，也不能按文件头自动设置坐标系。需要完整 SP3-a/b/c 差异解析时，请勿将其视为已实现功能。

### 支持的 GNSS 系统

解析器只根据 PRN 首字母识别系统，不校验编号范围，也不限制某系统只能有多少颗卫星：

| 系统 | PRN 前缀 | 解析器中的系统名 | 常见轨道类型 |
|------|----------|------------------|--------------|
| GPS | `G` | `GPS` | MEO |
| GLONASS | `R` | `GLONASS` | MEO |
| 北斗 | `C` | `BeiDou` | GEO / IGSO / MEO 混合 |
| Galileo | `E` | `Galileo` | MEO |
| QZSS | `J` | `QZSS` | IGSO / GEO |

其他前缀会被归为 `Unknown`。`--system` 的五个可选值与 `get_satellite_system()` 名称一致，其中按系统过滤的已知问题见下文。

### 坐标系说明

- **ITRS**：地心地固坐标系，随地球自转，适合定位、制图等地面视角。SP3 文件中的坐标通常为 km。解析器的 `coord_system` 只是默认值 `'IGS14'`，既不会从文件头解析，也不会校验文件实际使用的参考框架。
- **GCRS**：地心天球参考系（代码注释写作 J2000 惯性系），不随地球自转，适合轨道力学分析等。转换由 Astropy 的 `ITRS` / `GCRS` 坐标对象完成，项目代码负责 km ↔ m 的单位换算与笛卡尔分量读取；输入为 naive `datetime` 时，Astropy 的 `Time` 默认按 UTC 解释。

## 工程设计与取舍

- **轻量、无额外框架**：核心代码由 3 个功能模块加 CLI（约 750 行）组成，数据容器用 `dataclass`，数组用 NumPy，没有配置文件、数据库或服务依赖，便于嵌入脚本或作为教学示例。
- **宽松的容错策略**：解析时单行转换失败会被 `try/except` 跳过；绘图时请求了不存在的 PRN 会被跳过；钟差缺失值以 `< 999900` 过滤。好处是个别坏行不会中断整个文件，代价是错误被静默忽略，使用时应通过摘要与每条曲线的点数核对数据完整性。
- **面向无头批处理**：CLI 入口强制使用 Matplotlib 的 `Agg` 后端，绘图方法保存后调用 `plt.close()`，适合服务器批量生成图片；代价是 API 的 `plot_*` 不会弹窗显示，必须显式传入 `save_path`。
- **手工实现的地理计算**：ECEF → 大地坐标使用 WGS84 椭球参数（`a = 6378.137 km`，`f = 1/298.257223563`），对纬度采用迭代求解（最多 5 次或相邻两次差小于 `1e-10` rad 即停止）；3D 图把三个坐标轴的范围统一设为 `±max(|坐标|) × 1.05`（留 5% 边距），使三轴具有相同的数值尺度。
- **绘图与坐标转换解耦**：`coordinate_converter` 是独立模块，未接入 CLI 或 `OrbitVisualizer`；GCRS 图需要先逐历元调用 `itrs_to_gcrs()`，再用 Matplotlib 自行绘制。这样做减少了依赖耦合，但用户需要自己写少量绘图代码。

## 项目结构

```
sp3-viz/
├── src/
│   ├── __init__.py             # 包导出与版本号（0.1.0）
│   ├── sp3_parser.py           # SP3 解析器与数据结构
│   ├── visualizer.py           # OrbitVisualizer：摘要与三类绘图
│   ├── coordinate_converter.py # ITRS ↔ GCRS 坐标转换（Astropy）
│   └── main.py                 # argparse 命令行入口
├── examples/
│   ├── basic_usage.py          # 使用 data/example.sp3 的 API 示例（可直接运行）
│   ├── test_parser.py          # 解析 data/example.sp3 并打印结果（可直接运行）
│   ├── img_gps_3d_itrs.png     # 示例图 1
│   ├── img_beidou_mixed.png    # 示例图 2
│   ├── img_multi_gnss_ground_track.png  # 示例图 3
│   ├── img_multi_gnss_clock.png         # 示例图 4
│   ├── img_clock_offset.png             # 示例图 5
│   ├── img_gps_gcrs.png                 # 示例图 6
│   └── 其余 test_*.py / check_*.py / show_clock_data.py  # 作者开发期脚本（硬编码本机路径）
├── tests/
│   └── test_sp3_parser.py      # 占位测试（见“测试与验证”）
├── data/
│   ├── example.sp3             # 合成演示数据（非真实星历）
│   └── README.md               # 示例数据与来源说明
├── docs/
│   └── quickstart.md           # 简明快速开始
├── generate_all_examples.py    # 示例图 1–4、6 的生成脚本（硬编码本机路径）
├── generate_clock_example.py   # 示例图 5 的生成脚本（硬编码本机路径）
├── generate_examples.py        # 早期示例图生成脚本（硬编码本机路径）
├── example.py                  # 早期简单使用脚本（硬编码本机路径）
├── requirements.txt            # numpy / matplotlib / astropy
├── README.md                   # 本文件
└── LICENSE                     # MIT 许可证
```

关于 `data/example.sp3`：这是一个**合成的格式演示文件**，坐标与钟差为占位数值（例如 G01 的 X 坐标约 `1.23×10⁷ km`，远超真实卫星轨道量级），钟差列数值与位置列相同；它只用于验证解析流程与 CLI，不适合用于轨道、钟差分析或精度评估。该文件没有 `##` 头行，历元分隔行使用 `/*` 而非 `*`，因此解析摘要显示 `Interval: 0`、`Total Epochs: 0`、`End Time: None`，但 3 颗卫星（G01–G03）各 5 个位置点仍会被正常读取。

## 测试与验证

### 仓库现有测试

`tests/test_sp3_parser.py` 目前只有一个 `test_sp3_parser()` 占位函数：真正的 `parser.parse(...)` 调用被注释掉，函数体内只有 `print`，没有任何断言。实测结果：

- `python -m unittest discover -s tests -v` → `Ran 0 tests`（unittest 不收集普通函数，退出码 5）。
- `python -m pytest tests -q` → `1 passed`。该结果只说明占位函数被 pytest 当作普通测试函数执行了，不构成对解析功能的验证。

### 本次文档修订的实测记录

环境：Windows；Python 3.12.14；NumPy 2.5.5；Matplotlib 3.9.4 / 3.10.8 / 3.11.2；Astropy 8.0.3；`Agg` 无头后端。依赖安装在仓库外的临时目录，未写入仓库。命令均在仓库根目录执行。

| 检查项 | 命令 / 方式 | 实测结果 |
|--------|-------------|----------|
| CLI 帮助 | `python src/main.py --help` | 退出码 0，列出 `file` 及全部选项 |
| 文件摘要 | `python src/main.py data/example.sp3 --summary` | 退出码 0；`Version: SP3-c`、`Start Time: 2025-02-01 00:00:00`、`End Time: None`、`Interval: 0 seconds`、`Total Epochs: 0`、`Total Satellites: 3`（GPS 3 颗） |
| 解析示例文件 | `SP3Parser().parse('data/example.sp3')` | 解析出 G01、G02、G03，每颗 5 个点；G01 前两个 X 值为 12345678.901234、12345800.0 km；`sigma_*` 均为 `None` |
| 3D 轨道（可用的 Matplotlib） | `python src/main.py data/example.sp3 --output orbit.png`（Matplotlib 3.10.8） | 退出码 0，生成 PNG |
| 地面轨迹 / 钟差曲线 | `--type track --output track.png` / `--type clock --output clock.png` | 均退出码 0，生成 PNG |
| PRN 筛选 | `--prns G01 G02 --type track --output g01_g02.png` | 退出码 0，生成 PNG |
| 系统筛选（正常项） | `--system GPS --type clock --output gps_clock.png` | 退出码 0，生成 PNG |
| `--type all` | 在仓库临时副本中执行 `python src/main.py data/example.sp3 --type all` | 退出码 0，在 `data/` 生成 `orbit_example.png`、`track_example.png`、`clock_example.png`；同时传入 `--output` 时该路径不被使用 |
| 地球开关 | `--no-earth --type orbit --output noearth.png` | 退出码 0 |
| 示例脚本 | `python examples/basic_usage.py`（在仓库临时副本中运行，因脚本会向当前目录写图）、`python examples/test_parser.py` | 均退出码 0；`basic_usage.py` 生成 3 张 PNG，3D 图仅画出数据中存在的 G01–G03（请求的 G04、G05 不存在，被跳过） |
| 坐标转换自检 | `python src/coordinate_converter.py`（Astropy 8.0.3） | 退出码 0；ITRS (8390.694, −18306.107, −17476.870) km → GCRS (18112.419, −8718.378, −17518.231) km；反向误差打印为 `0.000000` km；另行测量该点往返绝对误差最大约 3.6×10⁻¹² km |
| 顶层导入（失败路径） | 仓库根目录执行 `from src.sp3_parser import SP3Parser` | 失败：`ModuleNotFoundError: No module named 'sp3_parser'`（退出码 1）；改用 `sys.path.insert(0, 'src')` 后导入成功 |
| Matplotlib 兼容性 | 分别在 3.9.4、3.10.8、3.11.2 下执行 3D 轨道命令 | 3.9.4 与 3.10.8 退出码 0；3.11.2 在 `src/visualizer.py:42` 抛出 `AttributeError: module 'matplotlib.cm' has no attribute 'get_cmap'`（退出码 1） |
| 解析边界探针 | 合成的 `#a` 头 + `##` 行 + 两个 `*` 历元 + `V` 记录的 SP3 文件；以及含 G/R/C/E/J 各一颗的 `SP3File` | 合成文件解析结果：`version` 仍为 `'c'`、`start_time` 为 `None`、`interval` 300、`epoch_count` 按头行推算为 4（实际 2 个历元）、`V` 记录被忽略；`filter_by_system('BeiDou')` 与 `filter_by_system('Galileo')` 均返回全部 5 颗卫星，`GPS`、`GLONASS`、`QZSS` 返回对应单颗卫星 |

未运行项及原因：

- **真实全天 IGS/MGEX 星历的端到端解析与绘图**：仓库只提供合成文件 `data/example.sp3`；示例图的源文件 `COD0MGXFIN_20233050000_01D_05M_ORB.SP3` 未入库，相关脚本硬编码了作者本机路径。
- **示例图重新生成与 GCRS 绘图脚本的端到端运行**：同样缺少源数据；GCRS 部分只验证了 `coordinate_converter.py` 的转换与往返。
- **Python 3.8–3.11 的兼容性**：本次只有 Python 3.12.14 环境，未逐一验证；README 中的 `Python 3.8+` 来自依赖要求。
- **Windows 以外的平台**：未实测。

## 已知限制与后续改进

- **SP3 版本与字段**：`version` 恒为 `'c'`，不区分 SP3-a/b/c；不解析 `V` 速度记录与 sigma 精度估计；`coord_system`、`data_type` 为固定默认值；`start_time` 仅在存在 `#d` 头行时解析。详见[SP3 格式支持边界](#sp3-格式支持边界)。
- **`--system BeiDou` / `--system Galileo` 过滤不生效**：`filter_by_system()` 用 `system.upper()` 查表，而 `system_map` 的键是 `'BeiDou'`、`'Galileo'`，大小写不匹配导致查不到前缀、返回全部卫星；`GPS`、`GLONASS`、`QZSS` 不受影响。在这些问题修复前，请使用 `--prns` 指定北斗或 Galileo 卫星，或避开该选项。
- **Matplotlib ≥ 3.11 不兼容**：`visualizer.py` 使用已被移除的 `matplotlib.cm.get_cmap`；需固定 `matplotlib<3.11` 或修改源码中的取色方式。`requirements.txt` 未设置上限。
- **`end_time` / `epoch_count` 的推算方式**：由 `##` 头行的数据跨度与采样间隔相除得到，并非逐历元统计；当文件头跨度大于实际数据时，图标题的结束时间会偏大（示例图标题显示 2023-11-01 至 2023-11-04，而钟差曲线横轴实际约为 24 小时）。`data/example.sp3` 没有 `##` 头行，所以摘要中的间隔、历元数与结束时间为空/零。
- **示例脚本依赖本机数据**：`examples/` 中除 `basic_usage.py`、`test_parser.py` 外的脚本以及根目录 `generate_*.py`、`example.py` 均硬编码 `/home/project/GREAT-PVT/...` 路径，无法直接运行；GCRS 绘图未封装进 CLI 或 `OrbitVisualizer`。
- **`--type all` 忽略 `--output`**：固定写入当前工作目录下的 `data/`，且不会自动创建目录；使用前请确认 `data/` 存在。
- **测试缺口**：`tests/test_sp3_parser.py` 不是可执行断言测试；仓库暂无针对解析结果、过滤逻辑与绘图的自动化回归测试。
- **示例数据是合成的**：`data/example.sp3` 仅用于演示格式与流程，不代表真实轨道或钟差。

后续可改进方向：修复系统过滤的大小写问题；替换 `cm.get_cmap` 以支持 Matplotlib 3.11+；补充一份可入库的真实或脱敏 SP3 样例与带断言的单元测试；将 GCRS 绘制接入命令行；让 `--type all` 尊重 `--output` 并为脚本数据路径提供参数化配置。

## 贡献

欢迎提交 Issue 或 Pull Request。由于当前缺少有效断言测试，改动解析、过滤或绘图逻辑时，建议同时补充可复现的测试或验证说明。

## 引用

如果您在研究或项目中使用本软件，可引用：

```bibtex
@software{sp3-viz,
  title={SP3-Viz: SP3 精密星历解析器与可视化工具},
  author={王鹏},
  year={2025},
  url={https://github.com/PengWang88/sp3-viz}
}
```

## 许可证

本项目采用 MIT 许可证，详情见 [LICENSE](LICENSE)。

## 作者与致谢

**王鹏** - [GitHub](https://github.com/PengWang88)

- 感谢 IGS（国际 GNSS 服务）发布的 SP3 格式规范与数据产品；
- 感谢 CODE（欧洲定轨中心）提供的 MGEX 多系统星历产品（示例图的数据来源）；
- 感谢 Astropy 团队提供的坐标转换库。

## 数据来源

可从以下机构获取 SP3 精密星历文件：

- **IGS**：https://igs.org/
- **CODE**：https://www.aiub.unibe.ch/
- **GFZ**：https://www.gfz-potsdam.de/
- **MGEX**：多 GNSS 实验产品（多系统星历，示例图即基于该类产品生成）
