#!/usr/bin/env python3
"""
SP3-Viz Example: Basic Usage
Parse SP3 file and visualize GPS satellites
"""

import sys
sys.path.insert(0, 'src')

from sp3_parser import SP3Parser
from visualizer import OrbitVisualizer

# SP3 file path (replace with your file)
sp3_file = 'data/example.sp3'

print(f"Parsing SP3 file: {sp3_file}")

# Parse SP3 file
parser = SP3Parser()
sp3_data = parser.parse(sp3_file)

# Create visualizer
viz = OrbitVisualizer()

# Display file summary
viz.print_summary(sp3_data)

# Plot 3D orbits for first 5 GPS satellites
print("\nPlotting 3D orbits...")
viz.plot_orbit_3d(
    sp3_data,
    prns=['G01', 'G02', 'G03', 'G04', 'G05'],
    save_path='example_orbit.png'
)

# Plot ground tracks
print("Plotting ground tracks...")
viz.plot_ground_track(
    sp3_data,
    prns=['G01'],
    save_path='example_ground_track.png'
)

# Plot clock offsets
print("Plotting clock offsets...")
viz.plot_clock_offset(
    sp3_data,
    prns=['G01', 'G02'],
    save_path='example_clock_offset.png'
)

print("\n✅ Done! Check the generated PNG files.")
