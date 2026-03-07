#!/usr/bin/env python3
"""Plot ground track for BeiDou satellite"""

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

# Plot BeiDou C06 satellite ground track
viz.plot_ground_track(
    sp3_data,
    prns=['C06'],
    save_path='data/beidou_ground_track.png'
)

print("\nDone! Image saved: data/beidou_ground_track.png")
