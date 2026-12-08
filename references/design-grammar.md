# The Economist Visual Grammar & Design Tokens

Distilled from visual audits of 2018–2026 published *Economist* and *Economist Impact* figures, official GitHub data-team scripts, and Economist Impact's colour-accessibility framework (*Nightingale*).

---

## 1. Canvas & Top Anchor Variants

| Variant | Canvas Fill | Top Brand Anchor | Best Used For |
|---------|------------|------------------|---------------|
| **Modern Editorial (Default)** | `#FFFFFF` (pure white) | Full-width red hairline (`#E3120B`, ~1.5–2pt) + small solid red rectangle hanging at top-left | Research papers, policy briefs, web articles |
| **Compact Digital / Social** | `#FFFFFF` (pure white) | Short solid red (or charcoal) bar at top-left without full-width hairline | Slides, mobile cards, dense heatmaps/matrices |
| **Warm Paper / Scrollytelling** | `#F5F4EE` or `#F1EEE6` | Flush top-left solid red rectangle tag | Long-form essays, scrollytelling, print-like editorial cards |
| **Classic Pre-2018 (Legacy)** | `#D5E4EB` / `#DCEAF1` | Top-left red tag + white/light-grey gridlines | Only when explicitly recreating legacy `ggthemes::theme_economist` |

---

## 2. Colour System & Accessibility Tokens

### 2.1 Core Hex Palette

| Role | Token | Hex | Functional Rule |
|------|-------|-----|-----------------|
| Brand Accent Red | `ECON_RED` | `#E3120B` | Top rule, red tag, and the single focal highlight series |
| Primary Data Blue | `ECON_BLUE` | `#006BA2` | Default primary series, monochrome bars, standard main line |
| Deep Navy | `ECON_NAVY` | `#1F2E7A` | Darkest step in a progressive highlight sequence (e.g., latest year) |
| Cyan | `ECON_CYAN` | `#3EBCD2` | Secondary comparison series or positive/opposing pole |
| Coral Data Red | `ECON_CORAL` | `#DB444B` | Multi-series data red (softer than brand `#E3120B`) |
| Teal Green | `ECON_TEAL` | `#379A8B` | Third categorical series or intermediate sequential step |
| Amber Yellow | `ECON_YELLOW` | `#EBB434` | Fourth categorical accent (avoid for thin text on white) |
| Muted Purple | `ECON_PURPLE` | `#9A607F` | Fifth categorical series |
| Olive / Warm Gold | `ECON_OLIVE` / `ECON_GOLD` | `#B4BA39` / `#D1B07C` | Extended categories (keep highlighted series ≤ 4 per chart) |
| Context Series Blue-Grey | `ECON_BG_SERIES` | `#CFE0E8` | Historical spaghetti lines and de-emphasized peers |
| Neutral Metadata Grey | `ECON_GREY` | `#758D99` | Sources, directional cues, secondary labels |
| Subtle Gridline Grey | `ECON_GRID` | `#D8DEE2` | Thin major gridlines on white canvas (`#D4DCE0` on warm paper) |
| Primary Ink | `TEXT_DARK` | `#121212` | Headlines, zero baseline, focal callouts |
| Secondary Ink | `TEXT_SUB` | `#4A4A4A` | Subtitles, tick labels, explanatory notes |

### 2.2 Sequential, Diverging & Colourblind-Safe Rules

- **Economist Impact 6-Stop Dark-Red Sequential Scale** (explicit text contrast):
  - Use **white text (`#FFFFFF`)** on: `#440012`, `#78003C`, `#B11251`, `#DF332A`
  - Use **black text (`#121212`)** on: `#FE7761`, `#FDB3A4`
- **Blue–White–Red Diverging Scale**: Cool blue-grey (`#5B76B8` → `#C6D2E8`) for negative anomalies, crisp neutral zero (`#F7F7F7` with a black hairline divider at `0`), warm red (`#F9C6C2` → `#E3120B`) for positive anomalies.
- **Colour-Vision Deficiency Rule**: Roughly 8% of men have red–green colour deficiency. Never pair pure red and pure green for opposing values; pair **red/coral (`#DB444B` / `#E3120B`) with cyan/blue (`#3EBCD2` / `#006BA2`)**.

---

## 3. Typography Hierarchy

| Element | Official Typeface | Open/System Fallbacks | Recommended Size (10×6 in) | Weight & Colour |
|---------|------------------|-----------------------|----------------------------|-----------------|
| Headline (Title) | Econ Sans Bold | Arial / Helvetica / DejaVu Sans | 15–17 pt | Bold, `#121212` |
| Subtitle | Econ Sans Regular | Arial / Helvetica / DejaVu Sans | 11–12.5 pt | Regular, `#262626` |
| Inline Series Labels | Econ Sans Bold/Reg | Arial / Helvetica / DejaVu Sans | 9.5–11 pt | Bold (matching focus colour) or Regular `#555555` |
| Axis Tick Labels | Econ Sans Condensed | Arial / Helvetica / DejaVu Sans | 9.5–10.5 pt | Regular, `#333333` |
| Directional Cues | Econ Sans Regular | Arial / Helvetica / DejaVu Sans | 9–9.5 pt | Regular, `#758D99` |
| Source & Footnotes | Econ Sans Light/Reg | Arial / Helvetica / DejaVu Sans | 8.5–9 pt | Regular, `#758D99` |

---

## 4. Axes, Grids & House Micro-Typography

1. **Right-Aligned Above-Gridline Y-Axis**:
   - Remove top, left, and right spines.
   - Move Y-axis labels to the right (`ax.yaxis.tick_right()`) with zero tick length (`length=0`).
   - Align each label `ha='right', va='bottom'` and offset ~2–4 pt upward so numbers sit cleanly **on top of** each horizontal gridline inside the right edge.
2. **Zero & Threshold Emphasis**:
   - When `y = 0` is the bottom baseline, render the bottom spine in `#121212` (`1.1 pt`).
   - When values span negative and positive, draw an explicit crisp black zero line (`linewidth=1.1`) above the light grey gridlines (`linewidth=0.7`).
3. **Economist Year & Month Formatting**:
   - **Multi-decade years**: Full 4-digit starting year and century mark (`2000`), 2-digit abbreviations elsewhere (`1980, 90, 2000, 10, 20, 25` or `2014, 16, 18, 20, 22, 24`). Optionally add short ticks for every year and taller ticks for labeled intervals.
   - **Calendar months**: Draw short vertical tick dividers at month boundaries and centre `Jan`–`Dec` labels **between** ticks.
4. **Headline-as-Legend & Direct Callouts**:
   - Colour a single focal word in the title to match the highlighted series (e.g., *"The strange revival of [red]vinyl[/red] records"*).
   - Use thin curved leader lines (`connectionstyle="arc3,rad=0.2"`) with tiny terminal dots only when direct placement would collide.
5. **House Abbreviations & Punctuation**:
   - Use comma-unit phrasing (`Weight of car, lb`, `Voter turnout, %`, `2020 $bn`, `2016, '000`).
   - Use lowercase `v` without a period (`deprivation v density`).
   - Italicize publication names in the source line (`Sources: World Bank; *The Economist*`).
   - Show a small zig-zag break symbol (`~v~`) if a scatter or line axis deliberately omits zero.
