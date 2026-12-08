# Showcase Example (R / ggplot2): East Asia Total Fertility Rate (2000–2025)
# Run from repo root: Rscript examples/example_line_tfr.R

source("scripts/economist_theme.R")

df <- read.csv("examples/data/east_asia_tfr_2000_2025.csv")
df_long <- rbind(
  data.frame(year = df$year, country = "China", tfr = df$china),
  data.frame(year = df$year, country = "Japan", tfr = df$japan),
  data.frame(year = df$year, country = "South Korea", tfr = df$south_korea)
)

p <- ggplot(df_long, aes(x = year, y = tfr, color = country)) +
  geom_segment(aes(x = 2000, xend = 2025.2, y = 2.1, yend = 2.1),
               inherit.aes = FALSE, linetype = "dashed", color = "#5A6973", linewidth = 0.5) +
  annotate("text", x = 2000.2, y = 2.15, label = "Replacement rate (2.1)",
           hjust = 0, vjust = 0, size = 3.4, fontface = "bold", color = "#5A6973") +
  geom_line(linewidth = 1.1) +
  scale_color_manual(values = c(
    "China" = econ_palette[["red"]],
    "Japan" = econ_palette[["blue"]],
    "South Korea" = "#1C9EB8"
  )) +
  scale_y_continuous(position = "right", limits = c(0, 2.55), breaks = seq(0, 2.5, 0.5), expand = c(0, 0)) +
  scale_x_continuous(breaks = seq(2000, 2025, 5), labels = format_economist_years_r,
                     expand = expansion(mult = c(0.01, 0.08))) +
  labs(
    title = "East Asia's fertility rates have fallen far below replacement",
    subtitle = "Total fertility rate, births per woman",
    caption = "Sources: World Bank WDI (2000-24); MHLW; KOSTAT; China NBS (2025 China is an estimate)",
    x = NULL
  ) +
  theme_economist_modern(canvas = "paper", grid_dir = "y")

dir.create("tests/out", showWarnings = FALSE, recursive = TRUE)
save_economist_plot(p, "tests/out/r_tfr_line.png", width = 9.5, height = 5.8, dpi = 300, header_style = "full")
cat("Generated tests/out/r_tfr_line.png\n")
