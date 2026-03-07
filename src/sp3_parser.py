"""
SP3 精密星历文件解析器
支持 SP3-a/b/c 格式
"""

import numpy as np
from dataclasses import dataclass, field
from typing import Dict, List, Optional
from datetime import datetime, timedelta


@dataclass
class SatellitePosition:
    """单颗卫星的位置数据"""
    prn: str                     # 卫星 PRN 编号 (如 G01, R12)
    x: np.ndarray                # X 坐标 (km)
    y: np.ndarray                # Y 坐标 (km)
    z: np.ndarray                # Z 坐标 (km)
    clock: np.ndarray            # 钟差 (μs)
    sigma_x: np.ndarray = None   # X 坐标精度估计
    sigma_y: np.ndarray = None   # Y 坐标精度估计
    sigma_z: np.ndarray = None   # Z 坐标精度估计
    sigma_clock: np.ndarray = None  # 钟差精度估计


@dataclass
class SP3File:
    """SP3 文件完整数据结构"""
    version: str                 # SP3 版本 (a/b/c)
    start_time: datetime         # 起始时间
    end_time: datetime           # 结束时间
    interval: int                # 采样间隔 (秒)
    sats: Dict[str, SatellitePosition]  # 卫星数据 {PRN: SatellitePosition}
    epoch_count: int = 0         # 历元总数
    sat_count: int = 0           # 卫星总数
    coord_system: str = 'IGS14'  # 坐标系
    data_type: str = 'P'         # 数据类型 (P=位置, V=速度)


class SP3Parser:
    """SP3 文件解析器"""

    def __init__(self):
        self.file = None

    def parse(self, filepath: str) -> SP3File:
        """
        解析 SP3 文件

        Args:
            filepath: SP3 文件路径

        Returns:
            SP3File 对象
        """
        print(f"正在解析: {filepath}")
        with open(filepath, 'r') as f:
            lines = f.readlines()

        sp3_data = SP3File(
            version='',
            start_time=None,
            end_time=None,
            interval=0,
            sats={}
        )

        # 解析文件头
        i = 0
        epoch_count = 0
        while i < len(lines):
            line = lines[i]
            rec_type = line[0]

            # 跳过空行
            if not line.strip():
                i += 1
                continue

            # 文件头记录
            if rec_type == '#':
                # 假设是 SP3-c 格式（现代格式）
                sp3_data.version = 'c'

                # 解析起始时间 (行 #d) - SP3-c 格式
                # 格式: #dP2023 11  1  0  0  0.00000000     289 d+D   IGS20 FIT AIUB
                #       或 #d 2023 11  1  0  0  0.00000000
                if line.startswith('#d'):
                    try:
                        # 跳过 P 或 V 标记，找到年份
                        line_after_d = line[3:]

                        # 提取年月日时分秒
                        parts = line_after_d.split()
                        if len(parts) >= 6:
                            year = int(parts[0].lstrip('PV'))  # 去掉可能的 P/V 前缀
                            month = int(parts[1])
                            day = int(parts[2])
                            hour = int(parts[3])
                            minute = int(parts[4])
                            second = float(parts[5])
                            sp3_data.start_time = datetime(year, month, day, hour, minute, int(second))
                    except (ValueError, IndexError):
                        pass

                # 解析历元数量和采样间隔 (行 ##)
                # 格式: ## 2286 259200.00000000   300.00000000 60249 0.0000000000000
                #       2286: 卫星数量
                #       259200: 数据跨度时间（秒）
                #       300: 采样间隔（秒）
                if line.startswith('##'):
                    parts = line.split()
                    if len(parts) >= 4:
                        sp3_data.sat_count = int(parts[1])
                        data_span = float(parts[2])
                        sp3_data.interval = int(float(parts[3]))
                        # 计算历元数
                        if sp3_data.interval > 0:
                            sp3_data.epoch_count = int(data_span / sp3_data.interval) + 1

            # 卫星 PRN 列表
            elif rec_type == '*':
                # 历元时间，后面跟着卫星数据
                epoch_count += 1
                i += 1
                continue

            # 卫星位置记录
            elif rec_type == 'P':
                # SP3 格式: PG01   8390.693701 -18306.107428 -17476.870106    163.283994
                # 分割行内容
                parts = line.split()

                if len(parts) < 5:
                    continue

                prn = parts[0][1:]  # 去掉 'P' 前缀

                if prn not in sp3_data.sats:
                    sp3_data.sats[prn] = SatellitePosition(
                        prn=prn,
                        x=[], y=[], z=[], clock=[]
                    )

                # 解析位置 (km) 和钟差 (μs)
                try:
                    # 位置在 SP3 文件中单位是 km，钟差单位是 μs
                    x = float(parts[1])
                    y = float(parts[2])
                    z = float(parts[3])
                    clock = float(parts[4])

                    sp3_data.sats[prn].x.append(x)
                    sp3_data.sats[prn].y.append(y)
                    sp3_data.sats[prn].z.append(z)
                    sp3_data.sats[prn].clock.append(clock)
                except (ValueError, IndexError):
                    pass

            i += 1

        # 转换列表为 numpy 数组
        for prn in sp3_data.sats:
            sat = sp3_data.sats[prn]
            sat.x = np.array(sat.x)
            sat.y = np.array(sat.y)
            sat.z = np.array(sat.z)
            sat.clock = np.array(sat.clock)

        # 计算结束时间
        if sp3_data.start_time and sp3_data.interval > 0:
            sp3_data.end_time = sp3_data.start_time + timedelta(
                seconds=sp3_data.interval * (sp3_data.epoch_count - 1)
            )

        # 更新卫星数量
        sp3_data.sat_count = len(sp3_data.sats)
        return sp3_data

    def get_satellite_system(self, prn: str) -> str:
        """根据 PRN 判断卫星系统"""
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

    def filter_by_system(self, sp3_data: SP3File, system: str) -> Dict[str, SatellitePosition]:
        """
        按卫星系统过滤

        Args:
            sp3_data: SP3 文件数据
            system: 系统名称 (GPS/GLONASS/BeiDou/Galileo/QZSS)

        Returns:
            过滤后的卫星字典
        """
        system_map = {
            'GPS': 'G',
            'GLONASS': 'R',
            'BeiDou': 'C',
            'Galileo': 'E',
            'QZSS': 'J'
        }

        prefix = system_map.get(system.upper(), '')
        if not prefix:
            return sp3_data.sats

        return {prn: sat for prn, sat in sp3_data.sats.items()
                if prn.startswith(prefix)}


if __name__ == '__main__':
    # 测试解析器
    parser = SP3Parser()
    print("SP3 解析器已就绪。请传入 SP3 文件路径进行测试。")
