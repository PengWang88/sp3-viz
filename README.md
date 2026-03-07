# SP3-Viz

SP3 (Standard Product 3) Precise Ephemeris File Parser and Visualizer

## Features

- **Parse SP3 Files**: Support SP3-a/b/c formats
- **Multi-GNSS Support**: GPS, GLONASS, BeiDou, Galileo, QZSS
- **3D Orbit Visualization**: Plot satellite trajectories in ECEF coordinates
- **Ground Tracks**: Display longitude/latitude trajectories
- **Clock Offset Analysis**: Visualize satellite clock bias over time
- **Coordinate Transformations**: Convert between ITRS (Earth-fixed) and GCRS (inertial)

## Installation

### Requirements

- Python 3.8+
- NumPy >= 1.24.0
- Matplotlib >= 3.7.0
- Astropy >= 5.0 (for coordinate transformations)

```bash
pip install -r requirements.txt
```

## Quick Start

### Basic Usage

```python
from sp3_parser import SP3Parser
from visualizer import OrbitVisualizer

# Parse SP3 file
parser = SP3Parser()
sp3_data = parser.parse('path/to/file.sp3')

# Visualize
viz = OrbitVisualizer()
viz.print_summary(sp3_data)
viz.plot_orbit_3d(sp3_data, prns=['G01', 'G02'])
```

### Command Line Interface

```bash
# Parse and visualize
python src/main.py data/example.sp3

# Plot specific satellites
python src/main.py data/example.sp3 --prns G01 G02 G03

# Plot only BeiDou satellites
python src/main.py data/example.sp3 --system BeiDou

# Plot ground tracks
python src/main.py data/example.sp3 --type track

# Plot clock offsets
python src/main.py data/example.sp3 --type clock

# Save to file
python src/main.py data/example.sp3 --output plot.png
```

## Examples

### Example 1: GPS 3D Orbits (ITRS)

![GPS 3D Orbits ITRS](examples/img_gps_3d_itrs.png)

Shows 10 GPS satellites (G01-G10) in Earth-Centered, Earth-Fixed (ITRS) coordinates. Each satellite has a unique color, and orbits follow the constellation's characteristic ~55° inclination. This demonstrates the structured GPS constellation design.

### Example 2: BeiDou Mixed Constellation

![BeiDou Mixed Constellation](examples/img_beidou_mixed.png)

Demonstrates BeiDou's unique mixed constellation design:
- **GEO satellites** (C01): Nearly stationary over the equator
- **IGSO satellites** (C06): Figure-8 ground track pattern
- **MEO satellites** (C11-C13): Similar to GPS medium Earth orbits

This hybrid design provides excellent coverage over China and Asia-Pacific region.

### Example 3: Multi-GNSS Ground Tracks

![Multi-GNSS Ground Tracks](examples/img_multi_gnss_ground_track.png)

Ground track scatter plots showing satellite position over longitude/latitude for multiple GNSS systems:
- **GPS (G01, G02)**: Typical ~55° inclination MEO orbits
- **GLONASS (R01)**: ~65° inclination MEO orbits
- **Galileo (E02)**: ~56° inclination MEO orbits
- **BeiDou (C06)**: IGSO figure-8 pattern

Each point represents a 5-minute epoch, revealing global coverage patterns of different constellations.

### Example 4: Multi-GNSS Clock Offsets

![Multi-GNSS Clock Offsets](examples/img_multi_gnss_clock.png)

Clock bias comparison across different GNSS systems over 72 hours:
- **GPS satellites (G01, G02)**: ~160 μs baseline with smooth, linear drift (~0.02 μs/hour)
- **GLONASS (R01)**: Higher baseline (~200 μs) with different drift pattern due to cesium clocks
- **Galileo (E02)**: ~140 μs baseline, similar to GPS characteristics
- **BeiDou (C06)**: ~80 μs baseline with linear drift, different clock technology

This demonstrates how each GNSS system has unique clock characteristics affecting positioning accuracy.

### Example 5: GPS Orbits in GCRS (Inertial)

![GPS Orbits GCRS](examples/img_gps_gcrs.png)

Same GPS satellites plotted in Geocentric Celestial Reference System (GCRS), which is fixed in space. In this inertial frame:

- **Earth appears to rotate** (westward) opposite to its actual rotation
- **Satellite orbits appear more regular** as smooth ellipses/circles
- **Orbital mechanics analysis** is simplified in inertial frame

Key differences from ITRS:
- ITRS: Earth-fixed, satellites appear to spiral
- GCRS: Space-fixed, orbits follow classical Keplerian motion

This view is essential for:
- Orbit propagation and prediction
- Collision avoidance analysis
- Space situational awareness

## Project Structure

```
sp3-viz/
├── src/
│   ├── __init__.py           # Package initialization
│   ├── sp3_parser.py         # SP3 file parser
│   ├── visualizer.py          # Visualization module
│   ├── coordinate_converter.py # ITRS ↔ GCRS transformations
│   └── main.py               # CLI entry point
├── examples/                 # Example scripts and plots
├── tests/                    # Test files
├── data/                     # Sample SP3 files
├── docs/                     # Documentation
├── requirements.txt           # Python dependencies
├── README.md                 # This file
└── LICENSE                   # MIT License
```

## Coordinate Systems

### ITRS (Earth-Centered, Earth-Fixed)

- Reference frame: IGS14 (IGS realization of ITRF2014)
- Fixed to Earth's crust
- Rotates with Earth
- Units: kilometers
- Suitable for: positioning, mapping, ground-based applications

### GCRS (Geocentric Celestial Reference System)

- Reference frame: J2000
- Fixed in space (inertial)
- Does not rotate with Earth
- Units: kilometers
- Suitable for: orbital mechanics, propagation, navigation

## Supported SP3 Formats

- **SP3-a**: ASCII format with positions only
- **SP3-b**: Enhanced with velocities
- **SP3-c**: Modern format with accuracy estimates

## Supported GNSS Systems

| System | PRN Prefix | Satellites | Orbit Type |
|--------|------------|------------|-------------|
| GPS    | G01-G32    | 32         | MEO |
| GLONASS | R01-R32    | 24         | MEO |
| BeiDou  | C01-C46    | 46         | GEO/IGSO/MEO |
| Galileo | E01-E36    | 36         | MEO |
| QZSS    | J01-J07    | 7          | IGSO/GEO |

## Data Sources

Download SP3 files from:

- **IGS**: https://igs.org/
- **CODE**: http://www.aiub.unibe.ch/
- **GFZ**: https://www.gfz-potsdam.de/
- **MGEX**: Multi-GNSS Experiment products

## Citation

If you use this software in your research, please cite:

```bibtex
@software{sp3-viz,
  title={SP3-Viz: SP3 Precise Ephemeris Parser and Visualizer},
  author={Wang, Peng},
  year={2025},
  url={https://github.com/PengWang88/sp3-viz}
}
```

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Author

**Peng Wang** - [GitHub](https://github.com/PengWang88)

## Acknowledgments

- IGS (International GNSS Service) for SP3 format specification
- CODE (Center for Orbit Determination in Europe) for MGEX products
- Astropy team for coordinate transformation libraries
