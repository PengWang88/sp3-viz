#!/usr/bin/env python3
"""Plot 3D orbits in GCRS (inertial) coordinate system"""

import sys
sys.path.insert(0, 'src')

from sp3_parser import SP3Parser
from coordinate_converter import itrs_to_gcrs
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from datetime import timedelta
import matplotlib.cm as cm
import numpy as np
import matplotlib
matplotlib.use('Agg')

sp3_file = '/home/project/GREAT-PVT/sample_data/PPPFLT_2023305/gnss/COD0MGXFIN_20233050000_01D_05M_ORB.SP3'

print(f"Parsing SP3 file: {sp3_file}")

parser = SP3Parser()
sp3_data = parser.parse(sp3_file)

# Select satellites to plot (fewer for cleaner view in GCRS)
satellites = ['G01', 'G02', 'G03', 'G04', 'G05']

print(f"\nConverting {len(satellites)} GPS satellites from ITRS to GCRS...")

# Create figure
fig = plt.figure(figsize=(12, 10))
ax = fig.add_subplot(111, projection='3d')

# Colors for each satellite
cmap = cm.get_cmap('tab10')
colors = [cmap(i / len(satellites)) for i in range(len(satellites))]

for idx, prn in enumerate(satellites):
    if prn not in sp3_data.sats:
        continue

    sat = sp3_data.sats[prn]
    color = colors[idx]

    # Convert all points from ITRS to GCRS
    print(f"  Converting {prn}...")
    x_gcrs = []
    y_gcrs = []
    z_gcrs = []

    for i in range(len(sat.x)):
        # Calculate time for this epoch
        epoch_time = sp3_data.start_time + timedelta(seconds=i * sp3_data.interval)

        # Convert ITRS to GCRS
        x_g, y_g, z_g = itrs_to_gcrs(sat.x[i], sat.y[i], sat.z[i], epoch_time)

        x_gcrs.append(x_g)
        y_gcrs.append(y_g)
        z_gcrs.append(z_g)

    # Plot in GCRS
    ax.plot(x_gcrs, y_gcrs, z_gcrs, color=color, alpha=0.8,
            linewidth=1.2, label=f'{prn}')

# Set labels and title
ax.set_xlabel('X (km)', fontsize=12, fontweight='bold')
ax.set_ylabel('Y (km)', fontsize=12, fontweight='bold')
ax.set_zlabel('Z (km)', fontsize=12, fontweight='bold')
ax.set_title(f'GNSS Satellite Orbits - GCRS (Inertial) Coordinate System\n{sp3_data.start_time} ~ {sp3_data.end_time}',
            fontsize=14, fontweight='bold', pad=15)

# Set ticks
ax.tick_params(axis='x', labelsize=10)
ax.tick_params(axis='y', labelsize=10)
ax.tick_params(axis='z', labelsize=10)

# Set grid
ax.grid(True, alpha=0.3, linestyle='--')

# Set equal aspect ratio
all_coords = x_gcrs + y_gcrs + z_gcrs
if all_coords:
    max_range = max(max(all_coords), -min(all_coords))
    limit = max_range * 1.05
    ax.set_xlim(-limit, limit)
    ax.set_ylim(-limit, limit)
    ax.set_zlim(-limit, limit)

# Set view angle
ax.view_init(elev=20, azim=45)

# Legend
ax.legend(loc='upper right', fontsize=9, ncol=2, framealpha=0.9)

plt.tight_layout()

output_path = 'data/gps_orbits_gcrs.png'
plt.savefig(output_path, dpi=300, bbox_inches='tight')
print(f"\n✅ Image saved: {output_path}")

plt.close()

print("\nDone!")
print("\nNote: In GCRS (inertial) coordinates, satellites orbit the Earth")
print("which appears to rotate opposite to Earth's rotation.")
