#!/usr/bin/env python3
"""Test 3D orbit with single satellite"""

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

# Plot only G01 satellite 3D orbit
viz.plot_orbit_3d(
    sp3_data,
    prns=['G01'],
    show_earth=True,
    save_path='data/single_satellite_orbit.png'
)

print("\nDone! Image saved: data/single_satellite_orbit.png")
