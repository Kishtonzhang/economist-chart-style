"""
Automated unit & smoke test suite for economist_theme.py and economist_theme.R.
Run from repo root: python3 tests/test_theme.py
"""

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))
import economist_theme as et  # noqa: E402


class TestEconomistTheme(unittest.TestCase):
    def test_format_economist_years(self):
        self.assertEqual(
            et.format_economist_years([1980, 1990, 2000, 2010, 2020, 2025]),
            ["1980", "90", "2000", "10", "20", "25"],
        )
        self.assertEqual(
            et.format_economist_years([2014, 2016, 2018, 2020]),
            ["2014", "16", "18", "20"],
        )

    def test_palette_tokens_are_valid_hex(self):
        for name, hex_code in et.PALETTE.items():
            self.assertRegex(hex_code, r"^#[0-9A-Fa-f]{6}$", f"Invalid hex for {name}")
        for fill, text_col in et.SEQUENTIAL_DARK_RED:
            self.assertRegex(fill, r"^#[0-9A-Fa-f]{6}$")
            self.assertIn(text_col, ("#FFFFFF", "#121212"))

    def test_line_chart_full_header_and_recession_band(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "line.png"
            fig, ax = et.create_economist_figure(canvas="paper")
            et.add_recession_band(ax, 2008, 2009, label="GFC")
            ax.plot([2005, 2010, 2015, 2020], [-1.0, 0.5, 1.5, 2.0], color=et.PALETTE["red"])
            et.style_right_y_above_grid(fig, ax, yticks=[-1, 0, 1, 2], zero_line=True)
            et.apply_economist_frame(fig, ax, "Title", "Subtitle", "Source: Test", footnote="*Note", header_style="full")
            fig.savefig(out, dpi=150)
            plt.close(fig)
            self.assertTrue(out.exists() and out.stat().st_size > 10_000)

    def test_horizontal_bar_and_short_header(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "hbar.png"
            fig, ax = et.create_economist_figure(canvas="white")
            ax.barh([0, 1, 2], [1.2, 2.5, 4.1], color=et.PALETTE["blue"])
            et.style_horizontal_bar_axes(ax, x_on_top=True)
            et.apply_economist_frame(fig, ax, "Bar title", "Subtitle", "Source: Test", header_style="short")
            fig.savefig(out, dpi=150)
            plt.close(fig)
            self.assertTrue(out.exists() and out.stat().st_size > 10_000)

    def test_scatter_with_outlier_ring(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "scatter.png"
            fig, ax = et.create_economist_figure(canvas="paper")
            ax.scatter([1, 2, 3], [10, 20, 30], color=et.PALETTE["navy"])
            et.highlight_outlier_ring(ax, 4.0, 50.0)
            et.style_scatter_axes(fig, ax, y_header_top_right="Units per 100k")
            et.apply_economist_frame(fig, ax, "Scatter title", "Subtitle", "Source: Test")
            fig.savefig(out, dpi=150)
            plt.close(fig)
            self.assertTrue(out.exists() and out.stat().st_size > 10_000)

    def test_r_example_if_rscript_available(self):
        if not shutil.which("Rscript"):
            self.skipTest("Rscript not installed")
        proc = subprocess.run(
            ["Rscript", "examples/example_line_tfr.R"],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stderr)
        out = REPO_ROOT / "tests" / "out" / "r_tfr_line.png"
        self.assertTrue(out.exists() and out.stat().st_size > 20_000)


if __name__ == "__main__":
    unittest.main(verbosity=2)
