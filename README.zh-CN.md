# 《经济学人》风格图表技能套件（`economist-chart-style-en`）

[English](./README.md) | **简体中文**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](./scripts/economist_theme.py)
[![R 4.0+ / ggplot2](https://img.shields.io/badge/R-4.0%2B%20%7C%20ggplot2-276DC3.svg)](./scripts/economist_theme.R)

这是一个开源的 **Agent Skill** 与可复用 **Python（`matplotlib`）/ R（`ggplot2`）** 制图工具库，参考《经济学人》（*The Economist*）2018–2026 年现代视觉新闻体系，用于设计、编写并质检达到杂志发表水准的统计图表与学术/政策插图。

> **免责声明**：本项目为独立的非官方开源项目，仅用于数据可视化学习与科研/报告制图。本项目与 *The Economist* Group 没有任何隶属、背书或赞助关系；仓库中**不包含**任何专有字体（如 *Econ Sans*）或受版权保护的杂志原图，所有展示图均使用系统开放字体及公开/模拟数据生成。

---

## 成品效果展示

以下示范图由本仓库自带的 [`economist_theme.py`](./scripts/economist_theme.py)（见 [`examples/example_line_tfr.py`](./examples/example_line_tfr.py)）基于真实公开数据生成，并通过了 [15 项图表质检清单](./references/critique-checklist.md) 的目视核验：

![东亚三国 2000–2025 年总和生育率](./assets/showcase_tfr_line.png)

---

## 核心特色（区别于过时的“蓝底复古模板”）

基于对 2018–2026 年大量真实发表图表与现代无障碍色彩标准的系统拆解，避免沿用 2018 年前的旧版蓝灰底框套路：

- **现代双画布体系**：默认使用干净纯白底（`#FFFFFF`），同时内置杂志特稿常用的暖纸白底（`#F5F4EE`）；顶部配经济学人红（`#E3120B`）全宽细线与左上角垂挂红 Tag（亦支持极简短红条变体）。
- **分图型网格语法**：折线图/竖柱图仅保留浅灰水平网格线；排序水平条形图仅保留浅灰垂直网格线与顶部数值 X 轴；散点图保留极细横纵双网格线并给散点加白色外描边。
- **右侧“线上 Y 轴”与零旋转原则**：Y 轴数字右置并直接悬浮在对应水平网格线上方，**绝不出现竖排旋转 90° 的 Y 轴标题**。
- **色盲安全的聚焦-背景层级**：陪衬序列压入浅蓝灰（`#CFE0E8`），核心焦点使用高对比红/蓝/青组合（严禁红绿直接对比），并强化纯黑零线与关键阈值线。
- **内置 15 项强制目视质检关口**：在代码跑通之后强制审图，杜绝截断柱状图基线、随意双 Y 轴及文字遮挡重叠。

---

## 安装方式

### 通过 Skills CLI 一键安装（支持 Antigravity、Claude Code、Codex、Cursor 等）

```bash
npx skills add Kishtonzhang/economist-chart-style
```

### 手动克隆安装

将仓库克隆到对应 Agent 的全局或项目技能目录即可自动发现：

```bash
# 全局生效（推荐）
git clone https://github.com/Kishtonzhang/economist-chart-style.git ~/.agents/skills/economist-chart-style-en

# 或仅在当前项目生效
git clone https://github.com/Kishtonzhang/economist-chart-style.git .agents/skills/economist-chart-style-en
```

安装完成后，在对话中直接用自然语言调用即可，例如：
> 「请用经济学人风格画出 2000–2025 年中日韩总和生育率折线图，背景使用暖白色。」

---

## 快速上手（Python / R 独立调用）

### Python（`matplotlib`）

```python
import sys
sys.path.insert(0, "scripts")
import economist_theme as et

fig, ax = et.create_economist_figure(figsize=(10, 6), canvas="paper")
ax.plot(
    [2000, 2005, 2010, 2015, 2020, 2025],
    [1.63, 1.62, 1.69, 1.67, 1.24, 0.98],
    color=et.PALETTE["red"],
    linewidth=2.5,
)
ax.set_xticks([2000, 2005, 2010, 2015, 2020, 2025])
ax.set_xticklabels(et.format_economist_years([2000, 2005, 2010, 2015, 2020, 2025]))
et.style_right_y_above_grid(
    fig, ax, yticks=[0, 0.5, 1.0, 1.5, 2.0], zero_line=True, grid_color=et.PALETTE["paper_grid"]
)
et.apply_economist_frame(
    fig, ax,
    title="Fertility has fallen sharply since 2017",
    subtitle="Total fertility rate, births per woman",
    source="Source: World Bank WDI",
)
fig.savefig("chart.png", dpi=300)
```

### R（`ggplot2`）

```r
source("scripts/economist_theme.R")

p <- ggplot(df, aes(x = year, y = value, color = group)) +
  geom_line(linewidth = 1.1) +
  scale_y_continuous(position = "right") +
  scale_x_continuous(labels = format_economist_years_r) +
  labs(title = "Headline takeaway", subtitle = "Metric, units", caption = "Source: ...") +
  theme_economist_modern(canvas = "paper", grid_dir = "y")

save_economist_plot(p, "chart.png", width = 9.5, height = 5.8, dpi = 300)
```

---

## 仓库目录结构

```text
economist-chart-style/
├── SKILL.md                        # 核心 Agent Skill 指令（YAML frontmatter + 6 步工作流）
├── references/
│   ├── design-grammar.md           # 色彩 Token、字体层级、坐标轴/网格与微排版细则
│   ├── chart-type-recipes.md       # 8 大经典图型配菜表
│   └── critique-checklist.md       # 15 项编辑叙事与图形诚实性质检清单
├── scripts/
│   ├── economist_theme.py          # 可复用 Matplotlib 主题库
│   └── economist_theme.R           # 可复用 ggplot2 主题库（已在 R 4.4 / ggplot2 4.0 实测）
├── examples/                       # 可一键运行的 Python / R 示例脚本与公开 CSV 数据
├── assets/                         # 300 DPI 成品展示图
├── tests/                          # Python + R 自动化单元测试与冒烟测试
├── LICENSE                         # MIT 开源协议
├── README.md                       # 英文说明文档
└── README.zh-CN.md                 # 中文说明文档（本文档）
```

---

## 运行测试与示例

```bash
python3 tests/test_theme.py
python3 examples/example_line_tfr.py
Rscript examples/example_line_tfr.R
```

---

## 开源协议

采用 MIT License，详见 [LICENSE](./LICENSE)。
