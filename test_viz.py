#!/usr/bin/env python3
"""测试 SP3 可视化 - 使用真实文件"""

import sys
sys.path.insert(0, 'src')

from sp3_parser import SP3Parser
from visualizer import OrbitVisualizer
import matplotlib
matplotlib.use('Agg')

# 真实的 SP3 文件路径
sp3_file = '/home/project/GREAT-PVT/sample_data/PPPFLT_2023305/gnss/COD0MGXFIN_20233050000_01D_05M_ORB.SP3'

print("=" * 50)
print("测试 SP3 可视化 (真实文件)")
print("=" * 50)
print(f"文件: {sp3_file}")

try:
    # 解析 SP3 文件
    parser = SP3Parser()
    sp3_data = parser.parse(sp3_file)

    # 创建可视化器
    viz = OrbitVisualizer()

    # 显示摘要
    viz.print_summary(sp3_data)

    # 测试 1: 绘制几颗 GPS 卫星的 3D 轨道
    print("\n" + "=" * 50)
    print("测试 1: 绘制 3D 轨道")
    print("=" * 50)
    viz.plot_orbit_3d(
        sp3_data,
        prns=['G01', 'G02', 'G03', 'G04', 'G05'],
        show_earth=True,
        save_path='data/test_orbit_gps.png'
    )

    # 测试 2: 绘制多系统的地面轨迹
    print("\n" + "=" * 50)
    print("测试 2: 绘制地面轨迹")
    print("=" * 50)
    viz.plot_ground_track(
        sp3_data,
        prns=['G01', 'R01', 'E02', 'C06'],
        save_path='data/test_track_multi.png'
    )

    # 测试 3: 绘制钟差曲线
    print("\n" + "=" * 50)
    print("测试 3: 绘制钟差曲线")
    print("=" * 50)
    viz.plot_clock_offset(
        sp3_data,
        prns=['G01', 'G02', 'G03'],
        save_path='data/test_clock_gps.png'
    )

    print("\n✅ 所有测试完成!")
    print("\n生成的图片:")
    print("  - data/test_orbit_gps.png  (3D 轨道)")
    print("  - data/test_track_multi.png (地面轨迹)")
    print("  - data/test_clock_gps.png  (钟差曲线)")

except Exception as e:
    print(f"\n❌ 错误: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 50)
