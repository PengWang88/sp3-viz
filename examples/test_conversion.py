#!/usr/bin/env python3
"""Test ECEF to geodetic conversion"""

import sys
sys.path.insert(0, 'src')
import numpy as np

from sp3_parser import SP3Parser
from visualizer import OrbitVisualizer

sp3_file = '/home/project/GREAT-PVT/sample_data/PPPFLT_2023305/gnss/COD0MGXFIN_20233050000_01D_05M_ORB.SP3'

parser = SP3Parser()
sp3_data = parser.parse(sp3_file)

viz = OrbitVisualizer()

# Check G01 satellite conversion
prn = 'G01'
sat = sp3_data.sats[prn]

print(f"Satellite {prn} - First 5 points:")
print("\nECEF (km) -> Geodetic (deg)")
for i in range(5):
    lon, lat = viz._ecef_to_geodetic(np.array([sat.x[i]]), np.array([sat.y[i]]), np.array([sat.z[i]]))
    print(f"  [{i}] ({sat.x[i]:.3f}, {sat.y[i]:.3f}, {sat.z[i]:.3f}) -> ({lon[0]:.3f}, {lat[0]:.3f})")
