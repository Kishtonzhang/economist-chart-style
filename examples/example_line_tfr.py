"""
Showcase Example 1: East Asia Total Fertility Rate (2000–2025)
Warm editorial paper canvas (#F5F4EE), replacement-rate threshold, direct labels.
"""

import csv
import sys
from pathlib import Path

import matplotlib.pyplot as plt

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))
import economist_theme as et  # noqa: E402

DATA_FILE = Path(__file__).resolve().parent / "data" / "east_asia_tfr_2000_2025.csv"
OUT_PNG = REPO_ROOT / "assets" / "showcase_tfr_line.png"


def main() -> None:
    years, chn, jpn, kor = [], [], [], []
    with open(DATA_FILE, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            years.append(int(row["year"]))
            chn.append(float(row["china"]))
            jpn.append(float(row["japan"]))
            kor.append(float(row["south_korea"]))

    fig, ax = et.create_economist_figure(
        figsize=(10.2, 6.2),
        canvas="paper",
        margins=dict(left=0.06, right=0.95, top=0.76, bottom=0.145),
    )

    ax.plot([2000, 2025.2], [2.1, 2.1], color="#5A6973", linestyle="--", linewidth=1.05, zorder=2)
    ax.text(2000.15, 2.14, "Replacement rate (2.1)", fontsize=9.8, fontweight="bold", color="#5A6973", ha="left", va="bottom")

    col_chn = et.PALETTE["red"]
    col_jpn = et.PALETTE["blue"]
    col_kor = "#1C9EB8"

    ax.plot(years, jpn, color=col_jpn, linewidth=2.5, solid_capstyle="round", zorder=4)
    ax.plot(years, kor, color=col_kor, linewidth=2.5, solid_capstyle="round", zorder=4)
    ax.plot(years[:-1], chn[:-1], color=col_chn, linewidth=2.6, solid_capstyle="round", zorder=5)
    ax.plot(years[-2:], chn[-2:], color=col_chn, linewidth=2.4, linestyle="--", zorder=5)

    ax.scatter([2025], [jpn[-1]], s=34, color=col_jpn, zorder=6)
    ax.scatter([2025], [kor[-1]], s=34, color=col_kor, zorder=6)
    ax.scatter([2025], [chn[-1]], s=38, facecolors=et.PALETTE["paper"], edgecolors=col_chn, linewidths=1.8, zorder=7)

    ax.text(2025.4, jpn[-1] + 0.04, "Japan  1.14", fontsize=10.8, fontweight="bold", color=col_jpn, ha="left", va="center")
    ax.text(2025.4, chn[-1] - 0.03, "China  ~0.98*", fontsize=10.8, fontweight="bold", color=col_chn, ha="left", va="center")
    ax.text(2025.4, kor[-1] - 0.02, "South Korea  0.80", fontsize=10.8, fontweight="bold", color=col_kor, ha="left", va="center")

    ax.annotate(
        "China ends one-child\npolicy (2016)",
        xy=(2016.05, 1.79),
        xytext=(2018.4, 1.92),
        fontsize=9.2,
        color=et.PALETTE["text_sub"],
        ha="left",
        va="center",
        arrowprops=dict(arrowstyle="-", color=et.PALETTE["text_sub"], lw=0.85, connectionstyle="arc3,rad=0.18"),
    )
    ax.annotate(
        "Record low\n0.72 (2023)",
        xy=(2023, 0.715),
        xytext=(2020.7, 0.43),
        fontsize=9.2,
        color=et.PALETTE["text_sub"],
        ha="center",
        va="top",
        arrowprops=dict(arrowstyle="-", color=et.PALETTE["text_sub"], lw=0.85, connectionstyle="arc3,rad=-0.18"),
    )

    ax.set_xlim(2000, 2030.2)
    ax.set_ylim(0, 2.55)
    xticks = [2000, 2005, 2010, 2015, 2020, 2025]
    ax.set_xticks(xticks)
    ax.set_xticklabels(et.format_economist_years(xticks))

    et.style_right_y_above_grid(
        fig,
        ax,
        yticks=[0, 0.5, 1.0, 1.5, 2.0, 2.5],
        yticklabels=["0", "0.5", "1.0", "1.5", "2.0", "2.5"],
        zero_line=True,
        grid_color=et.PALETTE["paper_grid"],
        show_bottom_spine=True,
    )
    et.apply_economist_frame(
        fig,
        ax,
        title="East Asia’s fertility rates have fallen far below replacement",
        subtitle="Total fertility rate, births per woman",
        source="Sources: World Bank WDI (2000–24); MHLW; KOSTAT; China NBS",
        footnote="*2025 China figure is an estimate based on 7.92m NBS births (dashed)",
        left_x=0.06,
        right_x=0.95,
        header_style="full",
    )

    OUT_PNG.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT_PNG, dpi=300)
    plt.close(fig)
    print(f"Generated {OUT_PNG}")


if __name__ == "__main__":
    main()
