"""
FoodHub Data Analysis: Data Driven Business Insights and Recommendations
Author: Mario Portilla Arias
Date: November 2026

Description:
Reproduces the exploratory data analysis, operational metrics, cuisine and
restaurant revenue breakdowns, promotional eligibility checks, and visualizations
summarized in the FoodHub presentation report, with schema validation and
version safe plotting.
"""

from pathlib import Path
import argparse
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

REQUIRED_COLUMNS = [
    "order_id",
    "customer_id",
    "restaurant_name",
    "cuisine_type",
    "cost_of_the_order",
    "day_of_the_week",
    "rating",
    "food_preparation_time",
    "delivery_time",
]

sns.set_theme(style="whitegrid")
plt.rcParams["figure.figsize"] = (12, 6)


def resolve_data_path(cli_path: str | None = None) -> Path:
    """Resolve the CSV path cleanly across local environments."""
    if cli_path:
        path = Path(cli_path)
        if not path.exists():
            raise FileNotFoundError(f"Dataset not found at: {path}")
        return path

    for candidate in ("foodhub_order.csv", "foodhub_order_2.csv"):
        path = Path(candidate)
        if path.exists():
            return path

    raise FileNotFoundError(
        "Could not find 'foodhub_order.csv' or 'foodhub_order_2.csv'. "
        "Pass the path explicitly using --data <path_to_csv>."
    )


def validate_schema(df: pd.DataFrame) -> None:
    """Ensure all required columns are present before running analysis."""
    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns in dataset: {missing}")


def compute_rev(cost: float) -> float:
    """Tiered commission model: 25% above $20, 15% above $5, 0% otherwise."""
    if cost > 20:
        return cost * 0.25
    if cost > 5:
        return cost * 0.15
    return 0.0


def build_rating_order(series: pd.Series) -> list[str]:
    """Build a deterministic rating order preserving 'Not given' and any numeric ratings."""
    values = series.astype(str).unique().tolist()
    numeric_vals = sorted(
        [v for v in values if v.isdigit()],
        key=lambda x: int(x),
    )
    order = []
    if "Not given" in values:
        order.append("Not given")
    order.extend(numeric_vals)
    for v in values:
        if v not in order:
            order.append(v)
    return order


def main() -> None:
    parser = argparse.ArgumentParser(description="FoodHub Data Analysis")
    parser.add_argument(
        "--data",
        type=str,
        default=None,
        help="Path to the FoodHub CSV dataset (defaults to foodhub_order.csv).",
    )
    parser.add_argument(
        "--output-dir",
        type=str,
        default="outputs",
        help="Directory where exported charts will be saved.",
    )
    args = parser.parse_args()

    data_path = resolve_data_path(args.data)
    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(data_path)
    validate_schema(df)

    rating_order = build_rating_order(df["rating"])

    print("=== DATA OVERVIEW ===")
    print(f"Loaded dataset: {data_path}")
    print("First 5 rows:")
    print(df.head(), "\n")

    print(f"Q1 - Dataset shape: {df.shape[0]} rows, {df.shape[1]} columns\n")

    print("Q2 - Data types:")
    print(df.dtypes, "\n")

    print("Q3 - Missing values per column:")
    print(df.isnull().sum(), "\n")

    print("Q4 - Statistical summary (numerical variables):")
    print(df.describe().T.round(2), "\n")
    print(
        f"Food prep time -> Min: {df['food_preparation_time'].min()} min, "
        f"Mean: {df['food_preparation_time'].mean():.2f} min, "
        f"Max: {df['food_preparation_time'].max()} min\n"
    )

    print("Q5 - Rating value counts:")
    rating_counts = df["rating"].value_counts()
    print(rating_counts)
    not_given = int(rating_counts.get("Not given", 0))
    rated = len(df) - not_given
    print(f"Orders without rating ('Not given'): {not_given} ({not_given / len(df) * 100:.1f}%)")
    print(f"Orders with rating: {rated} ({rated / len(df) * 100:.1f}%)\n")

    print("=== UNIVARIATE ANALYSIS (Q6) ===")
    print(f"Unique Order IDs: {df['order_id'].nunique()}")
    print(f"Unique Customer IDs: {df['customer_id'].nunique()}")
    print(f"Unique Restaurants: {df['restaurant_name'].nunique()}")
    print(f"Unique Cuisine Types: {df['cuisine_type'].nunique()}\n")

    cuisine_order = df["cuisine_type"].value_counts().index.tolist()

    plt.figure(figsize=(15, 5))
    sns.countplot(data=df, x="cuisine_type", order=cuisine_order, color="#4C72B0")
    plt.title("Order Count by Cuisine Type")
    plt.xlabel("Cuisine Type")
    plt.ylabel("Count")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(out_dir / "01_cuisine_type_count.png", dpi=150)
    plt.close()

    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    sns.histplot(data=df, x="cost_of_the_order", kde=True, ax=axes[0])
    axes[0].set_title("Distribution of Order Cost")
    sns.boxplot(data=df, x="cost_of_the_order", ax=axes[1])
    axes[1].set_title("Boxplot of Order Cost")
    plt.tight_layout()
    plt.savefig(out_dir / "02_order_cost_distribution.png", dpi=150)
    plt.close()

    print("Day of the week distribution (%):")
    print(df["day_of_the_week"].value_counts(normalize=True).mul(100).round(2), "\n")
    plt.figure(figsize=(8, 5))
    sns.countplot(data=df, x="day_of_the_week", order=["Weekend", "Weekday"], color="#4C72B0")
    plt.title("Orders by Day of the Week")
    plt.xlabel("Day of the Week")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.savefig(out_dir / "03_day_of_week_count.png", dpi=150)
    plt.close()

    plt.figure(figsize=(8, 5))
    sns.countplot(data=df, x="rating", order=rating_order, color="#4C72B0")
    plt.title("Customer Rating Distribution")
    plt.xlabel("Rating")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.savefig(out_dir / "04_rating_count.png", dpi=150)
    plt.close()

    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    sns.histplot(data=df, x="food_preparation_time", bins=16, ax=axes[0])
    axes[0].set_title("Distribution of Food Preparation Time")
    sns.boxplot(data=df, x="food_preparation_time", ax=axes[1])
    axes[1].set_title("Boxplot of Food Preparation Time")
    plt.tight_layout()
    plt.savefig(out_dir / "05_food_prep_time_distribution.png", dpi=150)
    plt.close()

    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    sns.histplot(data=df, x="delivery_time", bins=16, ax=axes[0])
    axes[0].set_title("Distribution of Delivery Time")
    sns.boxplot(data=df, x="delivery_time", ax=axes[1])
    axes[1].set_title("Boxplot of Delivery Time")
    plt.tight_layout()
    plt.savefig(out_dir / "06_delivery_time_distribution.png", dpi=150)
    plt.close()

    print("Q7 - Top 5 restaurants by number of orders:")
    print(df["restaurant_name"].value_counts().head(5), "\n")

    df_weekend = df[df["day_of_the_week"] == "Weekend"]
    print("Q8 - Top 5 cuisines on weekends:")
    print(df_weekend["cuisine_type"].value_counts().head(5), "\n")

    df_gt_20 = df[df["cost_of_the_order"] > 20]
    pct_gt_20 = (df_gt_20.shape[0] / df.shape[0]) * 100
    print(f"Q9 - Orders > $20: {df_gt_20.shape[0]} ({pct_gt_20:.2f}%)")
    print(f"     Orders <= $20: {df.shape[0] - df_gt_20.shape[0]} ({100 - pct_gt_20:.2f}%)\n")

    mean_del_time = df["delivery_time"].mean()
    print(f"Q10 - Mean delivery time: {mean_del_time:.2f} minutes\n")

    print("Q11 - Top 5 most frequent customers:")
    print(df["customer_id"].value_counts().head(5), "\n")

    print("=== MULTIVARIATE ANALYSIS (Q12) ===")

    palette_colors = sns.color_palette("PuBu", n_colors=len(cuisine_order))

    plt.figure(figsize=(15, 7))
    sns.boxplot(
        x="cuisine_type",
        y="cost_of_the_order",
        data=df,
        order=cuisine_order,
        palette=palette_colors,
    )
    plt.title("Order Cost by Cuisine Type")
    plt.xticks(rotation=60)
    plt.tight_layout()
    plt.savefig(out_dir / "07_cuisine_vs_cost.png", dpi=150)
    plt.close()

    plt.figure(figsize=(15, 7))
    sns.boxplot(
        x="cuisine_type",
        y="food_preparation_time",
        data=df,
        order=cuisine_order,
        palette=palette_colors,
    )
    plt.title("Food Preparation Time by Cuisine Type")
    plt.xticks(rotation=60)
    plt.tight_layout()
    plt.savefig(out_dir / "08_cuisine_vs_prep_time.png", dpi=150)
    plt.close()

    plt.figure(figsize=(10, 6))
    sns.boxplot(x="day_of_the_week", y="delivery_time", data=df, order=["Weekend", "Weekday"])
    plt.title("Delivery Time: Weekend vs Weekday")
    plt.tight_layout()
    plt.savefig(out_dir / "09_day_vs_delivery_time.png", dpi=150)
    plt.close()

    print("Gross order revenue by cuisine type:")
    cuisine_rev = (
        df.groupby("cuisine_type")["cost_of_the_order"]
        .agg(orders="count", revenue="sum", avg_order_value="mean")
        .sort_values(by="revenue", ascending=False)
    )
    print(cuisine_rev.round(2), "\n")

    print("Top 15 restaurants by gross order revenue:")
    rest_rev = (
        df.groupby(["restaurant_name", "cuisine_type"])["cost_of_the_order"]
        .agg(orders="count", revenue="sum", avg_order_value="mean")
        .sort_values(by="revenue", ascending=False)
        .head(15)
    )
    print(rest_rev.round(2), "\n")

    df_plot = df.copy()
    df_plot["rating_str"] = df_plot["rating"].astype(str)
    for col, fname, title in [
        ("delivery_time", "10a_rating_vs_delivery_time.png", "Rating vs Delivery Time"),
        ("food_preparation_time", "10b_rating_vs_prep_time.png", "Rating vs Food Preparation Time"),
        ("cost_of_the_order", "10c_rating_vs_order_cost.png", "Rating vs Cost of the Order"),
    ]:
        plt.figure(figsize=(10, 5))
        sns.pointplot(x="rating_str", y=col, data=df_plot, order=rating_order)
        plt.xlabel("rating")
        plt.title(title)
        plt.tight_layout()
        plt.savefig(out_dir / fname, dpi=150)
        plt.close()

    col_list = ["cost_of_the_order", "food_preparation_time", "delivery_time"]
    plt.figure(figsize=(9, 6))
    sns.heatmap(df[col_list].corr(), annot=True, vmin=-1, vmax=1, fmt=".2f", cmap="Spectral")
    plt.title("Correlation Heatmap")
    plt.xticks(rotation=25, ha="right")
    plt.yticks(rotation=0)
    plt.tight_layout()
    plt.savefig(out_dir / "11_correlation_heatmap.png", dpi=150)
    plt.close()

    df_rated = df.copy()
    df_rated["rating_num"] = pd.to_numeric(df_rated["rating"], errors="coerce")
    df_rated = df_rated.dropna(subset=["rating_num"]).copy()

    rating_stats = (
        df_rated.groupby("restaurant_name")["rating_num"]
        .agg(rating_count="count", avg_rating="mean")
        .reset_index()
    )
    df_eligible = (
        rating_stats[(rating_stats["rating_count"] > 50) & (rating_stats["avg_rating"] > 4)]
        .sort_values(by="avg_rating", ascending=False)
        .reset_index(drop=True)
    )
    print("Q13 - Restaurants eligible for promotional offer (count > 50 and avg rating > 4):")
    print(df_eligible.round(2), "\n")

    df["Revenue"] = df["cost_of_the_order"].apply(compute_rev)
    total_rev = df["Revenue"].sum()
    print(f"Q14 - Net revenue generated by FoodHub: ${total_rev:,.2f}\n")

    df["total_time"] = df["food_preparation_time"] + df["delivery_time"]
    gt_60 = df[df["total_time"] > 60].shape[0]
    pct_gt_60 = (gt_60 / df.shape[0]) * 100
    print(f"Q15 - Orders taking > 60 total minutes: {gt_60} ({pct_gt_60:.2f}%)")
    print(f"      Orders taking <= 60 total minutes: {df.shape[0] - gt_60} ({100 - pct_gt_60:.2f}%)\n")

    mean_weekday = df[df["day_of_the_week"] == "Weekday"]["delivery_time"].mean()
    mean_weekend = df[df["day_of_the_week"] == "Weekend"]["delivery_time"].mean()
    diff_pct = ((mean_weekday - mean_weekend) / mean_weekend) * 100
    print(f"Q16 - Mean delivery time on weekdays: {mean_weekday:.2f} minutes")
    print(f"      Mean delivery time on weekends: {mean_weekend:.2f} minutes")
    print(f"      Weekday deliveries take ~{diff_pct:.1f}% longer than weekend deliveries.\n")

    print(f"All charts exported successfully to: {out_dir.resolve()}")


if __name__ == "__main__":
    main()
