#!/usr/bin/env python3
"""测试 SP3 解析器 - 使用真实文件"""

import sys
sys.path.insert(0, 'src')

from sp3_parser import SP3Parser

# 真实的 SP3 文件路径
sp3_file = '/home/project/GREAT-PVT/sample_data/PPPFLT_2023305/gnss/COD0MGXFIN_20233050000_01D_05M_ORB.SP3'

# 创建解析器
parser = SP3Parser()

print("=" * 50)
print("测试 SP3 解析器 (真实文件)")
print("=" * 50)
print(f"文件: {sp3_file}")

try:
    # 解析 SP3 文件
    sp3_data = parser.parse(sp3_file)

    print("\n✅ 解析成功!")
    print(f"版本: {sp3_data.version}")
    print(f"起始时间: {sp3_data.start_time}")
    print(f"结束时间: {sp3_data.end_time}")
    print(f"采样间隔: {sp3_data.interval} 秒")
    print(f"历元数量: {sp3_data.epoch_count}")
    print(f"卫星数量: {len(sp3_data.sats)}")

    if len(sp3_data.sats) > 0:
        # 显示第一颗卫星的前几个点
        first_prn = list(sp3_data.sats.keys())[0]
        sat = sp3_data.sats[first_prn]
        print(f"\n第一颗卫星 {first_prn}:")
        print(f"  位置点数: {len(sat.x)}")
        print(f"  前3个点 (单位: km):")
        for i in range(min(3, len(sat.x))):
            print(f"    [{i}] x={sat.x[i]:.3f}, y={sat.y[i]:.3f}, z={sat.z[i]:.3f}, clock={sat.clock[i]:.6f} μs")

except Exception as e:
    print(f"\n❌ 错误: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 50)
