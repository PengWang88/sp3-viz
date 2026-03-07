#!/usr/bin/env python3
"""Plot all GPS satellites"""

import sys
sys.path.insert(0, 'src')

from sp3_parser import SP3Parser
from visualizer import OrbitVisualizer
import matplotlib
matplotlib.use('Agg')

sp3_file = '/home/project/GREAT-PVT/sample_data/PPPFLT_2023305/gnss/COD0MGXFIN_20233050000_01D_05M_ORB.SP3'

print(f"Parsing SP3 file: {sp3_file}")

parser = SP3Parser()
sp3_data = parser.parse(sp3_file)

viz = OrbitVisualizer()

# Get all GPS satellites (G01-G32)
gps_prns = [f'G{str(i).zfill(2)}' for i in range(1, 33)]

print(f"Plotting {len(gps_prns)} GPS satellites...")

# Plot all GPS satellites 3D orbits
viz.plot_orbit_3d(
    sp3_data,
    prns=gps_prns,
    show_earth=True,
    save_path='data/all_gps_orbits.png'
)

print("\nDone! Image saved: data/all_gps_orbits.png")
