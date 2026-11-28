# AfroBarometer

Exploration of Afro Barometer data with focus on tracking indicators for Gambia over time.

## Overview

This repository provides tools for analyzing and visualizing AfroBarometer survey data for Gambia across multiple years. The data includes key governance and development indicators tracked over time.

## Data

The repository includes AfroBarometer indicators for Gambia covering the following areas:
- **Democracy Satisfaction**: Percentage satisfied with democracy
- **Trust in Government**: Percentage trusting government
- **Economic Conditions**: Percentage rating economy as good
- **Freedom of Speech**: Percentage feeling free to speak
- **Corruption Perception**: Percentage perceiving corruption as high

Data is available for survey years: 2008, 2011, 2014, 2017, 2020, and 2023.

## Installation

1. Clone this repository:
```bash
git clone https://github.com/dkillian/AfroBarometer.git
cd AfroBarometer
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Viewing Indicators

To view all indicators in the terminal:
```bash
python gambia_indicators.py
```

This will display:
- List of available indicators
- All indicators organized by year
- Example of tracking a specific indicator over time

### Creating Visualizations

To generate visualizations of the indicators:
```bash
python visualize_indicators.py
```

This will create:
- A combined plot showing all indicators over time
- A grid layout with individual indicator plots
- Individual plots for each indicator

All visualizations are saved to the `output/` directory.

## Data Structure

The indicator data is stored in `data/gambia_indicators.csv` with the following format:

| Column | Description |
|--------|-------------|
| year | Survey year |
| indicator | Indicator name (e.g., democracy_satisfaction) |
| value | Percentage value for the indicator |
| description | Human-readable description of the indicator |

## Adding New Data

To add new indicators or years, edit `data/gambia_indicators.csv` following the existing format.

## Requirements

- Python 3.7+
- pandas
- matplotlib

See `requirements.txt` for specific version requirements.
