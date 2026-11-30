from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import html
import plotly.express as px


def monthly_complementarity(
    csv_path="data/processed/clean_india_weather_25yr.csv",
    output_dir="reports/figures",
):
    df = pd.read_csv(csv_path)

    required = {
        "city",
        "date",
        "temp_max",
        "temp_min",
        "wind_speed_kmh",
        "pressure_hpa",
        "sunshine_hours",
    }

    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Input is missing columns: {sorted(missing)}")

    if df.empty:
        raise ValueError("The CSV has no data rows.")

    # Convert date and calculate daily wind power density
    df["date"] = pd.to_datetime(df["date"], format="%m/%d/%Y")

    temperature_k = (
        (df["temp_max"] + df["temp_min"]) / 2
    ) + 273.15

    pressure_pa = df["pressure_hpa"] * 100
    wind_speed_ms = df["wind_speed_kmh"] / 3.6

    air_density = pressure_pa / (287.05 * temperature_k)

    df["wind_power_density"] = (
        0.5 * air_density * wind_speed_ms ** 3
    )

    # Extract month number
    df["month"] = df["date"].dt.month

    # Calculate monthly average for each city
    monthly_data = (
        df.groupby(["city", "month"])[
            ["wind_power_density", "sunshine_hours"]
        ]
        .mean()
        .reset_index()
    )

    coastal_cities = ["Mumbai", "Chennai", "Kochi"]

    cities = monthly_data["city"].dropna().unique()

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    fig, axes = plt.subplots(
        nrows=len(cities),
        ncols=1,
        figsize=(11, 4 * len(cities)),
        squeeze=False,
    )

    month_names = [
        "January", "February", "March", "April",
        "May", "June", "July", "August",
        "September", "October", "November", "December",
    ]

    for ax, city in zip(axes[:, 0], cities):

        city_data = (
            monthly_data[monthly_data["city"] == city]
            .sort_values("month")
        )

        sunshine_ax = ax.twinx()

        wind_line, = ax.plot(
            city_data["month"],
            city_data["wind_power_density"],
            color="tab:blue",
            marker="o",
            label="Wind power density",
        )

        sun_line, = sunshine_ax.plot(
            city_data["month"],
            city_data["sunshine_hours"],
            color="tab:orange",
            marker="s",
            label="Sunshine hours",
        )

        city_type = (
            "Coastal" if city in coastal_cities else "Inland"
        )

        ax.set_title(f"{city} ({city_type})")
        ax.set_xlabel("Month")
        ax.set_ylabel("Wind power density (W/m²)")
        sunshine_ax.set_ylabel("Sunshine hours")

        ax.set_xticks(range(1, 13))
        ax.set_xticklabels(month_names, rotation=0)

        ax.legend(
            [wind_line, sun_line],
            [wind_line.get_label(), sun_line.get_label()],
            loc="upper left",
        )

        ax.grid(True, alpha=0.25)

    fig.suptitle(
        "Monthly Wind and Sunshine Complementarity",
        y=1.01,
    )

    fig.tight_layout()

    output_path = output_dir / "monthly_complementarity.png"

    fig.savefig(output_path, dpi=150, bbox_inches="tight")
    plt.close(fig)

    print(f"Saved figure to: {output_path.resolve()}")

    return output_path


def relationship_plots(
    csv_path="data/processed/clean_india_weather_25yr.csv",
    output_dir="reports/figures",
):
    df = pd.read_csv(csv_path)
    required = {
        "date",
        "wind_speed_kmh",
        "temp_max",
        "temp_min",
        "pressure_hpa",
        "sunshine_hours",
    }
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"input is missing columns: {sorted(missing)}")
    df["date"] = pd.to_datetime(df["date"], format="%m/%d/%Y")
    df["temperature_c"] = (df["temp_max"] + df["temp_min"]) / 2
    month = df["date"].dt.month
    df["season"] = "Unknown"
    df.loc[month.isin([6, 7, 8, 9]), "season"] = "Monsoon"
    df.loc[month.isin([11, 12, 1, 2]), "season"] = "Winter"
    df.loc[month.isin([3, 4, 5]), "season"] = "Summer"
    df.loc[month == 10, "season"] = "Post-Monsoon"
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    heatmap_columns = [
        "wind_speed_kmh",
        "temperature_c",
        "pressure_hpa",
        "sunshine_hours",
    ]
    correlations = df[heatmap_columns].corr()
    fig, ax = plt.subplots(figsize=(8, 6))
    sns.heatmap(
        correlations,
        annot=True,
        fmt=".2f",
        cmap="coolwarm",
        center=0,
        vmin=-1,
        vmax=1,
        ax=ax,
    )
    ax.set_title("Weather Resource Correlations")
    fig.tight_layout()
    heatmap_path = output_dir / "correlation_heatmap.png"
    fig.savefig(heatmap_path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    seasons = ["Winter", "Summer", "Monsoon", "Post-Monsoon"]
    joint_paths = []

    for season in seasons:
        season_data = df[df["season"] == season]

        if season_data.empty:
            print(f"Skipping {season}: no data found.")
            continue

        joint = sns.jointplot(
            data=season_data,
            x="temperature_c",
            y="wind_speed_kmh",
            kind="reg",
            height=8,
        )
        joint.set_axis_labels(
            "Average temperature (°C)",
            "Wind speed (km/h)",
        )
        joint.fig.suptitle(
            f"Wind Speed vs Temperature — {season}",
            y=1.02,
        )
        sns.despine(fig=joint.fig)

        joint_path = output_dir / f"q11_jointplot_{season.lower()}.png"
        joint.savefig(joint_path, dpi=150, bbox_inches="tight")
        plt.close(joint.fig)

        joint_paths.append(joint_path)
        print(f"Saved {season} jointplot: {joint_path.resolve()}")

    print(f"Saved heatmap: {heatmap_path.resolve()}")
    return heatmap_path, joint_paths

def q12_interactive_dashboard(
    csv_path="data/processed/clean_india_weather_25yr.csv",
    output_path="interactive_dashboard.html",
):
    df = pd.read_csv(csv_path)

    required = {
        "city", "date", "wind_speed_kmh", "temp_max",
        "temp_min", "pressure_hpa", "sunshine_hours",
    }
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"CSV is missing columns: {sorted(missing)}")

    df["date"] = pd.to_datetime(df["date"], format="%m/%d/%Y")

    wind_speed_ms = df["wind_speed_kmh"] / 3.6
    temperature_k = (df["temp_max"] + df["temp_min"]) / 2 + 273.15
    pressure_pa = df["pressure_hpa"] * 100
    air_density = pressure_pa / (287.05 * temperature_k)
    df["wind_power_density"] = 0.5 * air_density * wind_speed_ms**3
    monthly = (
        df.groupby(["city", pd.Grouper(key="date", freq="MS")], as_index=False)
        .agg(
            wind_power_density=("wind_power_density", "mean"),
            sunshine_hours=("sunshine_hours", "mean"),
        )
    )

    # Prepare wind and sunshine lines for each city and hub height.
    heights = [10, 30, 50, 80, 100, 120]
    records = []

    for row in monthly.itertuples(index=False):
        for height in heights:
            wind_adjustment = (height / 10) ** (3 * 0.14)

            records.append({
                "city": row.city,
                "date": row.date,
                "height": height,
                "resource": "Wind power density",
                "value": row.wind_power_density * wind_adjustment,
                "unit": "W/m²",
                "series": f"{row.city}-wind-{height}",
            })
            records.append({
                "city": row.city,
                "date": row.date,
                "height": height,
                "resource": "Sunshine duration",
                "value": row.sunshine_hours,
                "unit": "hours/day",
                "series": f"{row.city}-sunshine-{height}",
            })

    plot_data = pd.DataFrame(records)
    cities = sorted(plot_data["city"].unique())
    fig = px.line(
        plot_data,
        x="date",
        y="value",
        color="resource",
        line_group="series",
        custom_data=["city", "height", "resource", "unit"],
        title=f"Wind and Solar Resources — {cities[0]}",
        labels={"date": "Month", "value": "Resource value"},
    )

    for trace in fig.data:
        first_point = trace.customdata[0]
        trace.visible = first_point[0] == cities[0] and first_point[1] == 10
        if first_point[2] == "Sunshine duration":
            trace.yaxis = "y2"
    fig.update_traces(
        hovertemplate=(
            "Month: %{x|%b %Y}<br>"
            "Value: %{y:.2f} %{customdata[3]}<br>"
            "City: %{customdata[0]}<br>"
            "Hub height: %{customdata[1]} m<br>"
            "Resource: %{customdata[2]}"
            "<extra></extra>"
        )
    )

    fig.update_layout(
        xaxis_title="Month",
        yaxis=dict(title="Wind power density (W/m²)"),
        yaxis2=dict(
            title="Average sunshine (hours/day)",
            overlaying="y",
            side="right",
            showgrid=False,
        ),
        hovermode="x unified",
    )
    fig.write_html(
        output_path,
        full_html=True,
        include_plotlyjs=True,
        div_id="q12_plot",
    )
    options = "".join(
        f'<option value="{html.escape(city, quote=True)}">{html.escape(city)}</option>'
        for city in cities
    )
    controls = f"""
    <div style="font-family:Arial;margin:20px">
      <label>City: <select id="citySelect">{options}</select></label>
      &nbsp;&nbsp;
      <label>Hub height:
        <input id="heightSlider" type="range" min="0" max="5" value="0">
        <span id="heightLabel">10 m</span>
      </label>
    </div>
    """

    script = """
    <script>
    const heights = [10, 30, 50, 80, 100, 120];
    const plot = document.getElementById("q12_plot");
    const city = document.getElementById("citySelect");
    const slider = document.getElementById("heightSlider");

    function updateChart() {
      const height = heights[Number(slider.value)];
      document.getElementById("heightLabel").textContent = height + " m";
      const visible = plot.data.map(trace => {
        const info = trace.customdata[0];
        return info[0] === city.value && Number(info[1]) === height;
      });
      Plotly.restyle(plot, {visible: visible});
      Plotly.relayout(plot, {
        title: "Wind and Solar Resources — " + city.value + ", " + height + " m"
      });
    }

    city.addEventListener("change", updateChart);
    slider.addEventListener("input", updateChart);
    updateChart();
    </script>
    """

    with open(output_path, "r", encoding="utf-8") as file:
        page = file.read()
    page = page.replace("<body>", "<body>" + controls, 1)
    page = page.replace("</body>", script + "</body>", 1)
    with open(output_path, "w", encoding="utf-8") as file:
        file.write(page)
    print(f"HTML report created: {output_path}")
    return output_path