#!/usr/bin/env python3
"""Simple usage example for SP3-Viz"""

import sys
sys.path.insert(0, 'src')

from sp3_parser import SP3Parser
from visualizer import OrbitVisualizer
import matplotlib
matplotlib.use('Agg')

# SP3 file path
sp3_file = '/home/project/GREAT-PVT/sample_data/PPPFLT_2023305/gnss/COD0MGXFIN_20233050000_01D_05M_ORB.SP3'

print(f"Parsing SP3 file: {sp3_file}")

# Parse file
parser = SP3Parser()
sp3_data = parser.parse(sp3_file)

# Visualize
viz = OrbitVisualizer()
viz.print_summary(sp3_data)

# Plot 3D orbit (GPS satellites)
viz.plot_orbit_3d(
    sp3_data,
    prns=['G01', 'G02', 'G03', 'G04', 'G05'],
    save_path='data/example_orbit.png'
)

# Plot clock offset
viz.plot_clock_offset(
    sp3_data,
    prns=['G01', 'G02'],
    save_path='data/example_clock.png'
)

print("\nDone! Images saved to data/ directory")
