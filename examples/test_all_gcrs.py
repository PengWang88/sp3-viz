#!/usr/bin/env python3
"""Plot all GPS and BeiDou satellites in GCRS (inertial) coordinate system"""

import sys
sys.path.insert(0, 'src')

from sp3_parser import SP3Parser
from coordinate_converter import itrs_to_gcrs
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from datetime import timedelta
import matplotlib
matplotlib.use('Agg')

sp3_file = '/home/project/GREAT-PVT/sample_data/PPPFLT_2023305/gnss/COD0MGXFIN_20233050000_01D_05M_ORB.SP3'

print(f"Parsing SP3 file: {sp3_file}")

parser = SP3Parser()
sp3_data = parser.parse(sp3_file)

# Get all GPS satellites (G01-G32)
gps_prns = [f'G{str(i).zfill(2)}' for i in range(1, 33)]
gps_prns = [prn for prn in gps_prns if prn in sp3_data.sats]

# Get all BeiDou satellites (C01-C46)
beidou_prns = [f'C{str(i).zfill(2)}' for i in range(1, 47)]
beidou_prns = [prn for prn in beidou_prns if prn in sp3_data.sats]

print(f"\nFound {len(gps_prns)} GPS satellites")
print(f"Found {len(beidou_prns)} BeiDou satellites")

# ==================== GPS Orbits in GCRS ====================
print(f"\n{'='*60}")
print("Converting GPS satellites from ITRS to GCRS...")
print('='*60)

fig1 = plt.figure(figsize=(12, 10))
ax1 = fig1.add_subplot(111, projection='3d')

# Colors
import matplotlib.cm as cm
cmap = cm.get_cmap('tab20')
gps_colors = [cmap(i / len(gps_prns)) for i in range(len(gps_prns))]

for idx, prn in enumerate(gps_prns[:20]):  # Limit to 20 for clarity
    sat = sp3_data.sats[prn]
    color = gps_colors[idx]

    # Convert all points from ITRS to GCRS
    if idx % 5 == 0:
        print(f"  [{idx+1}/{min(20, len(gps_prns))}] Converting {prn}...")

    x_gcrs = []
    y_gcrs = []
    z_gcrs = []

    for i in range(len(sat.x)):
        epoch_time = sp3_data.start_time + timedelta(seconds=i * sp3_data.interval)
        x_g, y_g, z_g = itrs_to_gcrs(sat.x[i], sat.y[i], sat.z[i], epoch_time)
        x_gcrs.append(x_g)
        y_gcrs.append(y_g)
        z_gcrs.append(z_g)

    # Plot in GCRS
    ax1.plot(x_gcrs, y_gcrs, z_gcrs, color=color, alpha=0.8,
            linewidth=1.2, label=f'{prn}')

# Set labels and title
ax1.set_xlabel('X (km)', fontsize=12, fontweight='bold')
ax1.set_ylabel('Y (km)', fontsize=12, fontweight='bold')
ax1.set_zlabel('Z (km)', fontsize=12, fontweight='bold')
ax1.set_title(f'All GPS Satellites in GCRS (Inertial) - First 20\n{sp3_data.start_time} ~ {sp3_data.end_time}',
            fontsize=14, fontweight='bold', pad=15)

ax1.tick_params(axis='x', labelsize=10)
ax1.tick_params(axis='y', labelsize=10)
ax1.tick_params(axis='z', labelsize=10)
ax1.grid(True, alpha=0.3, linestyle='--')

# Equal aspect ratio
all_coords = []
for prn in gps_prns[:20]:
    if prn in sp3_data.sats:
        all_coords.extend(sp3_data.sats[prn].x)
        all_coords.extend(sp3_data.sats[prn].y)
        all_coords.extend(sp3_data.sats[prn].z)

if all_coords:
    max_range = max(max(all_coords), -min(all_coords))
    limit = max_range * 1.05
    ax1.set_xlim(-limit, limit)
    ax1.set_ylim(-limit, limit)
    ax1.set_zlim(-limit, limit)

ax1.view_init(elev=20, azim=45)
ax1.legend(loc='upper right', fontsize=8, ncol=2, framealpha=0.9)

plt.tight_layout()
output_path1 = 'data/all_gps_orbits_gcrs.png'
plt.savefig(output_path1, dpi=300, bbox_inches='tight')
print(f"\n✅ GPS image saved: {output_path1}")
plt.close()

# ==================== BeiDou Orbits in GCRS ====================
print(f"\n{'='*60}")
print("Converting BeiDou satellites from ITRS to GCRS...")
print('='*60)

fig2 = plt.figure(figsize=(12, 10))
ax2 = fig2.add_subplot(111, projection='3d')

# Colors
beidou_colors = [cmap(i / len(beidou_prns)) for i in range(len(beidou_prns))]

for idx, prn in enumerate(beidou_prns[:20]):  # Limit to 20 for clarity
    sat = sp3_data.sats[prn]
    color = beidou_colors[idx]

    # Convert all points from ITRS to GCRS
    if idx % 5 == 0:
        print(f"  [{idx+1}/{min(20, len(beidou_prns))}] Converting {prn}...")

    x_gcrs = []
    y_gcrs = []
    z_gcrs = []

    for i in range(len(sat.x)):
        epoch_time = sp3_data.start_time + timedelta(seconds=i * sp3_data.interval)
        x_g, y_g, z_g = itrs_to_gcrs(sat.x[i], sat.y[i], sat.z[i], epoch_time)
        x_gcrs.append(x_g)
        y_gcrs.append(y_g)
        z_gcrs.append(z_g)

    # Plot in GCRS
    ax2.plot(x_gcrs, y_gcrs, z_gcrs, color=color, alpha=0.8,
            linewidth=1.2, label=f'{prn}')

# Set labels and title
ax2.set_xlabel('X (km)', fontsize=12, fontweight='bold')
ax2.set_ylabel('Y (km)', fontsize=12, fontweight='bold')
ax2.set_zlabel('Z (km)', fontsize=12, fontweight='bold')
ax2.set_title(f'All BeiDou Satellites in GCRS (Inertial) - First 20\n{sp3_data.start_time} ~ {sp3_data.end_time}',
            fontsize=14, fontweight='bold', pad=15)

ax2.tick_params(axis='x', labelsize=10)
ax2.tick_params(axis='y', labelsize=10)
ax2.tick_params(axis='z', labelsize=10)
ax2.grid(True, alpha=0.3, linestyle='--')

# Equal aspect ratio
all_coords = []
for prn in beidou_prns[:20]:
    if prn in sp3_data.sats:
        all_coords.extend(sp3_data.sats[prn].x)
        all_coords.extend(sp3_data.sats[prn].y)
        all_coords.extend(sp3_data.sats[prn].z)

if all_coords:
    max_range = max(max(all_coords), -min(all_coords))
    limit = max_range * 1.05
    ax2.set_xlim(-limit, limit)
    ax2.set_ylim(-limit, limit)
    ax2.set_zlim(-limit, limit)

ax2.view_init(elev=20, azim=45)
ax2.legend(loc='upper right', fontsize=8, ncol=2, framealpha=0.9)

plt.tight_layout()
output_path2 = 'data/all_beidou_orbits_gcrs.png'
plt.savefig(output_path2, dpi=300, bbox_inches='tight')
print(f"\n✅ BeiDou image saved: {output_path2}")
plt.close()

print("\n" + "="*60)
print("All conversions complete!")
print(f"GPS: {output_path1}")
print(f"BeiDou: {output_path2}")
print("="*60)
