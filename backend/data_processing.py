import os
import pandas as pd

# --- Helper function to parse datetime ---
def parse_datetime_series(s, dayfirst=False):
    return pd.to_datetime(s, dayfirst=dayfirst, errors='coerce')


# --- Load and merge generation + weather datasets ---
def load_and_merge():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(base_dir, "data")

    gen_csv = os.path.join(data_dir, "generation.csv")
    weather_csv = os.path.join(data_dir, "weather.csv")

    print("🔹 Loading datasets...")
    gen = pd.read_csv(gen_csv)
    weather = pd.read_csv(weather_csv)

    # Parse datetime columns
    gen["DATE_TIME"] = parse_datetime_series(gen["DATE_TIME"], dayfirst=True)
    weather["DATE_TIME"] = parse_datetime_series(weather["DATE_TIME"], dayfirst=False)

    gen["DATE_TIME"] = gen["DATE_TIME"].dt.floor("min")
    weather["DATE_TIME"] = weather["DATE_TIME"].dt.floor("min")

    # Merge datasets on DATE_TIME
    print("🔹 Merging data on DATE_TIME...")
    merged = pd.merge(
        gen,
        weather.drop(columns=["PLANT_ID"], errors="ignore"),
        on="DATE_TIME",
        how="inner",
        suffixes=("_gen", "_w")
    )

    # Aggregate to plant-level per timestamp
    grouped = merged.groupby(["DATE_TIME", "PLANT_ID"]).agg({
        "DC_POWER": "sum",
        "AC_POWER": "sum",
        "DAILY_YIELD": "sum",
        "TOTAL_YIELD": "max",
        "AMBIENT_TEMPERATURE": "mean",
        "MODULE_TEMPERATURE": "mean",
        "IRRADIATION": "mean"
    }).reset_index()

    # Add time-based features
    grouped["year"] = grouped["DATE_TIME"].dt.year
    grouped["month"] = grouped["DATE_TIME"].dt.month
    grouped["day"] = grouped["DATE_TIME"].dt.day
    grouped["hour"] = grouped["DATE_TIME"].dt.hour
    grouped["weekday"] = grouped["DATE_TIME"].dt.weekday

    print("✅ Merge complete. Rows:", len(grouped))
    return grouped


# --- Clean data ---
def clean_df(df, drop_thresh=0.5):
    print("🔹 Cleaning data...")
    null_frac = df.isnull().mean()
    cols_keep = null_frac[null_frac <= drop_thresh].index.tolist()
    df = df[cols_keep].copy()

    df = df.dropna(subset=["DAILY_YIELD", "DATE_TIME"]).copy()

    num_cols = df.select_dtypes(include="number").columns
    for c in num_cols:
        df[c] = df[c].fillna(df[c].median())

    print("✅ Cleaning complete.")
    return df


# --- Run directly ---
if __name__ == "__main__":
    df = load_and_merge()
    df = clean_df(df)

    output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "merged_data.csv")
    df.to_csv(output_path, index=False)
    print(f"✅ Merged and cleaned data saved to: {output_path}")
