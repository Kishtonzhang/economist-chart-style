# Eight Canonical Economist Chart Blueprints

Actionable visual recipes distilled from 2018–2026 published *Economist* and *Economist Impact* charts.

---

## 1. Focus + Context Line Chart (Spaghetti Highlight)
- **Observed Benchmarks**: *Antarctic sea-ice extent* (2023), *GDP per hour* (2026)
- **Use When**: Comparing 1–3 focal entities/years against a crowd of peers or historical trajectories.
- **Blueprint**:
  - Push all background lines into `#CFE0E8` (`linewidth=0.8–1.0`, low opacity).
  - Highlight 1–3 focal series with stepped luminance (`#3EBCD2` → `#006BA2` → `#1F2E7A`) or a single `#E3120B` red line (`linewidth=2.2–2.8`).
  - Horizontal light grey gridlines only; crisp black `y = 0` line; right-aligned Y-axis numbers above gridlines.
  - Place bold colour-matched series names directly beside endpoints/peaks.
  - Render forecasts as dashed lines (`--`) and historical recessions as subtle vertical grey bands.

## 2. Ranked Horizontal Bar Chart
- **Observed Benchmark**: Sarah Leo's *Left-click* redesign (2019)
- **Use When**: Comparing rankings, long category names, or cross-country/regional magnitudes.
- **Blueprint**:
  - Sort strictly descending or ascending by value.
  - Place the numeric X-axis at the **top** (or bottom), use **vertical** light grey gridlines only, and draw a crisp black vertical zero line (`x = 0`).
  - Colour bars uniformly in `ECON_BLUE` (`#006BA2`); emphasize one focal bar with `ECON_RED` (`#E3120B`) or a subtle shaded full-row highlight band + bold label.
  - Left-align category labels to `LEFT_X`. Never use a broken bar.

## 3. Annotated Scatter Plot & Smooth Trend
- **Observed Benchmarks**: *Blackpool fast-food density* (2023), *Weight of cars and fatalities* (2024), *Russian elections* (2021)
- **Use When**: Revealing correlation, nonlinear patterns, clusters, or standout outliers.
- **Blueprint**:
  - Keep **both** thin horizontal and vertical gridlines (omit internal gridlines only when the story is about hidden grid artifacts in raw points).
  - Give dots thin white borders (`edgecolors='white', linewidths=0.6`) to keep dense clusters readable.
  - When overlaying regression/LOESS curves, drop raw points to `alpha=0.25–0.35` and draw crisp solid trend lines.
  - Highlight focal outliers in `ECON_RED` with an **extra concentric black outer ring** and bold red direct label.
  - Place the Y-axis descriptor horizontally at top-right (never rotated 90°); add subtle grey directional helpers (`More deprived →`, `More fast food ↑`) in open corners.

## 4. Small Multiples (Facet Grid)
- **Observed Benchmark**: *Change in foot traffic around metro stations* (2020)
- **Use When**: Comparing 5+ entities where overlaying lines/bars would create unreadable clutter.
- **Blueprint**:
  - Enforce a shared Y-axis scale across all panels (unless explicitly noted otherwise).
  - Sort panels by the headline summary metric to expose an immediate macro pattern.
  - Repeat a crisp dark zero baseline on every row, but display right-aligned Y-axis scale numbers **only on the top and/or bottom panel** to cut visual repetition.

## 5. Stacked Step / Area Chart
- **Observed Benchmark**: *The strange revival of vinyl records* (2023)
- **Use When**: Tracking both total volume and compositional shifts across ≤ 5 categories over time.
- **Blueprint**:
  - Order layers logically so the primary story sits at the base or top edge for accurate thickness reading.
  - Label categories directly **inside** each filled band (white text on dark fills, black text on light fills).
  - Combine with headline-as-legend colouring and a thin curved black callout arrow pointing to the latest inflection.

## 6. Calendar / Matrix Heatmap
- **Observed Benchmark**: *Global surface air-temperature anomalies* (2026)
- **Use When**: Displaying intensity across two discrete dimensions (e.g., Year × Month, Region × Metric).
- **Blueprint**:
  - Separate cells with crisp white hairlines (`linewidth=0.5`).
  - Place abbreviated years along the **top** (`1980, 90, 2000, 10, 20, 25`) and months on the left.
  - Put a compact discrete diverging colour bar at top-right with a sharp black vertical tick at `0`.
  - Frame the headline anomaly period with a crisp solid black rectangle and bold takeaway label directly below it.

## 7. Uncertainty Ribbon / Forecast Fan Chart
- **Observed Benchmarks**: *2020 US election forecast*, *Ukraine war casualties meta-estimate* (2026)
- **Use When**: Communicating model uncertainty, confidence/prediction intervals, or polling ranges over time.
- **Blueprint**:
  - Layer a wider pale ribbon (e.g., 95% PI) beneath a narrower, slightly darker ribbon (e.g., 95% CI, thin dashed border) and a bold solid central estimate line.
  - Mark decisive thresholds (e.g., `270 to win`) with a crisp black horizontal line and bold right-aligned text directly above it.
  - Mark cutoff or event dates with crisp vertical black lines topped by small downward triangles (`▼`), labeling live estimates immediately beside the line end.

## 8. Dot-Strip + Mean Bar / Dumbbell Chart
- **Observed Benchmarks**: *Online dating filters* (2023), *GDP per hour decomposition* (2026)
- **Use When**: Comparing paired outcomes across two groups, two periods, or sequential decomposition steps.
- **Blueprint**:
  - Pair colourblind-safe high-contrast hues (`ECON_CORAL`/`ECON_RED` vs `ECON_CYAN`/`ECON_BLUE`).
  - Plot individual subgroups as translucent dots (optionally sized by sample size) behind opaque thick vertical mean bars, or connect paired dots with neutral `#B7C6CF` segments.
  - Place bold colour-coded group names directly above the top row's clusters instead of adding a legend box.
