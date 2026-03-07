"""
SP3-Viz 主程序
精密星历文件读取与可视化
"""

import argparse
import sys
from pathlib import Path
import matplotlib

# 设置非交互式后端
matplotlib.use('Agg')

from sp3_parser import SP3Parser
from visualizer import OrbitVisualizer


def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description='SP3 精密星历文件读取与可视化工具',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  %(prog)s data/example.sp3                    # 显示摘要和 3D 轨道
  %(prog)s data/example.sp3 --type track       # 显示地面轨迹
  %(prog)s data/example.sp3 --type clock       # 显示钟差曲线
  %(prog)s data/example.sp3 --prns G01 G02     # 只显示 G01 和 G02
  %(prog)s data/example.sp3 --system GPS       # 只显示 GPS 卫星
  %(prog)s data/example.sp3 --output plot.png  # 保存图片
        """
    )

    parser.add_argument('file', help='SP3 文件路径')
    parser.add_argument('--type', '-t', choices=['orbit', 'track', 'clock', 'all'],
                       default='orbit', help='可视化类型: orbit(3D轨道), track(地面轨迹), clock(钟差), all(全部)')
    parser.add_argument('--prns', '-p', nargs='+', help='指定卫星 PRN (如 G01 R02)')
    parser.add_argument('--system', '-s', choices=['GPS', 'GLONASS', 'BeiDou', 'Galileo', 'QZSS'],
                       help='按卫星系统过滤')
    parser.add_argument('--output', '-o', help='输出图片路径（默认保存到 data/目录）')
    parser.add_argument('--no-earth', action='store_true', help='不显示地球')
    parser.add_argument('--summary', action='store_true', help='只显示文件摘要')

    args = parser.parse_args()

    # 检查文件是否存在
    filepath = Path(args.file)
    if not filepath.exists():
        print(f"错误: 文件不存在: {args.file}")
        sys.exit(1)

    print(f"正在解析: {args.file}")

    # 解析 SP3 文件
    sp3_parser = SP3Parser()
    try:
        sp3_data = sp3_parser.parse(str(filepath))
    except Exception as e:
        print(f"解析错误: {e}")
        sys.exit(1)

    # 显示摘要
    visualizer = OrbitVisualizer()
    visualizer.print_summary(sp3_data)

    if args.summary:
        return

    # 过滤卫星
    if args.system:
        sp3_data.sats = sp3_parser.filter_by_system(sp3_data, args.system)

    # 指定 PRN
    prns = args.prns if args.prns else None

    # 可视化
    if args.type in ['orbit', 'all']:
        print("\n绘制 3D 轨道...")
        save_path = args.output if args.output else f"data/orbit_{Path(args.file).stem}.png"
        if args.type == 'all':
            save_path = f"data/orbit_{Path(args.file).stem}.png"
        visualizer.plot_orbit_3d(
            sp3_data,
            prns=prns,
            show_earth=not args.no_earth,
            save_path=save_path
        )

    if args.type in ['track', 'all']:
        print("\n绘制地面轨迹...")
        save_path = args.output if args.output else f"data/track_{Path(args.file).stem}.png"
        if args.type == 'all':
            save_path = f"data/track_{Path(args.file).stem}.png"
        visualizer.plot_ground_track(sp3_data, prns=prns, save_path=save_path)

    if args.type in ['clock', 'all']:
        print("\n绘制钟差曲线...")
        save_path = args.output if args.output else f"data/clock_{Path(args.file).stem}.png"
        if args.type == 'all':
            save_path = f"data/clock_{Path(args.file).stem}.png"
        visualizer.plot_clock_offset(sp3_data, prns=prns, save_path=save_path)

    print("\n完成!")


if __name__ == '__main__':
    main()
