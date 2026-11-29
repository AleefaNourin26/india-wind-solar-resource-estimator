# 25-Year Indian Cities Wind-Power Density & Solar Resource Potential Estimator

## Project Overview

This project analyzes 25 years of historical weather data (2000–2024) from 10 major Indian cities to estimate wind power density and solar resource potential. It uses Python-based data ingestion, analysis, and visualization techniques to identify renewable energy opportunities.

## Project Objectives

- Collect and validate historical weather data.
- Clean and preprocess the weather dataset.
- Calculate air density and wind power density.
- Analyze solar resource potential using sunshine hours.
- Study wind and solar resource complementarity.
- Visualize trends and compare renewable energy potential across cities.

## Project Modules

### 1. Data Ingestion

- Reads the raw weather dataset.
- Validates and cleans the data.
- Handles missing and invalid records.
- Generates an audit log.
- Exports the cleaned dataset.

### 2. Data Analysis (Analyzer)

- Calculates air density.
- Estimates wind power density.
- Analyzes sunshine hours as a solar resource indicator.
- Performs statistical analysis and linear regression.
- Compares wind and solar resource availability.

### 3. Data Visualization

- Generates correlation heatmaps.
- Creates seasonal relationship plots.
- Produces interactive visualizations.
- Provides a dashboard for exploring renewable energy resources across cities.

## Dataset Information

The project uses daily weather data from 2000 to 2024 for 10 Indian cities:

- Ahmedabad
- Bangalore
- Chennai
- Delhi
- Hyderabad
- Jaipur
- Kolkata
- Lucknow
- Mumbai
- Pune

### Dataset Features

- City
- Date
- Maximum and minimum temperature
- Wind speed
- Atmospheric pressure
- Sunshine hours
- Rainfall
- Apparent temperature
- Other weather-related parameters

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Scikit-learn
- Git and GitHub

## Project Structure

```text
india-wind-solar-resource-estimator/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│
├── reports/
│   └── figures/
│
├── src/
│   ├── ingestion.py
│   ├── analyzer.py
│   └── visualizer.py
│
├── requirements.txt
├── run_pipeline.py
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/AleefaNourin26/india-wind-solar-resource-estimator.git
```

Navigate to the project directory:

```bash
cd india-wind-solar-resource-estimator
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Running the Project

After the complete pipeline implementation is integrated and tested, the project can be executed using:

```bash
python run_pipeline.py --input data/raw/india_daily_weather_2000_2024_raw.csv --output-dir data/processed --report-dir reports
```

## Expected Outputs

- Cleaned weather dataset
- Data validation and audit log
- Wind power density calculations
- Solar resource analysis
- Statistical analysis and regression results
- Visualization figures
- Interactive dashboard

## Team Members

This project is developed collaboratively as part of an academic project.

## Conclusion

The project aims to support renewable energy resource assessment by analyzing long-term weather patterns across major Indian cities. It provides insights into wind and solar resource availability and their potential complementarity.
