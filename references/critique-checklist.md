# 15-Point Economist Chart QA & Anti-Distortion Checklist

Synthesized from Sarah Leo (*"Mistakes, we've drawn a few"*), Alan Smith's visual journalism principles, and Economist Impact's accessibility guidelines. Audit every rendered figure before delivery; fix any failed item before signing off.

---

## A. Editorial Clarity (The 3-Second Test)

- [ ] **1. Takeaway Headline**: Does the title communicate a clear finding or narrative hook rather than a passive variable list?
- [ ] **2. Complete Subtitle Metadata**: Does the subtitle state geography/scope, metric definition, unit (`%`, `$bn`, `lb`), and time span?
- [ ] **3. Unmistakable Focal Hierarchy**: Within 3 seconds, does the reader's eye land on 1–3 highlighted elements rather than fighting equal-weight rainbow clutter?
- [ ] **4. Familiar Format**: Did you choose the simplest standard chart type that answers the question (avoiding 3D effects, radar charts, or gimmick layouts)?

## B. Mathematical & Graphical Integrity

- [ ] **5. Zero Baseline Compliance**: Do all bar, column, and stacked-area charts start strictly at zero with no broken bars?
- [ ] **6. Dual-Axis Discipline**: Have you avoided arbitrary dual Y-axes that imply false correlation? (Prefer base-year indexing or stacked small multiples.)
- [ ] **7. Transparent Truncation**: If a scatter or line axis does not start at zero, is the scale honest and clearly signalled (e.g., zig-zag axis break or explicit subtitle note)?
- [ ] **8. Meaningful Ordering**: Are bars and small-multiple panels sorted by the key metric or natural order rather than default alphabetical order?

## C. Economist Frame & Micro-Typography

- [ ] **9. Left-Rail Alignment**: Do the red tag, headline, subtitle, left labels, and source footer align cleanly to a single vertical left rail?
- [ ] **10. Axis & Zero-Line Hierarchy**:
  - Line/column charts: horizontal thin grey gridlines only + right-aligned Y-axis labels sitting above gridlines + crisp black zero line?
  - Horizontal bar charts: vertical thin grey gridlines only + crisp black vertical zero line?
- [ ] **11. Zero Rotated Y-Axis Titles**: Are there zero 90°-rotated vertical Y-axis labels?
- [ ] **12. Legend Elimination**: Did you use direct labels or headline-as-legend wherever feasible, falling back only to a compact borderless top legend?

## D. Accessibility & Pixel-Level Visual QA

- [ ] **13. Colourblind & Contrast Safe**: No pure red–green opposing pairs; white text on dark fills and black text on light fills.
- [ ] **14. Zero Overlap or Clipping**: Visually open the rendered PNG/PDF and verify zero collisions across the red rule/tag, title, right-hand Y-axis numbers, inline labels, callout arrows, and footer.
- [ ] **15. Attribution & Resolution**: Bottom-left `Sources:` line (with italicized publication names) and matched `*` footnotes present; exported cleanly at 300 DPI (and/or vector SVG/PDF).
