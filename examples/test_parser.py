#!/usr/bin/env python3
"""测试 SP3 解析器"""

import sys
sys.path.insert(0, 'src')

from sp3_parser import SP3Parser

# 创建解析器
parser = SP3Parser()

print("=" * 50)
print("测试 SP3 解析器")
print("=" * 50)

try:
    # 解析测试文件
    sp3_data = parser.parse('data/example.sp3')

    print("\n解析成功!")
    print(f"版本: {sp3_data.version}")
    print(f"起始时间: {sp3_data.start_time}")
    print(f"卫星数量: {len(sp3_data.sats)}")
    print(f"历元数量: {sp3_data.epoch_count}")

    if len(sp3_data.sats) > 0:
        # 显示第一颗卫星的前几个点
        first_prn = list(sp3_data.sats.keys())[0]
        sat = sp3_data.sats[first_prn]
        print(f"\n第一颗卫星 {first_prn}:")
        print(f"  位置点数: {len(sat.x)}")
        print(f"  前3个点:")
        for i in range(min(3, len(sat.x))):
            print(f"    [{i}] x={sat.x[i]:.3f}, y={sat.y[i]:.3f}, z={sat.z[i]:.3f}")

except Exception as e:
    print(f"\n错误: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 50)
