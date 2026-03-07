# SP3-Viz

SP3（Standard Product 3）精密星历文件解析器与可视化工具

## 功能特性

- **解析 SP3 文件**：支持 SP3-a/b/c 格式
- **多 GNSS 系统支持**：GPS、GLONASS、北斗、Galileo、QZSS
- **3D 轨迹可视化**：在 ECEF 坐标系下绘制卫星轨迹
- **地面轨迹绘制**：显示经纬度轨迹
- **钟差分析**：可视化卫星钟偏随时间的变化
- **坐标转换**：在 ITRS（地固）和 GCRS（惯性）坐标系之间转换

## 安装

### 依赖项

- Python 3.8+
- NumPy >= 1.24.0
- Matplotlib >= 3.7.0
- Astropy >= 5.0（用于坐标转换）

```bash
pip install -r requirements.txt
```

## 快速开始

### 基本用法

```python
from sp3_parser import SP3Parser
from visualizer import OrbitVisualizer

# 解析 SP3 文件
parser = SP3Parser()
sp3_data = parser.parse('path/to/file.sp3')

# 可视化
viz = OrbitVisualizer()
viz.print_summary(sp3_data)
viz.plot_orbit_3d(sp3_data, prns=['G01', 'G02'])
```

### 命令行界面

```bash
# 解析并可视化
python src/main.py data/example.sp3

# 绘制指定卫星
python src/main.py data/example.sp3 --prns G01 G02 G03

# 只绘制北斗卫星
python src/main.py data/example.sp3 --system BeiDou

# 绘制地面轨迹
python src/main.py data/example.sp3 --type track

# 绘制钟差
python src/main.py data/example.sp3 --type clock

# 保存到文件
python src/main.py data/example.sp3 --output plot.png
```

## 示例

### 示例 1：GPS 3D 轨迹（ITRS）

![GPS 3D 轨迹 ITRS](examples/img_gps_3d_itrs.png)

显示 10 颗 GPS 卫星（G01-G10）在地心地固坐标系（ITRS）中的轨迹。每颗卫星有独特的颜色，轨道遵循星座的典型 ~55° 倾角。这展示了 GPS 星座的结构化设计。

### 示例 2：北斗混合星座

![北斗混合星座](examples/img_beidou_mixed.png)

展示北斗独特的混合星座设计：
- **GEO 卫星**（C01）：几乎静止在赤道上空
- **IGSO 卫星**（C06）：8 字形地面轨迹
- **MEO 卫星**（C11+）：类似 GPS 的中圆轨道

这种混合设计为中国和亚太地区提供了优异的覆盖。

### 示例 3：多 GNSS 地面轨迹

![多 GNSS 地面轨迹](examples/img_multi_gnss_ground_track.png)

显示多个 GNSS 系统的卫星在经纬度上的位置：
- **GPS（G01、G02）**：典型的 ~55° 倾角 MEO 轨道
- **GLONASS（R01）**：~65° 倾角 MEO 轨道
- **Galileo（E02）**：~56° 倾角 MEO 轨道
- **北斗（C06）**：IGSO 8 字形模式

每个点代表一个 5 分钟的历元，揭示了不同星座的全球覆盖模式。

### 示例 4：多 GNSS 钟差对比

![多 GNSS 钟差](examples/img_multi_gnss_clock.png)

跨不同 GNSS 系统的钟偏对比，持续 72 小时：
- **GPS 卫星（G01、G02）**：~160 μs 基准，平滑漂移，漂移率约 0.02 μs/小时
- **GLONASS（R01）**：~200 μs 基准，不同的漂移模式，铯钟特性
- **Galileo（E02）**：~140 μs 基准，与 GPS 特性相似，铷钟技术
- **北斗（C06）**：~80 μs 基准，线性漂移，不同的时钟技术

这展示了每个 GNSS 系统独特的时钟特性，影响定位精度。

### 示例 5：GPS 轨迹在 GCRS（惯性系）

![GPS 轨迹 GCRS](examples/img_gps_gcrs.png)

相同的 GPS 卫星绘制在地心天球参考系（GCRS）中，该坐标系固定在太空中。在这个惯性系中：

- **地球看起来在旋转**（向西）与其实际旋转相反
- **卫星轨道看起来更规则**，呈现为平滑的椭圆/圆形
- **轨道力学分析** 在惯性系中简化

与 ITRS 的主要区别：
- ITRS：地固坐标系，卫星呈螺旋形
- GCRS：惯性坐标系，轨道遵循经典开普勒运动

这种视图对于以下应用至关重要：
- 轨道传播和预测
- 碰撞规避分析
- 空间态势感知

## 项目结构

```
sp3-viz/
├── src/
│   ├── __init__.py           # 包初始化
│   ├── sp3_parser.py         # SP3 文件解析器
│   ├── visualizer.py          # 可视化模块
│   ├── coordinate_converter.py # ITRS ↔ GCRS 坐标转换
│   └── main.py               # CLI 入口点
├── examples/                 # 示例脚本和图表
├── tests/                    # 测试文件
├── data/                     # 示例 SP3 文件
├── docs/                     # 文档
├── requirements.txt           # Python 依赖
├── README.md                 # 本文件
└── LICENSE                   # MIT 许可证
```

## 坐标系

### ITRS（地心地固坐标系）

- 参考系：IGS14（IGS 对 ITRF2014 的实现）
- 固定于地球地壳
- 随地球旋转
- 单位：千米
- 适用于：定位、制图、基于地面的应用

### GCRS（地心天球参考系）

- 参考系：J2000
- 固定在太空中（惯性）
- 不随地球旋转
- 单位：千米
- 适用于：轨道力学、传播、导航

## 支持的 SP3 格式

- **SP3-a**：仅包含位置的 ASCII 格式
- **SP3-b**：增强格式，包含速度
- **SP3-c**：现代格式，包含精度估计

## 支持的 GNSS 系统

| 系统 | PRN 前缀 | 卫星数 | 轨道类型 |
|--------|------------|--------|------------|
| GPS    | G01-G32    | 32     | MEO |
| GLONASS | R01-R32    | 24     | MEO |
| 北斗    | C01-C46    | 46     | GEO/IGSO/MEO |
| Galileo | E01-E36    | 36     | MEO |
| QZSS    | J01-J07    | 7      | IGSO/GEO |

## 数据来源

从以下机构下载 SP3 文件：

- **IGS**：https://igs.org/
- **CODE**：http://www.aiub.unibe.ch/
- **GFZ**：https://www.gfz-potsdam.de/
- **MGEX**：多 GNSS 实验产品

## 引用

如果您在研究中使用本软件，请引用：

```bibtex
@software{sp3-viz,
  title={SP3-Viz: SP3 精密星历解析器与可视化工具},
  author={王鹏},
  year={2025},
  url={https://github.com/PengWang88/sp3-viz}
}
```

## 许可证

本项目采用 MIT 许可证 - 详情参见 [LICENSE](LICENSE) 文件。

## 贡献

欢迎贡献！请随时提交 Pull Request。

## 作者

**王鹏** - [GitHub](https://github.com/PengWang88)

## 致谢

- IGS（国际 GNSS 服务）提供的 SP3 格式规范
- CODE（欧洲定轨中心）提供的 MGEX 产品
- Astropy 团队提供的坐标转换库
