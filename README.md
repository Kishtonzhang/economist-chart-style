# Economist Chart Style (`economist-chart-style-en`)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](./scripts/economist_theme.py)
[![R 4.0+ / ggplot2](https://img.shields.io/badge/R-4.0%2B%20%7C%20ggplot2-276DC3.svg)](./scripts/economist_theme.R)

An open-source **Agent Skill** and reusable **Python (`matplotlib`) / R (`ggplot2`)** charting toolkit for designing, coding, and auditing publication-ready statistical figures inspired by the modern visual journalism grammar of *The Economist* (2018–2026).

> **Disclaimer**: This is an independent, unofficial open-source project created for educational and data-visualization purposes. It is **not** affiliated with, endorsed by, or sponsored by *The Economist* Group. No proprietary fonts (such as *Econ Sans*) or copyrighted publication graphics are included; all showcase figures use open system fonts and public/synthetic data.

---

## Visual Showcase

All figures below are generated directly with this skill's [`economist_theme.py`](./scripts/economist_theme.py) and visually verified against the [15-point QA checklist](./references/critique-checklist.md):

### 1. Multi-Series Time Series with Threshold & Direct Labels (Real Data)
![East Asia Total Fertility Rate 2000–2025](./assets/showcase_tfr_line.png)

### 2. Ranked Horizontal Bar Chart with Top X-Axis & Focal Row Highlight
![Ranked Horizontal Bar Chart](./assets/showcase_hbar_ranked.png)

### 3. Annotated Scatter Plot on Warm Paper Canvas with Concentric Outlier Ring
![Annotated Scatter Plot](./assets/showcase_scatter_outlier.png)

---

## What Makes This Skill Different

Distilled from systematic visual audits of 2018–2026 published figures and modern colour-accessibility standards (avoiding outdated pre-2018 blue-box tropes):

- **Modern 2018+ Canvas**: Clean white (`#FFFFFF`) default (plus optional warm paper `#F5F4EE` for editorial cards), anchored by a top Economist Red (`#E3120B`) hairline + hanging corner tag (or streamlined compact red bar).
- **Chart-Type-Specific Grid Grammar**: Horizontal thin gridlines only for time series/columns; vertical thin gridlines + top X-axis for ranked horizontal bars; thin dual gridlines + white dot halos for scatter plots.
- **Right-Aligned Above-Gridline Y-Axis**: Numeric labels float cleanly above horizontal gridlines on the right edge—with **zero 90°-rotated Y-axis titles**.
- **Colourblind-Safe Focus + Context Hierarchy**: Pushes background series into `#CFE0E8`, highlights 1–3 focal series with high-contrast red/blue/cyan pairings (never raw red vs green), and enforces crisp black zero/threshold lines.
- **Mandatory Visual QA Gate**: Includes a 15-point editorial and graphical-integrity checklist to prevent truncated bar baselines, arbitrary dual axes, and overlapping labels.

---

## Installation

### Via Skills CLI (Antigravity, Claude Code, Codex, Cursor, etc.)

```bash
npx skills add Kishtonzhang/economist-chart-style
```

### Manual Installation

Clone this repository into your agent's skills directory:

```bash
# Global (Antigravity / universal agents)
git clone https://github.com/Kishtonzhang/economist-chart-style.git ~/.agents/skills/economist-chart-style-en

# Or project-local
git clone https://github.com/Kishtonzhang/economist-chart-style.git .agents/skills/economist-chart-style-en
```

Once installed, ask your agent naturally—for example:
> *"Plot China, Japan, and South Korea's total fertility rate from 2000 to 2025 in The Economist style."*

---

## Quick Start (Standalone Python & R Usage)

### Python (`matplotlib`)

```python
import sys
sys.path.insert(0, "scripts")
import economist_theme as et

fig, ax = et.create_economist_figure(figsize=(10, 6), canvas="white")
ax.plot([2000, 2005, 2010, 2015, 2020, 2025], [1.63, 1.62, 1.69, 1.67, 1.24, 0.98],
        color=et.PALETTE["red"], linewidth=2.5)
ax.set_xticks([2000, 2005, 2010, 2015, 2020, 2025])
ax.set_xticklabels(et.format_economist_years([2000, 2005, 2010, 2015, 2020, 2025]))
et.style_right_y_above_grid(fig, ax, yticks=[0, 0.5, 1.0, 1.5, 2.0], zero_line=True)
et.apply_economist_frame(
    fig, ax,
    title="Fertility has fallen sharply since 2017",
    subtitle="Total fertility rate, births per woman",
    source="Source: World Bank WDI",
)
fig.savefig("chart.png", dpi=300)
```

### R (`ggplot2`)

```r
source("scripts/economist_theme.R")

p <- ggplot(df, aes(x = year, y = value, color = group)) +
  geom_line(linewidth = 1.1) +
  scale_y_continuous(position = "right") +
  scale_x_continuous(labels = format_economist_years_r) +
  labs(title = "Headline takeaway", subtitle = "Metric, units", caption = "Source: ...") +
  theme_economist_modern(grid_dir = "y")

save_economist_plot(p, "chart.png", width = 9.5, height = 5.8, dpi = 300)
```

---

## Repository Structure

```text
economist-chart-style/
├── SKILL.md                        # Main Agent Skill instructions (YAML frontmatter + 6-step workflow)
├── references/
│   ├── design-grammar.md           # Colour tokens, typography, axes/grids, house micro-typography
│   ├── chart-type-recipes.md       # Blueprints for 8 canonical chart types
│   └── critique-checklist.md       # 15-point editorial & graphical-integrity QA audit
├── scripts/
│   ├── economist_theme.py          # Reusable Matplotlib theme library
│   └── economist_theme.R           # Reusable ggplot2 theme library (R 4.0+ / ggplot2 4.0+)
├── examples/                       # Runnable Python & R example scripts + sample CSV
├── assets/                         # Rendered 300-DPI showcase charts
├── tests/                          # Automated Python & R smoke test suite
├── LICENSE                         # MIT License
└── README.md
```

---

## Running Tests & Examples

```bash
python3 tests/test_theme.py
python3 examples/example_line_tfr.py
Rscript examples/example_line_tfr.R
```

---

## License

MIT License — see [LICENSE](./LICENSE).
