"""
Sales Performance Analysis & Visualization
Project 1 - Data Visualization & GitHub Task

Reads sales_dataset.csv, prints key business KPIs,
and exports four publication-ready charts into the charts/ directory.
"""

import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "sales_dataset.csv")
CHARTS_DIR = os.path.join(BASE_DIR, "charts")

# Consistent, muted corporate palette
NAVY = "#1E293B"
TEAL = "#0F766E"
SLATE_BLUE = "#3B6E8C"
AMBER = "#D97706"
MUTED_GRAY = "#64748B"
LIGHT_GRID = "#E2E8F0"
BG_COLOR = "#FFFFFF"


def configure_style():
    plt.rcParams.update({
        "figure.facecolor": BG_COLOR,
        "axes.facecolor": BG_COLOR,
        "axes.edgecolor": "#CBD5E1",
        "axes.grid": True,
        "grid.color": LIGHT_GRID,
        "grid.linestyle": "--",
        "grid.linewidth": 0.7,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "font.family": "DejaVu Sans",
        "axes.titlesize": 13,
        "axes.titleweight": "bold",
        "axes.labelsize": 10,
        "xtick.labelsize": 9,
        "ytick.labelsize": 9,
    })


def print_kpis(df: pd.DataFrame) -> None:
    total_orders = len(df)
    total_units = int(df["Units_Sold"].sum())
    total_revenue = df["Net_Revenue"].sum()
    total_profit = df["Profit"].sum()
    margin = (total_profit / total_revenue) * 100
    aov = df["Net_Revenue"].mean()

    print("=" * 48)
    print("SALES PERFORMANCE SUMMARY (FY 2025)")
    print("=" * 48)
    print(f"Total Orders       : {total_orders:,}")
    print(f"Total Units Sold   : {total_units:,}")
    print(f"Total Net Revenue  : ${total_revenue:,.2f}")
    print(f"Total Profit       : ${total_profit:,.2f}")
    print(f"Profit Margin      : {margin:.2f}%")
    print(f"Average Order Value: ${aov:,.2f}")
    print("=" * 48)


def plot_monthly_trend(df: pd.DataFrame) -> str:
    monthly = df.groupby("Month", as_index=False)[["Net_Revenue", "Profit"]].sum()
    labels = [pd.to_datetime(m + "-01").strftime("%b") for m in monthly["Month"]]

    fig, ax = plt.subplots(figsize=(9.5, 4.6), dpi=180)
    ax.plot(labels, monthly["Net_Revenue"], marker="o", linewidth=2.4, color=NAVY, label="Net Revenue")
    ax.plot(labels, monthly["Profit"], marker="s", linewidth=2.2, color=TEAL, label="Profit")
    ax.fill_between(labels, monthly["Profit"], monthly["Net_Revenue"], color=NAVY, alpha=0.07)

    # Highlight peak revenue month
    peak_idx = monthly["Net_Revenue"].idxmax()
    ax.annotate(
        f"Peak: ${monthly.loc[peak_idx, 'Net_Revenue']:,.0f}",
        xy=(peak_idx, monthly.loc[peak_idx, "Net_Revenue"]),
        xytext=(peak_idx, monthly.loc[peak_idx, "Net_Revenue"] + 1350),
        ha="center",
        fontsize=8.5,
        fontweight="bold",
        color=AMBER,
        arrowprops=dict(arrowstyle="->", color=AMBER, lw=1.1),
    )

    ax.set_title("Monthly Net Revenue & Profit Trend (2025)", pad=14, color=NAVY)
    ax.set_ylabel("Amount (USD)")
    ax.yaxis.set_major_formatter(mticker.StrMethodFormatter("${x:,.0f}"))
    ax.set_ylim(0, monthly["Net_Revenue"].max() * 1.25)
    ax.legend(frameon=False, loc="upper left", ncol=2)
    ax.set_axisbelow(True)

    plt.tight_layout()
    out = os.path.join(CHARTS_DIR, "monthly_revenue_trend.png")
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)
    return out


def plot_revenue_by_category(df: pd.DataFrame) -> str:
    cat = df.groupby("Category", as_index=False)[["Net_Revenue", "Profit"]].sum()
    cat = cat.sort_values("Net_Revenue", ascending=True)

    fig, ax = plt.subplots(figsize=(8.2, 4.4), dpi=180)
    y = range(len(cat))
    height = 0.36
    ax.barh([i + height / 2 for i in y], cat["Net_Revenue"], height=height, color=NAVY, label="Net Revenue")
    ax.barh([i - height / 2 for i in y], cat["Profit"], height=height, color=TEAL, label="Profit")

    for i, (_, row) in enumerate(cat.iterrows()):
        ax.text(row["Net_Revenue"] + 600, i + height / 2, f"${row['Net_Revenue']:,.0f}", va="center", fontsize=8.5, color=NAVY, fontweight="bold")
        ax.text(row["Profit"] + 600, i - height / 2, f"${row['Profit']:,.0f}", va="center", fontsize=8.5, color=TEAL)

    ax.set_yticks(list(y))
    ax.set_yticklabels(cat["Category"])
    ax.set_title("Net Revenue vs. Profit by Category", pad=12, color=NAVY)
    ax.set_xlabel("Amount (USD)")
    ax.xaxis.set_major_formatter(mticker.StrMethodFormatter("${x:,.0f}"))
    ax.set_xlim(0, cat["Net_Revenue"].max() * 1.22)
    ax.legend(frameon=False, loc="lower right")
    ax.grid(axis="x", linestyle="--", color=LIGHT_GRID)
    ax.grid(axis="y", visible=False)
    ax.set_axisbelow(True)

    plt.tight_layout()
    out = os.path.join(CHARTS_DIR, "revenue_by_category.png")
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)
    return out


def plot_profit_by_region(df: pd.DataFrame) -> str:
    reg = df.groupby("Region", as_index=False)[["Net_Revenue", "Profit"]].sum()
    reg = reg.sort_values("Net_Revenue", ascending=False)

    fig, ax = plt.subplots(figsize=(8.2, 4.4), dpi=180)
    colors = [NAVY, SLATE_BLUE, TEAL, AMBER]
    bars = ax.bar(reg["Region"], reg["Net_Revenue"], color=colors, width=0.58)

    total_rev = reg["Net_Revenue"].sum()
    for bar, (_, row) in zip(bars, reg.iterrows()):
        share = row["Net_Revenue"] / total_rev * 100
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 900,
            f"${row['Net_Revenue']:,.0f}\n({share:.1f}%)",
            ha="center",
            va="bottom",
            fontsize=8.5,
            fontweight="bold",
            color=NAVY,
        )

    ax.set_title("Net Revenue & Share by Region", pad=12, color=NAVY)
    ax.set_ylabel("Net Revenue (USD)")
    ax.yaxis.set_major_formatter(mticker.StrMethodFormatter("${x:,.0f}"))
    ax.set_ylim(0, reg["Net_Revenue"].max() * 1.22)
    ax.grid(axis="y", linestyle="--", color=LIGHT_GRID)
    ax.grid(axis="x", visible=False)
    ax.set_axisbelow(True)

    plt.tight_layout()
    out = os.path.join(CHARTS_DIR, "revenue_by_region.png")
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)
    return out


def plot_channel_and_segment(df: pd.DataFrame) -> str:
    ch = df.groupby("Sales_Channel")["Net_Revenue"].sum().sort_values(ascending=False)
    seg = df.groupby("Customer_Segment")["Net_Revenue"].sum().sort_values(ascending=False)

    fig, axes = plt.subplots(1, 2, figsize=(9.5, 4.2), dpi=180)
    palette = [NAVY, TEAL, AMBER]

    wedges1, texts1, autotexts1 = axes[0].pie(
        ch.values,
        labels=ch.index,
        autopct="%1.1f%%",
        pctdistance=0.79,
        labeldistance=1.10,
        startangle=135,
        colors=palette,
        wedgeprops=dict(width=0.42, edgecolor="white", linewidth=2),
        textprops=dict(fontsize=9, color=NAVY),
    )
    for t in autotexts1:
        t.set_color("white")
        t.set_fontweight("bold")
        t.set_fontsize(8.8)
    axes[0].set_title("Revenue Mix by Sales Channel", color=NAVY, pad=12)

    wedges2, texts2, autotexts2 = axes[1].pie(
        seg.values,
        labels=seg.index,
        autopct="%1.1f%%",
        pctdistance=0.79,
        labeldistance=1.10,
        startangle=135,
        colors=[SLATE_BLUE, TEAL, AMBER],
        wedgeprops=dict(width=0.42, edgecolor="white", linewidth=2),
        textprops=dict(fontsize=9, color=NAVY),
    )
    for t in autotexts2:
        t.set_color("white")
        t.set_fontweight("bold")
        t.set_fontsize(8.8)
    axes[1].set_title("Revenue Mix by Customer Segment", color=NAVY, pad=10)

    plt.tight_layout()
    out = os.path.join(CHARTS_DIR, "channel_segment_mix.png")
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)
    return out


def main():
    os.makedirs(CHARTS_DIR, exist_ok=True)
    configure_style()
    df = pd.read_csv(DATA_PATH)
    print_kpis(df)

    outputs = [
        plot_monthly_trend(df),
        plot_revenue_by_category(df),
        plot_profit_by_region(df),
        plot_channel_and_segment(df),
    ]
    print("\nGenerated charts:")
    for path in outputs:
        print(f" - {os.path.relpath(path, BASE_DIR)}")


if __name__ == "__main__":
    main()
