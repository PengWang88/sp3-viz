#!/usr/bin/env python3
"""Generate example plots for README.md"""

import sys
sys.path.insert(0, 'src')

from sp3_parser import SP3Parser
from visualizer import OrbitVisualizer
import matplotlib
matplotlib.use('Agg')

sp3_file = '/home/project/GREAT-PVT/sample_data/PPPFLT_2023305/gnss/COD0MGXFIN_20233050000_01D_05M_ORB.SP3'

print("="*60)
print("Generating Example Plots for README.md")
print("="*60)

parser = SP3Parser()
sp3_data = parser.parse(sp3_file)
viz = OrbitVisualizer()

# Example 1: GPS 3D orbits (ITRS)
print("\n[1/5] GPS 3D orbits (ITRS)...")
viz.plot_orbit_3d(
    sp3_data,
    prns=['G01', 'G02', 'G03', 'G04', 'G05'],
    show_earth=False,
    save_path='examples/img_gps_3d_itrs.png'
)

# Example 2: BeiDou 3D orbits (showing mixed constellation)
print("[2/5] BeiDou 3D orbits (ITRS)...")
viz.plot_orbit_3d(
    sp3_data,
    prns=['C01', 'C06', 'C11', 'C12', 'C13'],
    show_earth=False,
    save_path='examples/img_beidou_3d_itrs.png'
)

# Example 3: Ground track scatter plot
print("[3/5] Ground track (scatter)...")
viz.plot_ground_track(
    sp3_data,
    prns=['G01', 'R01', 'E02', 'C06'],
    save_path='examples/img_ground_track.png'
)

# Example 4: Clock offset comparison
print("[4/5] Clock offset comparison...")
viz.plot_clock_offset(
    sp3_data,
    prns=['G01', 'G02', 'R01', 'E02', 'C06'],
    save_path='examples/img_clock_offset.png'
)

# Example 5: GPS orbits in GCRS (inertial)
print("[5/5] GPS orbits in GCRS (inertial)...")
from coordinate_converter import itrs_to_gcrs
from datetime import timedelta
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import matplotlib.cm as cm

fig = plt.figure(figsize=(12, 10))
ax = fig.add_subplot(111, projection='3d')

satellites = ['G01', 'G02', 'G03', 'G04', 'G05']
cmap = cm.get_cmap('tab10')
colors = [cmap(i / len(satellites)) for i in range(len(satellites))]

for idx, prn in enumerate(satellites):
    if prn not in sp3_data.sats:
        continue

    sat = sp3_data.sats[prn]
    color = colors[idx]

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
ax.set_title(f'GPS Orbits in GCRS (Inertial) - First 5 Satellites\n{sp3_data.start_time} ~ {sp3_data.end_time}',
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

print("\n" + "="*60)
print("✅ All example plots generated successfully!")
print("="*60)
print("\nGenerated files:")
print("  - examples/img_gps_3d_itrs.png")
print("  - examples/img_beidou_3d_itrs.png")
print("  - examples/img_ground_track.png")
print("  - examples/img_clock_offset.png")
print("  - examples/img_gps_gcrs.png")
print("="*60)
