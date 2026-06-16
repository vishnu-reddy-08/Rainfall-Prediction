"""
eda.py
------
Exploratory Data Analysis for the Rainfall Prediction project.
Uses: pandas.describe(), seaborn heatmap, matplotlib distributions.
Saves all plots to outputs/eda/.
"""

import os
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")          # non-interactive backend — safe for scripts
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import seaborn as sns

OUTPUT_DIR = "outputs/eda"
sns.set_theme(style="darkgrid", palette="muted")
plt.rcParams.update({"figure.dpi": 120, "font.family": "DejaVu Sans"})


# ──────────────────────────────────────────────────────────────────────────────
def run_eda(df: pd.DataFrame) -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    print("\n" + "=" * 60)
    print("  EXPLORATORY DATA ANALYSIS")
    print("=" * 60)

    _basic_stats(df)
    _missing_values(df)
    _target_distribution(df)
    _feature_distributions(df)
    _correlation_heatmap(df)
    _rain_by_location(df)
    _pairplot_key_features(df)

    print(f"\n[EDA] All plots saved to → {OUTPUT_DIR}/")


# ──────────────────────────────────────────────────────────────────────────────
def _basic_stats(df: pd.DataFrame) -> None:
    print("\n📊 Basic Statistics:")
    print(df.describe().round(2).to_string())


# ──────────────────────────────────────────────────────────────────────────────
def _missing_values(df: pd.DataFrame) -> None:
    missing = df.isnull().sum()
    missing = missing[missing > 0]
    pct = (missing / len(df) * 100).round(2)
    report = pd.DataFrame({"Missing": missing, "Percent (%)": pct})
    print("\n🔍 Missing Values:")
    print(report.to_string())

    if missing.empty:
        return

    fig, ax = plt.subplots(figsize=(9, 4))
    pct.sort_values(ascending=False).plot(kind="bar", color="#5A8DEE", ax=ax)
    ax.set_title("Missing Values (%) per Feature", fontsize=14, fontweight="bold")
    ax.set_ylabel("Percentage Missing")
    ax.set_xlabel("")
    plt.tight_layout()
    fig.savefig(f"{OUTPUT_DIR}/missing_values.png")
    plt.close(fig)
    print(f"  → missing_values.png saved")


# ──────────────────────────────────────────────────────────────────────────────
def _target_distribution(df: pd.DataFrame) -> None:
    counts = df["RainTomorrow"].value_counts()
    labels = ["No Rain", "Rain"]
    colors = ["#5A8DEE", "#FF6B6B"]

    fig, axes = plt.subplots(1, 2, figsize=(10, 4))

    # Pie chart
    axes[0].pie(counts.values, labels=labels, autopct="%1.1f%%",
                colors=colors, startangle=90,
                wedgeprops={"edgecolor": "white", "linewidth": 2})
    axes[0].set_title("RainTomorrow Distribution", fontsize=13, fontweight="bold")

    # Bar chart
    axes[1].bar(labels, counts.values, color=colors, edgecolor="white", linewidth=1.5)
    for i, v in enumerate(counts.values):
        axes[1].text(i, v + 30, str(v), ha="center", fontweight="bold", fontsize=11)
    axes[1].set_title("RainTomorrow Count", fontsize=13, fontweight="bold")
    axes[1].set_ylabel("Count")

    plt.tight_layout()
    fig.savefig(f"{OUTPUT_DIR}/target_distribution.png")
    plt.close(fig)
    print(f"  → target_distribution.png saved")


# ──────────────────────────────────────────────────────────────────────────────
def _feature_distributions(df: pd.DataFrame) -> None:
    num_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    num_cols = [c for c in num_cols if c != "RainTomorrow"]

    n_cols = 3
    n_rows = (len(num_cols) + n_cols - 1) // n_cols
    fig, axes = plt.subplots(n_rows, n_cols, figsize=(15, n_rows * 3.5))
    axes = axes.flatten()

    for i, col in enumerate(num_cols):
        data_no_rain  = df.loc[df["RainTomorrow"] == 0, col].dropna()
        data_yes_rain = df.loc[df["RainTomorrow"] == 1, col].dropna()
        axes[i].hist(data_no_rain,  bins=30, alpha=0.6, color="#5A8DEE", label="No Rain",  density=True)
        axes[i].hist(data_yes_rain, bins=30, alpha=0.6, color="#FF6B6B", label="Rain",     density=True)
        axes[i].set_title(col, fontsize=11, fontweight="bold")
        axes[i].legend(fontsize=8)

    for j in range(len(num_cols), len(axes)):
        axes[j].set_visible(False)

    fig.suptitle("Feature Distributions by RainTomorrow", fontsize=15, fontweight="bold", y=1.01)
    plt.tight_layout()
    fig.savefig(f"{OUTPUT_DIR}/feature_distributions.png", bbox_inches="tight")
    plt.close(fig)
    print(f"  → feature_distributions.png saved")


# ──────────────────────────────────────────────────────────────────────────────
def _correlation_heatmap(df: pd.DataFrame) -> None:
    num_df = df.select_dtypes(include=[np.number])
    corr = num_df.corr()

    fig, ax = plt.subplots(figsize=(11, 9))
    mask = np.triu(np.ones_like(corr, dtype=bool))
    cmap = sns.diverging_palette(220, 10, as_cmap=True)
    sns.heatmap(
        corr, mask=mask, cmap=cmap, vmax=1, vmin=-1, center=0,
        annot=True, fmt=".2f", linewidths=0.5,
        annot_kws={"size": 8}, ax=ax
    )
    ax.set_title("Feature Correlation Heatmap", fontsize=14, fontweight="bold", pad=15)
    plt.tight_layout()
    fig.savefig(f"{OUTPUT_DIR}/correlation_heatmap.png")
    plt.close(fig)
    print(f"  → correlation_heatmap.png saved")


# ──────────────────────────────────────────────────────────────────────────────
def _rain_by_location(df: pd.DataFrame) -> None:
    loc_rain = (
        df.groupby("Location")["RainTomorrow"]
        .mean()
        .sort_values(ascending=False)
        .reset_index()
    )
    loc_rain["RainPct"] = (loc_rain["RainTomorrow"] * 100).round(1)

    fig, ax = plt.subplots(figsize=(11, 5))
    bars = ax.barh(loc_rain["Location"], loc_rain["RainPct"],
                   color=plt.cm.coolwarm(loc_rain["RainPct"] / 100))
    ax.set_xlabel("Rain Tomorrow (%)", fontsize=11)
    ax.set_title("Rain Probability by Location", fontsize=14, fontweight="bold")
    for bar, val in zip(bars, loc_rain["RainPct"]):
        ax.text(val + 0.5, bar.get_y() + bar.get_height() / 2,
                f"{val}%", va="center", fontsize=9)
    plt.tight_layout()
    fig.savefig(f"{OUTPUT_DIR}/rain_by_location.png")
    plt.close(fig)
    print(f"  → rain_by_location.png saved")


# ──────────────────────────────────────────────────────────────────────────────
def _pairplot_key_features(df: pd.DataFrame) -> None:
    key = ["Humidity", "Pressure", "MaxTemp", "WindSpeed", "Cloud", "RainTomorrow"]
    sub = df[key].dropna().sample(min(1000, len(df)), random_state=42)
    sub["RainTomorrow"] = sub["RainTomorrow"].map({0: "No Rain", 1: "Rain"})

    g = sns.pairplot(sub, hue="RainTomorrow", palette={"No Rain": "#5A8DEE", "Rain": "#FF6B6B"},
                     plot_kws={"alpha": 0.4, "s": 20}, diag_kind="kde")
    g.fig.suptitle("Pairplot — Key Features", fontsize=13, fontweight="bold", y=1.02)
    g.fig.savefig(f"{OUTPUT_DIR}/pairplot_key_features.png", bbox_inches="tight")
    plt.close("all")
    print(f"  → pairplot_key_features.png saved")


# ──────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    from src.data_collection import load_dataset
    df = load_dataset()
    run_eda(df)
