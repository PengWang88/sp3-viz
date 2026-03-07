#!/usr/bin/env python3
"""Plot 3D orbits for all BeiDou satellites"""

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

# Get all BeiDou satellites (C01-C46, but file has 36)
beidou_prns = [f'C{str(i).zfill(2)}' for i in range(1, 47)]

# Filter to only satellites that exist in the file
existing_prns = [prn for prn in beidou_prns if prn in sp3_data.sats]

print(f"Plotting 3D orbits for {len(existing_prns)} BeiDou satellites...")

viz.plot_orbit_3d(
    sp3_data,
    prns=existing_prns,
    save_path='data/all_beidou_orbits.png'
)

print("\nDone! Image saved: data/all_beidou_orbits.png")
