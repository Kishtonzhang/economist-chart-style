# ==============================================================================
# Modern Economist-Style ggplot2 Theme Library (2018–2026 Visual Journalism Spec)
# Tested on R 4.4.1 with ggplot2 4.0.2.
# ==============================================================================

library(ggplot2)
library(grid)

econ_palette <- c(
  red           = "#E3120B",
  blue          = "#006BA2",
  navy          = "#1F2E7A",
  cyan          = "#3EBCD2",
  coral         = "#DB444B",
  teal          = "#379A8B",
  yellow        = "#EBB434",
  purple        = "#9A607F",
  olive         = "#B4BA39",
  gold          = "#D1B07C",
  bg_series     = "#CFE0E8",
  grey          = "#758D99",
  grid          = "#D8DEE2",
  paper         = "#F5F4EE",
  recession     = "#E6ECEF",
  text_dark     = "#121212",
  text_sub      = "#4A4A4A",
  highlight_row = "#DCEAF1"
)

#' Modern Economist ggplot2 Theme (white or warm paper canvas)
#' @param base_size Base font size in pt
#' @param base_family Font family (e.g., "Arial" or "Helvetica")
#' @param canvas "white" (default) or "paper" (warm editorial card)
#' @param grid_dir "y" (line/column), "x" (horizontal bar), or "both" (scatter)
theme_economist_modern <- function(
  base_size = 11,
  base_family = "",
  canvas = c("white", "paper"),
  grid_dir = c("y", "x", "both")
) {
  canvas <- match.arg(canvas)
  grid_dir <- match.arg(grid_dir)
  bg <- if (canvas == "paper") econ_palette[["paper"]] else "#FFFFFF"
  grid_col <- econ_palette[["grid"]]

  grid_x <- if (grid_dir %in% c("x", "both")) element_line(color = grid_col, linewidth = 0.4) else element_blank()
  grid_y <- if (grid_dir %in% c("y", "both")) element_line(color = grid_col, linewidth = 0.4) else element_blank()

  theme_minimal(base_size = base_size, base_family = base_family) +
    theme(
      plot.background       = element_rect(fill = bg, color = NA),
      panel.background      = element_rect(fill = bg, color = NA),
      panel.grid.major.x    = grid_x,
      panel.grid.major.y    = grid_y,
      panel.grid.minor      = element_blank(),
      axis.line.x           = if (grid_dir != "x") element_line(color = econ_palette[["text_dark"]], linewidth = 0.5) else element_blank(),
      axis.line.y           = element_blank(),
      axis.ticks.y          = element_blank(),
      axis.ticks.x          = if (grid_dir != "x") element_line(color = econ_palette[["text_dark"]], linewidth = 0.45) else element_blank(),
      axis.ticks.length     = unit(4, "pt"),
      axis.title.y          = element_blank(), # Never rotate Y-axis labels 90 deg
      axis.title.x          = element_text(color = econ_palette[["text_dark"]], size = rel(0.95), margin = margin(t = 8)),
      axis.text             = element_text(color = econ_palette[["text_sub"]], size = rel(0.92)),
      axis.text.y.right     = element_text(hjust = 1, vjust = -0.35, margin = margin(l = -18)),
      plot.title            = element_text(face = "bold", size = rel(1.35), color = econ_palette[["text_dark"]], hjust = 0, margin = margin(t = 16, b = 4)),
      plot.subtitle         = element_text(size = rel(1.02), color = econ_palette[["text_sub"]], hjust = 0, margin = margin(b = 12)),
      plot.caption          = element_text(size = rel(0.82), color = econ_palette[["grey"]], hjust = 0, margin = margin(t = 10)),
      plot.title.position   = "plot",
      plot.caption.position = "plot",
      legend.position       = "top",
      legend.justification  = "left",
      legend.title          = element_blank(),
      legend.key            = element_blank(),
      plot.margin           = margin(t = 20, r = 16, b = 12, l = 16)
    )
}

#' Format multi-decade years in Economist style (1980, 90, 2000, 10, 20)
format_economist_years_r <- function(x) {
  sapply(seq_along(x), function(i) {
    yr <- as.integer(x[i])
    if (is.na(yr)) return("")
    if (i == 1 || yr %% 100 == 0) as.character(yr) else sprintf("%02d", yr %% 100)
  })
}

#' Add a subtle vertical recession/event shading band to a ggplot
add_recession_band_r <- function(xmin, xmax, fill = econ_palette[["recession"]], alpha = 0.75) {
  annotate("rect", xmin = xmin, xmax = xmax, ymin = -Inf, ymax = Inf, fill = fill, alpha = alpha)
}

#' Export ggplot with Economist top red anchor ("full" hairline + tag, or "short" compact bar)
save_economist_plot <- function(
  plot_obj,
  filename,
  width = 9.5,
  height = 5.8,
  dpi = 300,
  header_style = c("full", "short")
) {
  header_style <- match.arg(header_style)
  ext <- tolower(tools::file_ext(filename))
  if (ext == "pdf") {
    pdf(filename, width = width, height = height)
  } else if (ext == "svg") {
    svg(filename, width = width, height = height)
  } else {
    png(filename, width = width, height = height, units = "in", res = dpi)
  }
  print(plot_obj)
  if (header_style == "full") {
    grid.lines(
      x = unit(c(0.022, 0.978), "npc"),
      y = unit(c(0.982, 0.982), "npc"),
      gp = gpar(col = econ_palette[["red"]], lwd = 2)
    )
    grid.rect(
      x = unit(0.022, "npc"),
      y = unit(0.982, "npc"),
      width = unit(0.055, "npc"),
      height = unit(0.022, "npc"),
      just = c("left", "top"),
      gp = gpar(fill = econ_palette[["red"]], col = NA)
    )
  } else {
    grid.rect(
      x = unit(0.022, "npc"),
      y = unit(0.982, "npc"),
      width = unit(0.06, "npc"),
      height = unit(0.012, "npc"),
      just = c("left", "top"),
      gp = gpar(fill = econ_palette[["red"]], col = NA)
    )
  }
  dev.off()
}
