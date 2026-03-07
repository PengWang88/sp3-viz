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
        plt.style.use('seaborn-v0_8-darkgrid')

    def plot_orbit_3d(self, sp3_data: SP3File, prns: Optional[list] = None,
                      show_earth: bool = True, save_path: Optional[str] = None):
        """
        绘制 3D 轨道

        Args:
            sp3_data: SP3 文件数据
            prns: 要显示的卫星 PRN 列表，None 则显示全部
            show_earth: 是否显示地球
            save_path: 保存图片路径，None 则不保存
        """
        fig = plt.figure(figsize=self.figsize)
        ax = fig.add_subplot(111, projection='3d')

        # 绘制地球
        if show_earth:
            self._draw_earth(ax)

        # 过滤卫星
        sats_to_plot = prns if prns else list(sp3_data.sats.keys())

        # 为每个卫星系统分配颜色
        color_map = {
            'G': 'blue',      # GPS
            'R': 'red',       # GLONASS
            'C': 'orange',    # BeiDou
            'E': 'green',     # Galileo
            'J': 'purple'     # QZSS
        }

        # 绘制轨道
        for prn in sats_to_plot:
            if prn not in sp3_data.sats:
                continue

            sat = sp3_data.sats[prn]
            system_prefix = prn[0]
            color = color_map.get(system_prefix, 'gray')

            ax.plot(sat.x, sat.y, sat.z, color=color, alpha=0.6,
                    linewidth=1, label=f'{prn}')

            # 标记起点和终点
            ax.scatter([sat.x[0]], [sat.y[0]], [sat.z[0]],
                      color=color, marker='o', s=50, alpha=0.8)
            ax.scatter([sat.x[-1]], [sat.y[-1]], [sat.z[-1]],
                      color=color, marker='s', s=50, alpha=0.8)

        ax.set_xlabel('X (km)')
        ax.set_ylabel('Y (km)')
        ax.set_zlabel('Z (km)')
        ax.set_title(f'GNSS Satellite Orbit (SP3)\n{sp3_data.start_time} ~ {sp3_data.end_time}')

        # 简化图例（避免卫星太多时图例过长）
        if len(sats_to_plot) <= 20:
            ax.legend(loc='upper right', fontsize=8)
        else:
            # 按系统分组显示
            legend_elements = []
            for system, color in color_map.items():
                if any(prn.startswith(system) for prn in sats_to_plot):
                    legend_elements.append(plt.Line2D([0], [0], color=color,
                                                       label=f'{system}'))
            ax.legend(handles=legend_elements, loc='upper right')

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

        color_map = {
            'G': 'blue', 'R': 'red', 'C': 'orange', 'E': 'green', 'J': 'purple'
        }

        for prn in sats_to_plot:
            if prn not in sp3_data.sats:
                continue

            sat = sp3_data.sats[prn]
            system_prefix = prn[0]
            color = color_map.get(system_prefix, 'gray')

            # 转换 ECEF 到经纬度
            lon, lat = self._ecef_to_geodetic(sat.x, sat.y, sat.z)

            ax.plot(lon, lat, color=color, alpha=0.6, linewidth=1, label=f'{prn}')

        ax.set_xlabel('Longitude (deg)')
        ax.set_ylabel('Latitude (deg)')
        ax.set_title(f'GNSS Satellite Ground Track\n{sp3_data.start_time} ~ {sp3_data.end_time}')
        ax.grid(True, alpha=0.3)

        if len(sats_to_plot) <= 10:
            ax.legend(loc='upper right', fontsize=8)
        else:
            legend_elements = []
            for system, color in color_map.items():
                if any(prn.startswith(system) for prn in sats_to_plot):
                    legend_elements.append(plt.Line2D([0], [0], color=color,
                                                       label=f'{system}'))
            ax.legend(handles=legend_elements, loc='upper right')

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

        color_map = {
            'G': 'blue', 'R': 'red', 'C': 'orange', 'E': 'green', 'J': 'purple'
        }

        for prn in sats_to_plot:
            if prn not in sp3_data.sats:
                continue

            sat = sp3_data.sats[prn]
            system_prefix = prn[0]
            color = color_map.get(system_prefix, 'gray')

            # 为每颗卫星生成自己的时间序列
            time_hours = np.arange(len(sat.x)) * sp3_data.interval / 3600

            ax.plot(time_hours, sat.clock * 1e6, color=color,
                   alpha=0.6, linewidth=1, label=f'{prn}')

        ax.set_xlabel('Time (hours)')
        ax.set_ylabel('Clock Offset (μs)')
        ax.set_title(f'GNSS Satellite Clock Offset\n{sp3_data.start_time} ~ {sp3_data.end_time}')
        ax.grid(True, alpha=0.3)

        if len(sats_to_plot) <= 10:
            ax.legend(loc='upper right', fontsize=8)
        else:
            legend_elements = []
            for system, color in color_map.items():
                if any(prn.startswith(system) for prn in sats_to_plot):
                    legend_elements.append(plt.Line2D([0], [0], color=color,
                                                       label=f'{system}'))
            ax.legend(handles=legend_elements, loc='upper right')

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
        ECEF 坐标转换为大地坐标

        Args:
            x, y, z: ECEF 坐标 (km)

        Returns:
            lon, lat: 经度、纬度 (度)
        """
        # WGS84 椭球参数
        a = 6378.137  # 长半轴 (km)
        e2 = 0.00669437999014  # 偏心率平方

        p = np.sqrt(x**2 + y**2)
        theta = np.arctan2(z * a, p * np.sqrt(1 - e2))

        # 经度
        lon = np.arctan2(y, x)

        # 纬度
        sin_theta = np.sin(theta)
        cos_theta = np.cos(theta)
        num = z + (a**2 * e2 * sin_theta**3) / np.sqrt(1 - e2 * sin_theta**2)
        den = p - a**2 * e2 * cos_theta**3
        lat = np.arctan2(num, den)

        return np.degrees(lon), np.degrees(lat)

    def print_summary(self, sp3_data: SP3File):
        """打印 SP3 文件摘要信息"""
        print("\n" + "="*50)
        print("SP3 文件摘要")
        print("="*50)
        print(f"版本:           SP3-{sp3_data.version}")
        print(f"起始时间:       {sp3_data.start_time}")
        print(f"结束时间:       {sp3_data.end_time}")
        print(f"采样间隔:       {sp3_data.interval} 秒")
        print(f"历元总数:       {sp3_data.epoch_count}")
        print(f"卫星总数:       {sp3_data.sat_count}")
        print(f"坐标系:         {sp3_data.coord_system}")
        print(f"数据类型:       {sp3_data.data_type}")

        # 按系统统计卫星数量
        systems = {}
        for prn in sp3_data.sats:
            system = self._get_system_name(prn)
            systems[system] = systems.get(system, 0) + 1

        print("\n卫星系统分布:")
        for system, count in systems.items():
            print(f"  {system:12s}: {count} 颗")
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
