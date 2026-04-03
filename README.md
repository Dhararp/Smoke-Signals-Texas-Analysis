# Smoke Signals: A Data-Driven Analysis of Active Tobacco Retailers in Texas

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-orange)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-green)
![Seaborn](https://img.shields.io/badge/Seaborn-Statistical%20Plots-blueviolet)

## Overview
This project presents a comprehensive, data-driven analysis of active tobacco and e-cigarette retailers across the state of Texas. Originally developed as part of a Data Science Toolbox curriculum, the project utilizes robust Python data-handling libraries to extract, clean, analyze, and visualize high-volume geographic and permit-based data. 

The primary business objective is to identify key retail trends, spatial distributions, and permit issuance velocities to empower stakeholders, public health officials, and market researchers with actionable insights regarding the tobacco marketplace.

## Key Insights & Objectives
The analysis systematically addresses the following critical dimensions:
1. **Permit Classification Analysis**: Evaluates the competitive landscape by segmenting 'E-CIG RETAILERS' vs. 'CIG/TOB RETAILERS'.
2. **Geographical Density**: Identifies the top 10 cities and counties hosting the highest concentration of active retail permits.
3. **Temporal Trends**: Highlights the historical trajectory of newly issued permits to determine market saturation and growth velocity over time.
4. **Market Share Distribution**: Assesses relative market share across specialized ZIP codes using proportional metrics.
5. **Statistical Rigor**: Implements Interquartile Range (IQR) and Z-score statistical methodologies to identify numerical outliers and anomalies within the dataset.

## Architecture & Code Quality
The codebase has been meticulously structured to adhere to software engineering best practices:
- **Modularity**: Code is decoupled into autonomous, single-responsibility functions (e.g., `load_data()`, `explore_data()`, `analyze_outliers()`, and `visualize_data()`) ensuring high maintainability and testability.
- **Robust Exception Handling**: Failsafes and dynamic path resolutions are implemented to gracefully catch I/O errors and prevent system-breaking crashes.
- **Reproducibility**: Includes explicit dependency tracking via `requirements.txt` to minimize "works on my machine" friction during cross-environment deployment.

## Installation & Usage

### 1. Prerequisites
Ensure you have Python 3.8+ installed. 

### 2. Install Dependencies
Navigate to the project directory and install the requisite libraries:
```bash
pip install -r requirements.txt
```

### 3. Run the Analysis
Execute the main script to process the data and generate the visualization pipeline:
```bash
python project.py
```
> **Note**: To ensure automated or headless execution without GUI blockage, the developer can toggle the `show_plots` flag directly within the `main()` function execution stack.

## Future Enhancements
- Integration of spatial mapping (Geopandas/Folium) for interactive geographic dashboards.
- Time-series forecasting to predict future permit saturation in high-density zip codes.
- Expanding outlier heuristics via machine learning clustering models.
