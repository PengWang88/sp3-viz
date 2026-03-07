#!/usr/bin/env python3
"""Plot clock offset for multiple satellites"""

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

# Plot multiple satellites from different systems
satellites = ['G01', 'G02', 'R01', 'E02', 'C06']

print(f"Plotting clock offsets for {len(satellites)} satellites:")
for sat in satellites:
    print(f"  - {sat}")

viz.plot_clock_offset(
    sp3_data,
    prns=satellites,
    save_path='data/multi_satellite_clock_offset.png'
)

print("\nDone! Image saved: data/multi_satellite_clock_offset.png")
