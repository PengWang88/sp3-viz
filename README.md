# SP3-Viz

SP3 (Standard Product 3) Precise Ephemeris File Parser and Visualizer

## Features

- **Parse SP3 Files**: Support SP3-a/b/c formats
- **Multi-GNSS Support**: GPS, GLONASS, BeiDou, Galileo, QZSS
- **3D Orbit Visualization**: Plot satellite trajectories in ECEF coordinates
- **Ground Tracks**: Display longitude/latitude trajectories
- **Clock Offset Analysis**: Visualize satellite clock bias over time
- **Coordinate Transformations**: Convert between ITRS (Earth-fixed) and GCRS (inertial)

## Examples

### Example 1: GPS 3D Orbits (ITRS)

![GPS 3D Orbits ITRS](examples/img_gps_3d_itrs.png)

Shows 5 GPS satellites (G01-G05) in Earth-Centered, Earth-Fixed (ITRS) coordinates. Each satellite has a unique color, and the orbits follow the constellation's characteristic ~55° inclination.

### Example 2: BeiDou Mixed Constellation

![BeiDou 3D Orbits ITRS](examples/img_beidou_3d_itrs.png)

Demonstrates BeiDou's mixed constellation: GEO satellites (C01-C05), IGSO satellites (C06-C10), and MEO satellites (C11+). The "figure-8" pattern of IGSO satellites is clearly visible.

### Example 3: Ground Tracks

![Ground Track](examples/img_ground_track.png)

Ground track scatter plot showing satellite position over longitude/latitude. Each point represents a 5-minute epoch, revealing the satellite's coverage pattern.

### Example 4: Clock Offsets

![Clock Offset](examples/img_clock_offset.png)

Clock bias comparison across different GNSS systems (GPS, GLONASS, Galileo, BeiDou). Each satellite has unique clock characteristics, showing typical atomic clock drift over 72 hours.

### Example 5: GPS Orbits in GCRS (Inertial)

![GPS Orbits GCRS](examples/img_gps_gcrs.png)

Same GPS satellites plotted in Geocentric Celestial Reference System (GCRS), which is fixed in space. In this inertial frame, satellite orbits appear more regular, and Earth's rotation is visible.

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

## Project Structure

```
sp3-viz/
├── src/
│   ├── __init__.py           # Package initialization
│   ├── sp3_parser.py         # SP3 file parser
│   ├── visualizer.py          # Visualization module
│   ├── coordinate_converter.py # ITRS ↔ GCRS transformations
│   └── main.py               # CLI entry point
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

| System | PRN Prefix | Satellites |
|--------|------------|------------|
| GPS    | G01-G32    | 32         |
| GLONASS | R01-R32    | 24         |
| BeiDou  | C01-C46    | 46         |
| Galileo | E01-E36    | 36         |
| QZSS    | J01-J07    | 7          |

## Examples

### Example 1: Parse and Visualize

```python
import sys
sys.path.insert(0, 'src')

from sp3_parser import SP3Parser
from visualizer import OrbitVisualizer

# Parse SP3 file
parser = SP3Parser()
sp3_data = parser.parse('data/example.sp3')

# Create visualizer
viz = OrbitVisualizer()

# Show summary
viz.print_summary(sp3_data)

# Plot 3D orbits
viz.plot_orbit_3d(sp3_data, prns=['G01', 'G02', 'G03'])
```

### Example 2: Coordinate Transformation

```python
from src.coordinate_converter import itrs_to_gcrs
from datetime import datetime

# ITRS coordinates (from SP3 file)
x_itrs, y_itrs, z_itrs = 8390.694, -18306.107, -17476.870
time_utc = datetime(2023, 11, 1, 0, 0, 0)

# Convert to GCRS (inertial)
x_gcrs, y_gcrs, z_gcrs = itrs_to_gcrs(x_itrs, y_itrs, z_itrs, time_utc)
```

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
