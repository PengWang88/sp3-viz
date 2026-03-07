#!/usr/bin/env python3
"""Generate single-line clock offset example"""

import sys
sys.path.insert(0, 'src')

from sp3_parser import SP3Parser
from visualizer import OrbitVisualizer
import matplotlib
matplotlib.use('Agg')

sp3_file = '/home/project/GREAT-PVT/sample_data/PPPFLT_2023305/gnss/COD0MGXFIN_20233050000_01D_05M_ORB.SP3'

print("Generating single-line clock offset example...")

parser = SP3Parser()
sp3_data = parser.parse(sp3_file)

viz = OrbitVisualizer()

# Plot only G01 satellite clock offset (single line)
viz.plot_clock_offset(
    sp3_data,
    prns=['G01'],
    save_path='examples/img_clock_offset.png'
)

print("✅ Clock offset example generated (single line)")
