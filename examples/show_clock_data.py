#!/usr/bin/env python3
"""Show detailed clock offset data"""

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

print(f"Satellite {prn} - Complete Clock Offset Data")
print("=" * 60)
print(f"Time range: {sp3_data.start_time} ~ {sp3_data.end_time}")
print(f"Interval: {sp3_data.interval} seconds")
print(f"Total epochs: {len(sat.clock)}")
print()

# Find valid data
valid_mask = sat.clock < 999900
valid_count = np.sum(valid_mask)
invalid_count = len(sat.clock) - valid_count

print(f"Valid data points: {valid_count}")
print(f"Invalid/Missing: {invalid_count}")
print()

# Statistics for valid data
valid_clock = sat.clock[valid_mask]
print("Clock Offset Statistics (valid data only):")
print("-" * 60)
print(f"Min:    {np.min(valid_clock):.6f} μs")
print(f"Max:    {np.max(valid_clock):.6f} μs")
print(f"Mean:   {np.mean(valid_clock):.6f} μs")
print(f"Median: {np.median(valid_clock):.6f} μs")
print(f"Std:    {np.std(valid_clock):.6f} μs")
print(f"Range:  {np.max(valid_clock) - np.min(valid_clock):.6f} μs")
print()

# First 20 valid points
print("First 20 valid data points:")
print("-" * 60)
print(f"{'Index':>6} | {'Time (h)':>10} | {'Clock (μs)':>12}")
print("-" * 60)

valid_indices = np.where(valid_mask)[0][:20]
for idx in valid_indices:
    time_hours = idx * sp3_data.interval / 3600
    print(f"{idx:6d} | {time_hours:10.3f} | {sat.clock[idx]:12.6f}")

print()
print("Last 5 valid data points:")
print("-" * 60)
print(f"{'Index':>6} | {'Time (h)':>10} | {'Clock (μs)':>12}")
print("-" * 60)

valid_indices = np.where(valid_mask)[0][-5:]
for idx in valid_indices:
    time_hours = idx * sp3_data.interval / 3600
    print(f"{idx:6d} | {time_hours:10.3f} | {sat.clock[idx]:12.6f}")
