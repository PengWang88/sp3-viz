#!/usr/bin/env python3
"""
ITRS (ECEF) → GCRS (J2000) 转换
使用 astropy 库进行精确转换
"""

import numpy as np
from datetime import datetime
from astropy.time import Time
from astropy.coordinates import ITRS, GCRS, EarthLocation
import astropy.units as u

def itrs_to_gcrs(x_km, y_km, z_km, time_utc):
    """
    ITRS (Earth-Centered, Earth-Fixed) → GCRS (J2000) 转换

    Args:
        x_km, y_km, z_km: ITRS 坐标 (km)
        time_utc: 观测时间 (datetime 对象)

    Returns:
        x_gcrs, y_gcrs, z_gcrs: GCRS 坐标 (km)
    """
    # 转换为米
    x_m = x_km * 1000
    y_m = y_km * 1000
    z_m = z_km * 1000

    # 创建时间对象
    time = Time(time_utc)

    # 创建 ITRS 坐标
    itrs = ITRS(x=x_m*u.m, y=y_m*u.m, z=z_m*u.m, obstime=time)

    # 转换为 GCRS (J2000)
    gcrs = itrs.transform_to(GCRS(obstime=time))

    # 返回千米
    # GCRS 对象需要转换为笛卡尔坐标
    cartesian = gcrs.cartesian
    return cartesian.x.value / 1000, cartesian.y.value / 1000, cartesian.z.value / 1000


def gcrs_to_itrs(x_km, y_km, z_km, time_utc):
    """
    GCRS (J2000) → ITRS (Earth-Centered, Earth-Fixed) 转换

    Args:
        x_km, y_km, z_km: GCRS 坐标 (km)
        time_utc: 观测时间 (datetime 对象)

    Returns:
        x_itrs, y_itrs, z_itrs: ITRS 坐标 (km)
    """
    # 转换为米
    x_m = x_km * 1000
    y_m = y_km * 1000
    z_m = z_km * 1000

    # 创建时间对象
    time = Time(time_utc)

    # 创建 GCRS 坐标
    from astropy.coordinates import CartesianRepresentation
    cart = CartesianRepresentation(x=x_m*u.m, y=y_m*u.m, z=z_m*u.m)
    gcrs = GCRS(cart, obstime=time)

    # 转换为 ITRS
    itrs = gcrs.transform_to(ITRS(obstime=time))

    # 返回千米
    cartesian = itrs.cartesian
    return cartesian.x.value / 1000, cartesian.y.value / 1000, cartesian.z.value / 1000


# 测试示例
if __name__ == '__main__':
    print("=" * 60)
    print("ITRS → GCRS 转换测试")
    print("=" * 60)

    # 示例坐标（某个卫星位置）
    x_itrs, y_itrs, z_itrs = 8390.694, -18306.107, -17476.870
    time_utc = datetime(2023, 11, 1, 0, 0, 0)

    print(f"\n输入 ITRS 坐标:")
    print(f"  X = {x_itrs:.3f} km")
    print(f"  Y = {y_itrs:.3f} km")
    print(f"  Z = {z_itrs:.3f} km")
    print(f"  时间: {time_utc}")

    # 转换
    x_gcrs, y_gcrs, z_gcrs = itrs_to_gcrs(x_itrs, y_itrs, z_itrs, time_utc)

    print(f"\n输出 GCRS 坐标:")
    print(f"  X = {x_gcrs:.3f} km")
    print(f"  Y = {y_gcrs:.3f} km")
    print(f"  Z = {z_gcrs:.3f} km")

    # 反向转换验证
    x_back, y_back, z_back = gcrs_to_itrs(x_gcrs, y_gcrs, z_gcrs, time_utc)

    print(f"\n反向转换验证:")
    print(f"  X = {x_back:.3f} km (误差: {abs(x_back - x_itrs):.6f})")
    print(f"  Y = {y_back:.3f} km (误差: {abs(y_back - y_itrs):.6f})")
    print(f"  Z = {z_back:.3f} km (误差: {abs(z_back - z_itrs):.6f})")

    print("\n" + "=" * 60)
