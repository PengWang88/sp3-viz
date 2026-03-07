#!/usr/bin/env python3
"""Generate all example plots for README.md"""

import sys
sys.path.insert(0, 'src')

from sp3_parser import SP3Parser
from visualizer import OrbitVisualizer
from coordinate_converter import itrs_to_gcrs
from datetime import timedelta
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import matplotlib.cm as cm
import numpy as np
import matplotlib
matplotlib.use('Agg')

sp3_file = '/home/project/GREAT-PVT/sample_data/PPPFLT_2023305/gnss/COD0MGXFIN_20233050000_01D_05M_ORB.SP3'

print("="*70)
print("Generating All Example Plots for README.md")
print("="*70)

parser = SP3Parser()
sp3_data = parser.parse(sp3_file)
viz = OrbitVisualizer()

# ==================== Example 1: GPS 3D Orbits (ITRS) ====================
print("\n[1/5] GPS 3D Orbits (ITRS) - First 10 satellites...")
viz.plot_orbit_3d(
    sp3_data,
    prns=['G01', 'G02', 'G03', 'G04', 'G05', 'G06', 'G07', 'G08', 'G09', 'G10'],
    show_earth=False,
    save_path='examples/img_gps_3d_itrs.png'
)

# ==================== Example 2: BeiDou Mixed Constellation ====================
print("[2/5] BeiDou Mixed Constellation - Different orbit types...")
viz.plot_orbit_3d(
    sp3_data,
    prns=['C01', 'C06', 'C11', 'C12', 'C13'],
    show_earth=False,
    save_path='examples/img_beidou_mixed.png'
)

# ==================== Example 3: Multi-GNSS Ground Tracks ====================
print("[3/5] Multi-GNSS Ground Tracks - GPS, GLONASS, Galileo, BeiDou...")
viz.plot_ground_track(
    sp3_data,
    prns=['G01', 'G02', 'R01', 'E02', 'C06'],
    save_path='examples/img_multi_gnss_ground_track.png'
)

# ==================== Example 4: Multi-GNSS Clock Offsets ====================
print("[4/5] Multi-GNSS Clock Offsets - Cross-system comparison...")
viz.plot_clock_offset(
    sp3_data,
    prns=['G01', 'G02', 'R01', 'E02', 'C06'],
    save_path='examples/img_multi_gnss_clock.png'
)

# ==================== Example 5: GPS in GCRS (Inertial) ====================
print("[5/5] GPS Orbits in GCRS (Inertial) - Showing Earth rotation...")
from matplotlib.cm import get_cmap as get_cmap_func

fig = plt.figure(figsize=(12, 10))
ax = fig.add_subplot(111, projection='3d')

satellites = ['G01', 'G02', 'G03', 'G04', 'G05']
cmap = get_cmap_func('tab10')
colors = [cmap(i / len(satellites)) for i in range(len(satellites))]

for idx, prn in enumerate(satellites):
    if prn not in sp3_data.sats:
        continue

    sat = sp3_data.sats[prn]
    color = colors[idx]

    print(f"  Converting {prn} to GCRS...")
    x_gcrs = []
    y_gcrs = []
    z_gcrs = []

    for i in range(len(sat.x)):
        epoch_time = sp3_data.start_time + timedelta(seconds=i * sp3_data.interval)
        x_g, y_g, z_g = itrs_to_gcrs(sat.x[i], sat.y[i], sat.z[i], epoch_time)
        x_gcrs.append(x_g)
        y_gcrs.append(y_g)
        z_gcrs.append(z_g)

    ax.plot(x_gcrs, y_gcrs, z_gcrs, color=color, alpha=0.8,
            linewidth=1.2, label=f'{prn}')

ax.set_xlabel('X (km)', fontsize=12, fontweight='bold')
ax.set_ylabel('Y (km)', fontsize=12, fontweight='bold')
ax.set_zlabel('Z (km)', fontsize=12, fontweight='bold')
ax.set_title(f'GPS Orbits in GCRS (Inertial Frame)\n{sp3_data.start_time} ~ {sp3_data.end_time}',
            fontsize=14, fontweight='bold', pad=15)

ax.tick_params(axis='x', labelsize=10)
ax.tick_params(axis='y', labelsize=10)
ax.tick_params(axis='z', labelsize=10)
ax.grid(True, alpha=0.3, linestyle='--')

# Equal aspect ratio
all_coords = []
for prn in satellites:
    if prn in sp3_data.sats:
        all_coords.extend(sp3_data.sats[prn].x)
        all_coords.extend(sp3_data.sats[prn].y)
        all_coords.extend(sp3_data.sats[prn].z)

if all_coords:
    max_range = max(max(all_coords), -min(all_coords))
    limit = max_range * 1.05
    ax.set_xlim(-limit, limit)
    ax.set_ylim(-limit, limit)
    ax.set_zlim(-limit, limit)

ax.view_init(elev=20, azim=45)
ax.legend(loc='upper right', fontsize=9, ncol=2, framealpha=0.9)

plt.tight_layout()
plt.savefig('examples/img_gps_gcrs.png', dpi=300, bbox_inches='tight')
plt.close()

print("✅ GCRS plot saved")

# ==================== Summary ====================
print("\n" + "="*70)
print("✅ All Example Plots Generated Successfully!")
print("="*70)
print("\nGenerated images:")
print("  1. examples/img_gps_3d_itrs.png")
print("     - GPS 3D orbits in ITRS (Earth-fixed)")
print("     - Shows constellation structure")
print()
print("  2. examples/img_beidou_mixed.png")
print("     - BeiDou mixed constellation (GEO/IGSO/MEO)")
print("     - Demonstrates different orbit types")
print()
print("  3. examples/img_multi_gnss_ground_track.png")
print("     - Multi-GNSS ground tracks")
print("     - Shows coverage patterns")
print()
print("  4. examples/img_multi_gnss_clock.png")
print("     - Multi-GNSS clock offsets")
print("     - Cross-system comparison")
print()
print("  5. examples/img_gps_gcrs.png")
print("     - GPS orbits in GCRS (inertial)")
print("     - Shows Earth rotation")
print("="*70)
