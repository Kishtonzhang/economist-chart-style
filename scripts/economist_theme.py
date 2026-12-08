"""
Modern Economist-Style Matplotlib Theme Library (2018–2026 Visual Journalism Spec)

Features:
1. Colour tokens distilled from 2018–2026 published visual-journalism charts and
   accessibility palettes (colourblind-safe pairings and accessible text contrasts).
2. Top full-width red hairline + hanging red tag (or compact short red bar) aligned
   to a strict left rail.
3. Right-aligned Y-axis labels floating directly above horizontal gridlines, plus
   heavy black zero lines.
4. Helpers for horizontal bar charts, scatter plots (dual thin gridlines, top-right
   horizontal Y descriptor, concentric outlier rings), recession shading bands, and
   Economist year abbreviations (1980, 90, 2000, 10, 20, 25).
"""

from __future__ import annotations

from typing import Iterable, List, Optional, Sequence, Tuple

import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
from matplotlib.transforms import ScaledTranslation

# ── Core Colour Tokens (2018–2026 Modern Economist & Accessibility Palette) ──
PALETTE = {
    "red": "#E3120B",            # Brand red: top rule, tag, single focal highlight
    "blue": "#006BA2",           # Primary data blue
    "navy": "#1F2E7A",           # Deep navy for progressive emphasis
    "cyan": "#3EBCD2",           # Secondary cyan (colourblind-safe opposite to red/coral)
    "coral": "#DB444B",          # Multi-series data red
    "teal": "#379A8B",           # Third categorical series
    "yellow": "#EBB434",         # Fourth categorical series
    "purple": "#9A607F",         # Fifth categorical series
    "olive": "#B4BA39",          # Extended series
    "gold": "#D1B07C",           # Extended series
    "bg_series": "#CFE0E8",      # Pale blue-grey for background/context lines
    "grey": "#758D99",           # Sources, directional helpers, muted metadata
    "grid": "#D8DEE2",           # Subtle gridline grey on white canvas
    "paper": "#F5F4EE",          # Warm off-white editorial paper canvas
    "paper_grid": "#D4D2C9",     # Subtle gridline grey on warm paper
    "recession": "#E6ECEF",      # Subtle vertical band for recession/event windows
    "text_dark": "#121212",      # Primary ink & zero baseline
    "text_sub": "#4A4A4A",       # Subtitles & secondary labels
    "highlight_row": "#DCEAF1",  # Full-row tint for focal horizontal bar
}

SEQUENTIAL_DARK_RED = [
    ("#FDB3A4", "#121212"),  # (fill_hex, accessible_text_hex)
    ("#FE7761", "#121212"),
    ("#DF332A", "#FFFFFF"),
    ("#B11251", "#FFFFFF"),
    ("#78003C", "#FFFFFF"),
    ("#440012", "#FFFFFF"),
]


def setup_economist_rcparams() -> None:
    """Configure crisp sans-serif defaults and high-DPI export."""
    plt.rcParams["font.sans-serif"] = ["Arial", "Helvetica", "DejaVu Sans"]
    plt.rcParams["axes.unicode_minus"] = False
    plt.rcParams["figure.dpi"] = 150
    plt.rcParams["savefig.dpi"] = 300


def create_economist_figure(
    figsize: Tuple[float, float] = (10, 6),
    canvas: str = "white",
    margins: Optional[dict] = None,
):
    """
    Create a styled figure and axes with explicit margins.
    Do NOT call plt.tight_layout() alongside fig.transFigure rules/tags.
    """
    setup_economist_rcparams()
    bg = PALETTE["paper"] if canvas == "paper" else "#FFFFFF"
    fig, ax = plt.subplots(figsize=figsize)
    fig.patch.set_facecolor(bg)
    ax.set_facecolor(bg)
    default_margins = dict(left=0.06, right=0.95, top=0.76, bottom=0.14)
    if margins:
        default_margins.update(margins)
    fig.subplots_adjust(**default_margins)
    return fig, ax


def apply_economist_frame(
    fig: plt.Figure,
    ax: plt.Axes,
    title: str,
    subtitle: str,
    source: str,
    left_x: float = 0.06,
    right_x: float = 0.95,
    header_style: str = "full",
    footnote: Optional[str] = None,
) -> None:
    """
    Draw the top Economist red anchor, left-aligned title/subtitle, and bottom source.
    header_style:
      - 'full': full-width red hairline + top-left hanging red rectangle tag
      - 'short': compact top-left red bar (2023–2026 digital/social variant)
    """
    red_y = 0.965
    if header_style == "full":
        ax.plot(
            [left_x, right_x],
            [red_y, red_y],
            transform=fig.transFigure,
            clip_on=False,
            color=PALETTE["red"],
            linewidth=1.8,
            solid_capstyle="butt",
            zorder=20,
        )
        ax.add_patch(
            mpatches.Rectangle(
                (left_x, red_y - 0.022),
                width=0.055,
                height=0.022,
                facecolor=PALETTE["red"],
                edgecolor="none",
                transform=fig.transFigure,
                clip_on=False,
                zorder=21,
            )
        )
        title_y = 0.915
        subtitle_y = 0.858
    else:
        ax.add_patch(
            mpatches.Rectangle(
                (left_x, red_y - 0.012),
                width=0.06,
                height=0.012,
                facecolor=PALETTE["red"],
                edgecolor="none",
                transform=fig.transFigure,
                clip_on=False,
                zorder=21,
            )
        )
        title_y = 0.925
        subtitle_y = 0.868

    if title:
        fig.text(
            left_x,
            title_y,
            title,
            fontsize=15.5,
            fontweight="bold",
            color=PALETTE["text_dark"],
            ha="left",
            va="top",
        )
    if subtitle:
        fig.text(
            left_x,
            subtitle_y,
            subtitle,
            fontsize=11.5,
            color=PALETTE["text_sub"],
            ha="left",
            va="top",
        )
    if source:
        fig.text(
            left_x,
            0.032,
            source,
            fontsize=9.0,
            color=PALETTE["grey"],
            ha="left",
            va="bottom",
        )
    if footnote:
        fig.text(
            right_x,
            0.032,
            footnote,
            fontsize=8.5,
            color=PALETTE["grey"],
            ha="right",
            va="bottom",
        )


def style_right_y_above_grid(
    fig: plt.Figure,
    ax: plt.Axes,
    yticks: Optional[Sequence[float]] = None,
    yticklabels: Optional[Sequence[str]] = None,
    zero_line: bool = True,
    grid_color: Optional[str] = None,
    show_bottom_spine: bool = True,
) -> None:
    """
    Signature Economist time-series/column axes:
    - Horizontal subtle gridlines only; no top/left/right spines.
    - Right-aligned Y-axis labels sitting directly above each gridline.
    - Heavy black zero line when data spans strictly across zero (ymin < 0 < ymax).
    """
    gcol = grid_color or PALETTE["grid"]
    for name in ("top", "left", "right"):
        ax.spines[name].set_visible(False)
    ax.spines["bottom"].set_visible(show_bottom_spine)
    if show_bottom_spine:
        ax.spines["bottom"].set_color(PALETTE["text_dark"])
        ax.spines["bottom"].set_linewidth(1.0)

    ax.yaxis.tick_right()
    if yticks is not None:
        ax.set_yticks(yticks)
    if yticklabels is not None:
        ax.set_yticklabels(yticklabels)

    ax.yaxis.grid(True, color=gcol, linewidth=0.75, zorder=0)
    ax.xaxis.grid(False)
    ax.set_axisbelow(True)

    ax.tick_params(axis="y", length=0, pad=0, labelsize=10, labelcolor=PALETTE["text_sub"])
    ax.tick_params(axis="x", length=4.5, width=0.9, color=PALETTE["text_dark"], labelsize=10, labelcolor=PALETTE["text_dark"], pad=5)

    offset = ScaledTranslation(-2 / 72, 3.5 / 72, fig.dpi_scale_trans)
    for lbl in ax.get_yticklabels():
        lbl.set_ha("right")
        lbl.set_va("bottom")
        lbl.set_transform(lbl.get_transform() + offset)

    if zero_line:
        ymin, ymax = ax.get_ylim()
        if ymin < 0 < ymax or (not show_bottom_spine and ymin <= 0 <= ymax):
            ax.axhline(0, color=PALETTE["text_dark"], linewidth=1.15, zorder=2)


def style_horizontal_bar_axes(
    ax: plt.Axes,
    x_on_top: bool = True,
    grid_color: Optional[str] = None,
) -> None:
    """Economist horizontal bar axes: vertical gridlines only, top numeric X-axis, black x=0 line."""
    gcol = grid_color or PALETTE["grid"]
    for name in ("top", "right", "bottom"):
        ax.spines[name].set_visible(False)
    ax.spines["left"].set_visible(True)
    ax.spines["left"].set_color(PALETTE["text_dark"])
    ax.spines["left"].set_linewidth(1.1)
    ax.spines["left"].set_position(("data", 0))

    if x_on_top:
        ax.xaxis.tick_top()
        ax.xaxis.set_label_position("top")
    ax.xaxis.grid(True, color=gcol, linewidth=0.75, zorder=0)
    ax.yaxis.grid(False)
    ax.set_axisbelow(True)
    ax.tick_params(axis="x", length=0, pad=6, labelsize=10, labelcolor=PALETTE["text_sub"])
    ax.tick_params(axis="y", length=0, pad=8, labelsize=10.5, labelcolor=PALETTE["text_dark"])


def style_scatter_axes(
    fig: plt.Figure,
    ax: plt.Axes,
    y_header_top_right: Optional[str] = None,
    grid_color: Optional[str] = None,
) -> None:
    """Economist scatter axes: subtle dual gridlines, right Y-axis above grid, horizontal top-right Y descriptor."""
    style_right_y_above_grid(fig=fig, ax=ax, zero_line=False, grid_color=grid_color, show_bottom_spine=True)
    gcol = grid_color or PALETTE["grid"]
    ax.xaxis.grid(True, color=gcol, linewidth=0.7, zorder=0)

    if y_header_top_right:
        ax.text(
            1.0,
            1.045,
            y_header_top_right,
            transform=ax.transAxes,
            ha="right",
            va="bottom",
            fontsize=10.0,
            color=PALETTE["text_dark"],
        )


def format_economist_years(years: Iterable[int]) -> List[str]:
    """
    Format multi-decade year labels in Economist house style:
    4 digits for start year and century marks, 2 digits elsewhere.
    Example: [1980, 1990, 2000, 2010, 2020, 2025] -> ['1980', '90', '2000', '10', '20', '25']
    """
    yrs = list(years)
    return [str(y) if (i == 0 or y % 100 == 0) else f"{y % 100:02d}" for i, y in enumerate(yrs)]


def highlight_outlier_ring(
    ax: plt.Axes,
    x: float,
    y: float,
    color: str = PALETTE["red"],
    s_inner: float = 55,
    s_outer: float = 165,
    zorder: int = 8,
) -> None:
    """Highlight a focal scatter outlier with a solid fill + concentric black outer ring."""
    ax.scatter([x], [y], s=s_outer, facecolors="none", edgecolors=PALETTE["text_dark"], linewidths=1.3, zorder=zorder)
    ax.scatter([x], [y], s=s_inner, facecolors=color, edgecolors="none", zorder=zorder + 1)


def add_recession_band(
    ax: plt.Axes,
    x_start: float,
    x_end: float,
    label: Optional[str] = None,
    label_y: Optional[float] = None,
    color: str = PALETTE["recession"],
    alpha: float = 0.75,
) -> None:
    """Shade a historical recession or shock window behind data lines."""
    ax.axvspan(x_start, x_end, color=color, alpha=alpha, linewidth=0, zorder=0)
    if label:
        ymin, ymax = ax.get_ylim()
        y_pos = label_y if label_y is not None else ymax - 0.04 * (ymax - ymin)
        ax.text(
            (x_start + x_end) / 2,
            y_pos,
            label,
            fontsize=8.8,
            color=PALETTE["grey"],
            ha="center",
            va="top",
            zorder=2,
        )
