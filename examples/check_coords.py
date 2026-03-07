#!/usr/bin/env python3
"""Check ECEF to geodetic conversion"""

import sys
sys.path.insert(0, 'src')

from sp3_parser import SP3Parser

sp3_file = '/home/project/GREAT-PVT/sample_data/PPPFLT_2023305/gnss/COD0MGXFIN_20233050000_01D_05M_ORB.SP3'

parser = SP3Parser()
sp3_data = parser.parse(sp3_file)

# Check first satellite
prn = 'G01'
sat = sp3_data.sats[prn]

print(f"Satellite {prn} ECEF coordinates (first 5 points):")
for i in range(5):
    x, y, z = sat.x[i], sat.y[i], sat.z[i]
    print(f"  [{i}] X={x:.3f}, Y={y:.3f}, Z={z:.3f} km")

print(f"\nDistance from Earth center:")
for i in range(5):
    dist = (sat.x[i]**2 + sat.y[i]**2 + sat.z[i]**2)**0.5
    print(f"  [{i}] {dist:.3f} km")
