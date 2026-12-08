---
name: economist-chart-style-en
description: >-
  Design, code, and audit statistical figures and editorial charts in the modern style of The Economist (2018–2026 visual journalism system). Use when creating publication-ready Python (matplotlib) or R (ggplot2) charts, upgrading raw analytical plots into magazine-grade visual stories, or critiquing charts for clarity, visual hierarchy, and graphical integrity.
---

# The Economist Chart Style & Visual Journalism Guide

This skill codifies the real-world design grammar of *The Economist*'s Visual & Data Journalism team and Economist Impact (derived from 2018–2026 published figures, official GitHub data-team scripts, and published colour-accessibility standards). It guides an agent from raw data to a visually verified, magazine-grade chart.

> **Guiding Principle**: A chart is not a data dump—it is an editorial argument backed by evidence. A reader should grasp the core message within **three seconds**.

---

## Progressive Disclosure Map

Load supporting references only when needed for the task at hand:

- Exact hex tokens, typography hierarchy, axis/grid rules, and house micro-typography → [design-grammar.md](./references/design-grammar.md)
- Chart-by-chart blueprints (line, horizontal bar, scatter, small multiples, stacked area, heatmap, uncertainty ribbon, dot-strip/dumbbell) → [chart-type-recipes.md](./references/chart-type-recipes.md)
- 15-point editorial and graphical-integrity audit checklist → [critique-checklist.md](./references/critique-checklist.md)
- Reusable Python (`matplotlib`) theme library → [economist_theme.py](./scripts/economist_theme.py)
- Reusable R (`ggplot2`) theme library → [economist_theme.R](./scripts/economist_theme.R)

---

## End-to-End Chart Production Workflow (6 Steps)

### Step 1: Write the Headline Before Plotting

Before writing a single line of plotting code, lock down three decisions:
1. **Insight-Driven Headline (Title)**: State the takeaway—or use a crisp editorial hook—rather than a dry label (e.g., *"The strange revival of vinyl records"*, not *"US Music Revenues 1973–2020"*).
2. **Scope & Unit Subtitle**: Directly below the title, state **geography/scope, metric, unit, and period** using Economist house phrasing (e.g., *"United States, recorded-music revenues by format, 2020 $bn"*).
3. **Stick to Familiar Formats ("Don't make readers install new software")**: Default to line charts, horizontal bar charts, vertical column charts, scatter plots, heatmaps, small multiples, or dot-strip/dumbbell plots. The more complex the topic, the simpler the chart form must be.

### Step 2: Signal-First Data Preparation

Follow the Economist Data Team's pre-plotting discipline before encoding visuals:
- **Sort purposefully**: Always sort horizontal bars and small-multiple rows by the focal metric (never leave alphabetical order unless inherently geographic/chronological).
- **Normalize for comparison**: Prefer base-year indexing (`2019 = 100`), percentage changes, standard deviations from a historical baseline, or benchmark differences over raw incomparable levels.
- **Assign Focus vs Context**: Explicitly separate 1–3 **focus series** from all **context series** so visual weight mirrors editorial importance.

### Step 3: Build the Modern Economist Frame

Use the modern post-2018 white canvas (`#FFFFFF`) by default (use warm editorial paper `#F5F4EE` only when a print/scrollytelling card feel is requested):

1. **Top Brand Anchor**: A full-width hairline rule in Economist Red (`#E3120B`) paired with a small solid red rectangular tag hanging at the top-left—or the streamlined 2023–2026 short top-left red bar for compact digital/social layouts.
2. **Strict Left Alignment Rail**: The red tag, title, subtitle, category labels (when applicable), and source footer must share a single vertical left rail (`LEFT_X`).
3. **Chart-Type-Specific Axes & Gridlines**:
   - **Line / Column / Area charts**: Horizontal major gridlines only (`#D8DEE2`, thin). Right-align Y-axis labels **sitting directly above each horizontal gridline**, with no vertical Y-axis spine and no tick stubs.
   - **Horizontal bar / Dot-strip charts**: Vertical major gridlines only, numeric X-axis cleanly placed at top (or bottom), crisp black vertical zero line (`x = 0`).
   - **Scatter plots**: Thin horizontal and vertical gridlines; give dots thin white halos (`edgecolor='white'`) so dense clusters stay legible.
4. **Heavy Black Zero & Threshold Lines**: Bars must start at zero. Whenever values cross zero or reference a key threshold (e.g., `0`, `270 to win`), render that line in crisp black (`#121212`) heavier than ordinary gridlines.
5. **Bottom-Left Attribution**: Place muted grey sourcing at the bottom left (`Sources: ...; *The Economist*`) with italic publication names and matched asterisk footnotes (`*`).

### Step 4: Colour Restraint, Direct Labeling & Micro-Typography

- **Core Palette**: Brand red `#E3120B`, primary blue `#006BA2`, deep navy `#1F2E7A`, cyan `#3EBCD2`, coral data red `#DB444B`, teal `#379A8B`, yellow `#EBB434`, purple `#9A607F`; push context series back into pale blue-grey `#CFE0E8` or neutral `#B7C6CF`.
- **Accessibility Baseline**: Never pair pure red and pure green for opposing categories; use **red/coral vs cyan/blue**. Ensure high text-on-fill contrast (white text on dark fills, black text on light fills).
- **Replace Legend Boxes**: Put bold, colour-matched direct labels beside line endpoints or inside stacked areas, or colour a single keyword in the headline (*headline-as-legend*).
- **Zero-Rotation Y-Axis Titles**: Never rotate Y-axis labels 90°. Place units in the subtitle or horizontally above the top-right Y-axis value.
- **House Micro-Typography**: Abbreviate long year spans as `1980, 90, 2000, 10, 20, 25`; centre month labels between boundary ticks; use lowercase `v` (no period) for comparisons (`deprivation v density`); add muted directional cues in empty corners (`↓ Below normal`, `More deprived →`).

### Step 5: Render with Production Scripts

- **Python (`matplotlib`)**: Import [economist_theme.py](./scripts/economist_theme.py) for `apply_economist_frame()`, `style_right_y_above_grid()`, `format_economist_years()`, and palette constants.
  - **Layout Trap to Avoid**: Never call `plt.tight_layout()` when using `fig.transFigure` red rules/tags; control margins explicitly with `fig.subplots_adjust(...)` and export at `dpi=300` (plus `SVG/PDF` for publication).
- **R (`ggplot2`)**: Source [economist_theme.R](./scripts/economist_theme.R) and apply `theme_economist_modern()` plus `add_economist_header()`.

### Step 6: Mandatory Visual Verification

Never stop at "the script exited 0". Open and visually inspect the rendered PNG/PDF against [critique-checklist.md](./references/critique-checklist.md):
1. Confirm zero overlap or clipping across the red tag, title, subtitle, right-aligned Y-axis labels, inline annotations, and source footer.
2. Confirm the 3-second focal point immediately draws the eye to the headline takeaway.
3. Confirm honest scales, zero baseline compliance, legible text contrast, and crisp vector/300-DPI rendering.

If any collision, visual clutter, or hierarchy weakness appears, adjust margins, nudge label coordinates, or mute context elements, then re-render and re-inspect.
