#!/usr/bin/env python3
"""Check clock offset data"""

import sys
sys.path.insert(0, 'src')
import numpy as np

from sp3_parser import SP3Parser

sp3_file = '/home/project/GREAT-PVT/sample_data/PPPFLT_2023305/gnss/COD0MGXFIN_20233050000_01D_05M_ORB.SP3'

parser = SP3Parser()
sp3_data = parser.parse(sp3_file)

# Check C06 satellite
prn = 'C06'
sat = sp3_data.sats[prn]

print(f"Satellite {prn} clock offset data (first 10 points):")
print("Index | Clock (μs)")
print("-" * 30)
for i in range(min(10, len(sat.clock))):
    print(f"{i:5d} | {sat.clock[i]:.6f}")

print(f"\nMin: {np.min(sat.clock):.6f} μs")
print(f"Max: {np.max(sat.clock):.6f} μs")
print(f"Mean: {np.mean(sat.clock):.6f} μs")
print(f"Std: {np.std(sat.clock):.6f} μs")
