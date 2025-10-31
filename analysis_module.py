import pandas as pd

CROP_FILE = "crop_production_cleaned.csv"
GUJARAT_CROP_FILE = "gujarat_crop_cleaned.csv"
RAINFALL_FILE = "cleaned_rainfall_data.csv"

# Links of datasets used 
DATA_SOURCES = {
    "Madhya Pradesh crop data": "https://www.data.gov.in/catalog/district-wise-and-month-wise-queries-farmers-kisan-call-centre-kcc",
    "Gujarat crop data": "https://www.data.gov.in/catalog/area-production-and-yield-major-crops-gujarat-state",
    "Rainfall data": "https://www.data.gov.in/catalog/rainfall-india"
}

# Loading all datasets
def load_datasets():
    crop_df = pd.read_csv(CROP_FILE)
    guj_df = pd.read_csv(GUJARAT_CROP_FILE)
    rain_df = pd.read_csv(RAINFALL_FILE)

    # clean column names
    crop_df.columns = crop_df.columns.str.strip()
    guj_df.columns = guj_df.columns.str.strip()
    rain_df.columns = rain_df.columns.str.strip().str.lower()

    return crop_df, guj_df, rain_df

# Find column names in Gujarat dataset

def find_columns(df):
    # This helps me to detect different column name
    cols = list(df.columns)

    crop_col = None
    prod_col = None

    for c in cols:
        name = c.lower()
        if "crop" in name:
            crop_col = c
        if "production" in name:
            prod_col = c

    return crop_col, prod_col

# Top produced crops (for Gujarat)

def analyze_crop_production(df, top_n=5):
    crop_col, prod_col = find_columns(df)

    if crop_col is None or prod_col is None:
        raise Exception("Required crop/production column not found")

    temp = (
        df.groupby(crop_col)[prod_col]
        .sum()
        .sort_values(ascending=False)
        .head(top_n)
        .reset_index()
    )

    temp.columns = ["Crop", "Total Production"]
    return temp
# Comparing rainfall between two states
def compare_rainfall(rain_df, state1, state2, years=5):
    if "subdivision" not in rain_df.columns or "annual" not in rain_df.columns:
        raise Exception("Rainfall dataset missing required columns")

    s1 = rain_df[rain_df["subdivision"].str.contains(state1, case=False, na=False)]
    s2 = rain_df[rain_df["subdivision"].str.contains(state2, case=False, na=False)]

    s1 = s1.tail(years)
    s2 = s2.tail(years)

    out = pd.DataFrame({
        "Year": s1["year"].values,
        state1: s1["annual"].values,
        state2: s2["annual"].values
    })

    return out
# Simple question answering logic
def handle_user_question(question, crop_df, guj_df, rain_df):
    q = question.lower()

    # top crops in Gujarat
    if "top" in q and "crop" in q:
        df = analyze_crop_production(guj_df)
        return "Top crops in Gujarat:\n\n" + df.to_string(index=False)

    # rainfall compare
    if "rainfall" in q and "compare" in q:
        df = compare_rainfall(rain_df, "Madhya Pradesh", "Gujarat")
        return "Rainfall comparison (last 5 years):\n\n" + df.to_string(index=False)

    # dataset sources
    if "source" in q or "data" in q:
        text = "Datasets used:\n"
        for name, link in DATA_SOURCES.items():
            text += f"- {name}: {link}\n"
        return text

    # fallback
    return (
        "I could not understand your question.\n"
        "Try:\n"
        "- top crops in Gujarat\n"
        "- compare rainfall\n"
        "- show data sources"
    )

# For testing only
if __name__ == "__main__":
    c, g, r = load_datasets()
    print("Loaded datasets successfully.")
