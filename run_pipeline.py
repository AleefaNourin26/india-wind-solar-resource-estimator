
from pathlib import Path
import pandas as pd

from src.ingestion import (
    load_and_validate_csv,
    export_clean_data,
    create_audit_log
)

from src.analyzer import WindSolarResourceEstimator

from src.visualizer import (
    monthly_complementarity,
    relationship_plots,
    q12_interactive_dashboard
)


BASE_DIR = Path(__file__).resolve().parent

RAW_FILE = BASE_DIR / "data" / "raw" / "india_daily_weather_2000_2024_raw.csv"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
CLEAN_FILE = PROCESSED_DIR / "clean_india_weather_25yr.csv"

FIGURE_DIR = BASE_DIR / "reports" / "figures"
REPORT_DIR = BASE_DIR / "reports"


def main():

    print("\n===== WIND AND SOLAR RESOURCE ESTIMATOR =====")

    print("\n1. DATA INGESTION")

    valid_records, error_log = load_and_validate_csv(RAW_FILE)

    print("Valid records:", len(valid_records))
    print("Invalid records:", len(error_log))

    if not valid_records:
        print("No valid records found. Pipeline stopped.")
        return

    export_clean_data(valid_records, PROCESSED_DIR)
    create_audit_log(valid_records, PROCESSED_DIR)


    df = pd.read_csv(CLEAN_FILE)
    df["date"] = pd.to_datetime(df["date"])

    print("\nClean dataset loaded:", len(df))


    print("\n2. DATA ANALYSIS")

    estimator = WindSolarResourceEstimator(df)

    estimator.get_data_info()

    rho, power_density = estimator.calculate_numpy_power_density()
    df["air_density_rho"] = rho
    df["wind_power_density"] = power_density

    print("\nQ4: Wind power density calculated.")

    high_resource = estimator.analyze_high_resource_days()
    print("\nQ5: High resource day analysis")
    print(high_resource)

    regression = estimator.calculate_regression()
    print("\nQ6: Regression R-squared:", regression["r_squared"])

    completeness = estimator.audit_city_completeness()
    print("\nQ7: City completeness")
    print(completeness["coverage"])

    grouped_data, pivot_table = estimator.city_season_pivot()
    print("\nQ8: City by season")
    print(pivot_table)

    long_data, top_five = estimator.renewable_potential_ranking()
    print("\nQ9: Top five renewable potential cities")
    print(top_five)

    print("\n3. GENERATING VISUALIZATIONS")

    monthly_complementarity(
    csv_path=str(CLEAN_FILE),
    output_dir=str(FIGURE_DIR)
)

    relationship_plots(
        csv_path=str(CLEAN_FILE),
        output_dir=str(FIGURE_DIR)
    )

    q12_interactive_dashboard(
        csv_path=str(CLEAN_FILE),
        output_path=str(REPORT_DIR / "interactive_dashboard.html")
    )

    print("\n===== PIPELINE COMPLETED SUCCESSFULLY =====")


if __name__ == "__main__":
    main()
