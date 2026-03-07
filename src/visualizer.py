"""
SP3 数据可视化模块
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from typing import Dict, Optional
from sp3_parser import SP3File, SatellitePosition


class OrbitVisualizer:
    """轨道可视化类"""

    def __init__(self, figsize=(12, 8)):
        self.figsize = figsize
        plt.style.use('seaborn-v0_8-whitegrid')

    def plot_orbit_3d(self, sp3_data: SP3File, prns: Optional[list] = None,
                      show_earth: bool = False, save_path: Optional[str] = None):
        """
        绘制 3D 轨道

        Args:
            sp3_data: SP3 文件数据
            prns: 要显示的卫星 PRN 列表，None 则显示全部
            show_earth: 是否显示地球
            save_path: 保存图片路径，None 则不保存
        """
        fig = plt.figure(figsize=(12, 10))
        ax = fig.add_subplot(111, projection='3d')

        # 绘制地球
        if show_earth:
            self._draw_earth(ax)

        # 过滤卫星
        sats_to_plot = prns if prns else list(sp3_data.sats.keys())

        # 科研风格：为每颗卫星分配不同颜色
        import matplotlib.cm as cm
        cmap = cm.get_cmap('tab20') if len(sats_to_plot) > 10 else cm.get_cmap('tab10')
        colors = [cmap(i / len(sats_to_plot)) for i in range(len(sats_to_plot))]

        # 绘制轨道
        for idx, prn in enumerate(sats_to_plot):
            if prn not in sp3_data.sats:
                continue

            sat = sp3_data.sats[prn]
            color = colors[idx % len(colors)]

            # 绘制轨道线
            ax.plot(sat.x, sat.y, sat.z, color=color, alpha=0.8,
                    linewidth=1.2, label=f'{prn}')

        # 设置坐标轴标签和标题
        ax.set_xlabel('X (km)', fontsize=12, fontweight='bold')
        ax.set_ylabel('Y (km)', fontsize=12, fontweight='bold')
        ax.set_zlabel('Z (km)', fontsize=12, fontweight='bold')
        ax.set_title(f'GNSS Satellite Orbits (SP3)\n{sp3_data.start_time} ~ {sp3_data.end_time}',
                    fontsize=14, fontweight='bold', pad=15)

        # 设置坐标轴
        ax.tick_params(axis='x', labelsize=10)
        ax.tick_params(axis='y', labelsize=10)
        ax.tick_params(axis='z', labelsize=10)

        # 设置网格
        ax.grid(True, alpha=0.3, linestyle='--')

        # 设置 1:1:1 的轴比例
        # 找出所有坐标的最大范围
        all_coords = []
        for prn in sats_to_plot:
            if prn in sp3_data.sats:
                all_coords.extend(sp3_data.sats[prn].x)
                all_coords.extend(sp3_data.sats[prn].y)
                all_coords.extend(sp3_data.sats[prn].z)

        if all_coords:
            max_range = max(max(all_coords), -min(all_coords))
            limit = max_range * 1.05  # 留 5% 边距
            ax.set_xlim(-limit, limit)
            ax.set_ylim(-limit, limit)
            ax.set_zlim(-limit, limit)

        # 设置视角
        ax.view_init(elev=20, azim=45)

        # 图例
        if len(sats_to_plot) <= 20:
            ax.legend(loc='upper right', fontsize=8, ncol=2, framealpha=0.9)
        else:
            # 图例在外部
            ax.legend(loc='center left', bbox_to_anchor=(1.05, 0.5),
                    fontsize=7, ncol=1, framealpha=0.9)

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"✅ Image saved: {save_path}")

        plt.close()

    def plot_ground_track(self, sp3_data: SP3File, prns: Optional[list] = None,
                         save_path: Optional[str] = None):
        """
        绘制地面轨迹

        Args:
            sp3_data: SP3 文件数据
            prns: 要显示的卫星 PRN 列表
            save_path: 保存图片路径
        """
        fig = plt.figure(figsize=(12, 6))
        ax = fig.add_subplot(111)

        sats_to_plot = prns if prns else list(sp3_data.sats.keys())

        # 为每颗卫星分配不同颜色
        import matplotlib.cm as cm
        cmap = cm.get_cmap('tab20') if len(sats_to_plot) > 10 else cm.get_cmap('tab10')
        colors = [cmap(i / len(sats_to_plot)) for i in range(len(sats_to_plot))]

        for idx, prn in enumerate(sats_to_plot):
            if prn not in sp3_data.sats:
                continue

            sat = sp3_data.sats[prn]
            color = colors[idx % len(colors)]

            # 转换 ECEF 到经纬度
            lon, lat = self._ecef_to_geodetic(sat.x, sat.y, sat.z)

            ax.scatter(lon, lat, color=color, alpha=0.6, s=10, label=f'{prn}')

        ax.set_xlabel('Longitude (deg)', fontsize=11, fontweight='bold')
        ax.set_ylabel('Latitude (deg)', fontsize=11, fontweight='bold')
        ax.set_title(f'GNSS Satellite Ground Track\n{sp3_data.start_time} ~ {sp3_data.end_time}',
                    fontsize=13, fontweight='bold')
        ax.grid(True, alpha=0.3, linestyle='--')
        
        # 设置经度范围为 -180 到 180
        ax.set_xlim(-180, 180)
        ax.set_ylim(-90, 90)

        if len(sats_to_plot) <= 10:
            ax.legend(loc='upper right', fontsize=9, ncol=2, framealpha=0.9)
        else:
            ax.legend(loc='center left', bbox_to_anchor=(1.05, 0.5),
                    fontsize=8, ncol=1, framealpha=0.9)

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"✅ Image saved: {save_path}")

        plt.close()

    def plot_clock_offset(self, sp3_data: SP3File, prns: Optional[list] = None,
                         save_path: Optional[str] = None):
        """
        绘制钟差曲线

        Args:
            sp3_data: SP3 文件数据
            prns: 要显示的卫星 PRN 列表
            save_path: 保存图片路径
        """
        fig = plt.figure(figsize=(12, 6))
        ax = fig.add_subplot(111)

        sats_to_plot = prns if prns else list(sp3_data.sats.keys())

        # 为每颗卫星分配不同颜色
        import matplotlib.cm as cm
        cmap = cm.get_cmap('tab20') if len(sats_to_plot) > 10 else cm.get_cmap('tab10')
        colors = [cmap(i / len(sats_to_plot)) for i in range(len(sats_to_plot))]

        for idx, prn in enumerate(sats_to_plot):
            if prn not in sp3_data.sats:
                continue

            sat = sp3_data.sats[prn]
            color = colors[idx % len(colors)]

            # 过滤无效的钟差值（999999.999999 表示缺失）
            valid_mask = sat.clock < 999900  # 过滤缺失值
            if not np.any(valid_mask):
                continue

            # 为每颗卫星生成自己的时间序列
            time_hours = np.arange(len(sat.x)) * sp3_data.interval / 3600
            time_hours = time_hours[valid_mask]
            clock_valid = sat.clock[valid_mask]

            ax.plot(time_hours, clock_valid, color=color,
                   alpha=0.8, linewidth=1.2, label=f'{prn}')

        ax.set_xlabel('Time (hours)', fontsize=11, fontweight='bold')
        ax.set_ylabel('Clock Offset (μs)', fontsize=11, fontweight='bold')
        ax.set_title(f'GNSS Satellite Clock Offset\n{sp3_data.start_time} ~ {sp3_data.end_time}',
                    fontsize=13, fontweight='bold')
        ax.grid(True, alpha=0.3, linestyle='--')

        if len(sats_to_plot) <= 10:
            ax.legend(loc='upper right', fontsize=9, ncol=2, framealpha=0.9)
        else:
            ax.legend(loc='center left', bbox_to_anchor=(1.05, 0.5),
                    fontsize=8, ncol=1, framealpha=0.9)

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"✅ Image saved: {save_path}")

        plt.close()

    def _draw_earth(self, ax):
        """绘制地球 3D 球体"""
        # 地球半径 (km)
        R = 6371.0

        # 生成球面
        u = np.linspace(0, 2 * np.pi, 50)
        v = np.linspace(0, np.pi, 50)
        x = R * np.outer(np.cos(u), np.sin(v))
        y = R * np.outer(np.sin(u), np.sin(v))
        z = R * np.outer(np.ones(np.size(u)), np.cos(v))

        ax.plot_surface(x, y, z, color='b', alpha=0.1)

    def _ecef_to_geodetic(self, x: np.ndarray, y: np.ndarray, z: np.ndarray):
        """
        ECEF 坐标转换为大地坐标 (WGS84)

        Args:
            x, y, z: ECEF 坐标 (km)

        Returns:
            lon, lat: 经度、纬度 (度)
        """
        # WGS84 椭球参数
        a = 6378.137  # 长半轴 (km)
        f = 1 / 298.257223563  # 扁率
        e2 = 2*f - f**2  # 第一偏心率平方

        # 经度
        lon = np.arctan2(y, x)

        # 纬度（迭代法）
        p = np.sqrt(x**2 + y**2)

        # 初始估计
        lat = np.arctan2(z, p * (1 - f))

        # 迭代改进
        for _ in range(5):
            N = a / np.sqrt(1 - e2 * np.sin(lat)**2)
            lat_new = np.arctan2(z + e2 * N * np.sin(lat), p)
            if np.all(np.abs(lat_new - lat) < 1e-10):
                break
            lat = lat_new

        return np.degrees(lon), np.degrees(lat)

    def print_summary(self, sp3_data: SP3File):
        """打印 SP3 文件摘要信息"""
        print("\n" + "="*50)
        print("SP3 File Summary")
        print("="*50)
        print(f"Version:           SP3-{sp3_data.version}")
        print(f"Start Time:        {sp3_data.start_time}")
        print(f"End Time:          {sp3_data.end_time}")
        print(f"Interval:          {sp3_data.interval} seconds")
        print(f"Total Epochs:      {sp3_data.epoch_count}")
        print(f"Total Satellites:  {sp3_data.sat_count}")
        print(f"Coord System:      {sp3_data.coord_system}")
        print(f"Data Type:         {sp3_data.data_type}")

        # 按系统统计卫星数量
        systems = {}
        for prn in sp3_data.sats:
            system = self._get_system_name(prn)
            systems[system] = systems.get(system, 0) + 1

        print("\nSatellite Systems:")
        for system, count in systems.items():
            print(f"  {system:12s}: {count} satellites")
        print("="*50 + "\n")

    def _get_system_name(self, prn: str) -> str:
        """根据 PRN 获取系统名称"""
        if prn.startswith('G'):
            return 'GPS'
        elif prn.startswith('R'):
            return 'GLONASS'
        elif prn.startswith('C'):
            return 'BeiDou'
        elif prn.startswith('E'):
            return 'Galileo'
        elif prn.startswith('J'):
            return 'QZSS'
        else:
            return 'Unknown'
