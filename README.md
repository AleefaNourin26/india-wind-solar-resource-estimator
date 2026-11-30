# Project 16: 25-Year Indian Cities Wind-Power Density & Solar Resource Potential Estimator

[![Course](https://img.shields.io/badge/Course-Programming%20in%20Python-blue.svg)](https://duk.ac.in)
[![Python](https://img.shields.io/badge/Python-3.11%2B-brightgreen.svg)](https://python.org)

## 1. Project Overview & Domain Context

**Institution:** Digital University Kerala
**Course:** M4010104 / M4020104 — Programming in Python
**Instructor:** Dr. Sunil TT
**Dataset:** [India Daily Weather (2000–2024) – Major Cities](https://www.kaggle.com/datasets/developerghost/climate-in-india-daily-weather-data-2000-2024)

This project analyzes 25 years of daily weather observations (2000–2024) from Indian cities to estimate wind power density and assess solar-resource availability using sunshine hours. It applies air-density correction, cubic wind-power calculations, statistical analysis, seasonal comparisons, and visualizations to explore wind–solar resource patterns.

Wind power density is calculated using:

`P/A = 0.5 × rho × v³`

where `rho` is air density in kg/m³ and `v` is wind speed in m/s. Sunshine hours are used as a solar-resource indicator; they are not a direct measurement of solar irradiance.

### Project objectives

- Read, validate, clean, and audit the daily weather dataset.
- Calculate air density and wind power density.
- Analyze high-wind and high-sunshine days.
- Study wind speed, atmospheric pressure, and temperature relationships.
- Compare city-level and seasonal wind-resource patterns.
- Examine monthly wind and sunshine patterns.
- Generate static plots and an interactive Plotly dashboard.

## 2. System Architecture & Pipeline Design

```text
Raw daily weather CSV
        |
        v
src/ingestion.py
  - Read and validate records
  - Check meteorological bounds
  - Export cleaned data and audit log
        |
        v
data/processed/clean_india_weather_25yr.csv
        |
        v
src/analyzer.py
  - WindSolarResourceEstimator
  - NumPy calculations and regression
  - Pandas city/season analysis
        |
        v
src/visualizer.py
  - Monthly wind–sunshine plots
  - Correlation heatmap and seasonal jointplots
  - Interactive Plotly dashboard
        |
        v
reports/figures/ and reports/interactive_dashboard.html
```

### Main modules

| Module | Responsibility |
|---|---|
| `src/ingestion.py` | Reads and validates weather records, exports cleaned data, and creates audit logs |
| `src/analyzer.py` | Performs air-density and wind-power calculations, regression, and Pandas analysis |
| `src/visualizer.py` | Generates Matplotlib/Seaborn figures and the Plotly HTML dashboard |
| `run_pipeline.py` | Runs the integrated processing, analysis, and visualization workflow |

## 3. Dataset Information

The supplied dataset contains daily weather observations from 1 January 2000 to 31 December 2024 for these 10 cities:

1. Ahmedabad
2. Bangalore
3. Chennai
4. Delhi
5. Hyderabad
6. Jaipur
7. Kolkata
8. Lucknow
9. Mumbai
10. Pune

### Dataset features

| Feature | Description |
|---|---|
| `city` | City name |
| `date` | Observation date |
| `temp_max` | Maximum temperature (°C) |
| `temp_min` | Minimum temperature (°C) |
| `wind_speed_kmh` | Wind speed (km/h) |
| `pressure_hpa` | Atmospheric pressure (hPa) |
| `sunshine_hours` | Daily sunshine duration (hours) |
| `rainfall_mm` | Daily rainfall (mm) |

The source file also contains additional weather-related fields, including apparent temperature, weather code, wind gusts, and dominant wind direction.

**Dataset scope note:** Kochi is named in the project specification's coastal-city comparison, but it is not present in the supplied 10-city dataset. Therefore, the current analysis cannot report a Kochi result; no Kochi observations are fabricated or inferred.

## 4. Technical Investigation: Q1–Q12

| Question | Investigation |
|---|---|
| Q1 | Validate meteorological bounds and audit missing daily records |
| Q2 | Export curated weather records and create a data-quality audit log |
| Q3 | Implement the `WindSolarResourceEstimator` class and wind-power calculation |
| Q4 | Use NumPy arrays to calculate air density and cubic wind power density |
| Q5 | Use Boolean masks to compare high-wind days and high-sunshine days |
| Q6 | Apply ordinary least-squares regression to investigate wind speed and atmospheric conditions |
| Q7 | Measure city-level temporal completeness and missing sensor data |
| Q8 | Group wind power density by city and season using a pivot table |
| Q9 | Reshape resource measures and rank cities by seasonal potential |
| Q10 | Plot monthly wind power density and sunshine hours on dual axes |
| Q11 | Generate a feature-correlation heatmap and seasonal regression jointplots |
| Q12 | Generate an interactive multi-city wind–solar resource dashboard |

### Current dataset validation summary

| Check | Observed result |
|---|---:|
| Observation period | 2000–2024 |
| Number of cities | 10 |
| Total daily records | 91,320 |
| Records per city | 9,132 |
| Missing values in supplied raw dataset | 0 |
| Duplicate rows | 0 |
| Duplicate city–date pairs | 0 |
| Invalid records found in the initial validation | 0 |

These are dataset-inspection results. They should not be interpreted as the final numerical findings for every Q1–Q12 analysis.

### Analytical findings to complete

Add the final values produced by the team's latest pipeline run before final submission. Do not enter estimated or invented values.

| Analysis | Result to record |
|---|---|
| Q1–Q2 | Valid/invalid record counts and audit summary |
| Q4 | Air-density and wind-power-density verification result |
| Q5 | High-wind, high-sunshine, and overlapping-day counts |
| Q6 | Regression equation, coefficients, and R² |
| Q7 | City-wise data coverage and missingness |
| Q8 | City-by-season mean wind power density |
| Q9 | Top-five city rankings by season |
| Q10–Q11 | Main patterns observed in monthly plots, heatmap, and seasonal jointplots |
| Q12 | Dashboard interaction and displayed resource trends |

## 5. Installation & Environment Setup

### Clone the repository

```bash
git clone https://github.com/AleefaNourin26/india-wind-solar-resource-estimator.git
cd india-wind-solar-resource-estimator
```

### Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

Use Python 3.11 or a compatible version supported by the installed dependencies.

## 6. Execution Instructions

### A. Run the standalone pipeline

From the repository root:

```bash
python run_pipeline.py
```

The current integrated pipeline uses the project dataset and output paths defined in `run_pipeline.py`. This command reflects the current script interface; it does not pass command-line arguments.

### B. Run the development notebook

```bash
jupyter notebook notebooks/development_cycle.ipynb
```

Run the notebook cells in order to inspect the development workflow and analysis.

## 7. Generated Outputs

After a successful pipeline run, the project generates or updates the following artifacts:

| Output | Location |
|---|---|
| Cleaned weather dataset | `data/processed/clean_india_weather_25yr.csv` |
| Q1 validation error log | `data/processed/q1_error_log.txt` |
| Data-quality audit log | `data/processed/wind_solar_audit.log` |
| Monthly wind–sunshine plot | `reports/figures/monthly_complementarity.png` |
| Correlation heatmap | `reports/figures/correlation_heatmap.png` |
| Winter seasonal jointplot | `reports/figures/q11_jointplot_winter.png` |
| Summer seasonal jointplot | `reports/figures/q11_jointplot_summer.png` |
| Monsoon seasonal jointplot | `reports/figures/q11_jointplot_monsoon.png` |
| Post-monsoon seasonal jointplot | `reports/figures/q11_jointplot_post-monsoon.png` |
| Interactive dashboard | `reports/interactive_dashboard.html` |

Open `reports/interactive_dashboard.html` in a web browser to use the Plotly dashboard. The dashboard includes city selection, a hub-height control, and interactive time-series hover information.

**Hub-height assumption:** The dashboard's wind-speed height adjustment uses the reference-height assumption and power-law exponent configured in the implementation. Confirm the source dataset's wind measurement height before interpreting adjusted values as measured resource values.

## 8. Project Structure

```text
india-wind-solar-resource-estimator/
│
├── data/
│   ├── raw/
│   │   └── india_daily_weather_2000_2024_raw.csv
│   └── processed/
│       ├── clean_india_weather_25yr.csv
│       ├── q1_error_log.txt
│       └── wind_solar_audit.log
│
├── notebooks/
│   └── development_cycle.ipynb
│
├── reports/
│   ├── figures/
│   │   ├── monthly_complementarity.png
│   │   ├── correlation_heatmap.png
│   │   ├── q11_jointplot_winter.png
│   │   ├── q11_jointplot_summer.png
│   │   ├── q11_jointplot_monsoon.png
│   │   └── q11_jointplot_post-monsoon.png
│   └── interactive_dashboard.html
│
├── src/
│   ├── __init__.py
│   ├── ingestion.py
│   ├── analyzer.py
│   └── visualizer.py
│
├── requirements.txt
├── run_pipeline.py
└── README.md
```

The structure above documents the expected project files and generated artifacts for this workflow. If a listed file is not present in the repository, update the tree to match the actual committed contents.

## 9. Contributor Git Commit & Pull Request Log

The project uses feature branches and Pull Requests so that individual contributions can be reviewed before merging into `main`.

| Contributor | GitHub handle | Assigned work | Verified commit / PR details |
|---|---|---|---|
| Aleefa Nourin | `@AleefaNourin26` | Q1–Q3; data ingestion, validation, cleaning, audit logging, and estimator implementation | Commits: `3010730`, `dc8fbc1`, `ae6c7a8`; integration commit: `27c7c50`; PR #4 merged into `main` |
| Team member 2 | `[Add name]` | Q4–Q9; NumPy and Pandas analysis | `[Add verified commit hashes and merged PR]` |
| Team member 3 | `[Add name]` | Q10–Q12; visualization and interactive dashboard | `[Add verified commit hashes and merged PR]` |

Replace the bracketed fields with each teammate's actual name, GitHub handle, commit hashes, and Pull Request details. Verify the information from the repository's commit and Pull Request history.

## 10. Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Plotly
- Scikit-learn (where used in the project implementation)
- Jupyter Notebook
- Git and GitHub

## 11. Conclusion

This project provides a Python-based workflow for examining long-term wind and solar resource indicators across 10 Indian cities. It combines data validation, physical wind-power calculations, statistical analysis, seasonal comparisons, and interactive visualization to support exploration of renewable-resource patterns.

The results are based on the supplied 2000–2024 weather dataset and its available city coverage. Sunshine duration is used as a solar-resource indicator, and the analysis does not replace a site-specific engineering assessment using measured solar irradiance and validated wind measurements.
