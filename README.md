# SP3-Viz

SP3 (Standard Product 3) Precise Ephemeris File Reader and Visualizer

## Features

- Parse SP3-a/b/c format files
- Visualize 3D satellite orbits
- Plot ground tracks
- Display clock offset curves
- Support multi-GNSS systems (GPS, GLONASS, BeiDou, Galileo, QZSS)

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python src/main.py data/example.sp3
```

## Project Structure

```
sp3-viz/
├── src/
│   ├── sp3_parser.py    # SP3 file parser
│   ├── visualizer.py     # Visualization module
│   └── main.py           # Main program
├── tests/                # Test files
├── data/                 # Sample data
└── docs/                 # Documentation
```
