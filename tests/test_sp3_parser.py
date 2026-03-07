"""
测试文件
"""

import sys
import os

# 添加 src 目录到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from sp3_parser import SP3Parser


def test_sp3_parser():
    """测试 SP3 解析器"""
    print("测试 SP3 解析器...")

    parser = SP3Parser()

    # 这里需要一个真实的 SP3 文件
    # 实际测试时取消注释并传入文件路径
    # sp3_data = parser.parse('data/example.sp3')
    # print(f"解析成功! 卫星数量: {len(sp3_data.sats)}")

    print("解析器测试完成 (需要 SP3 文件进行实际测试)")


if __name__ == '__main__':
    test_sp3_parser()
