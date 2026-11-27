"""
Generate Publication-Quality Agent Latency Chart (Without Cache)
AcquiSense Multi-Agent Due Diligence Platform

Creates a clean white-background horizontal bar chart with framework color-coding,
error bars (+/- 1 SD), and exact millisecond value annotations.
"""

import os
import matplotlib.pyplot as plt
import numpy as np

# Empirical benchmark data (n = 12 fresh un-cached runs)
agents = [
    "Legal (ADK)",
    "Technology (CrewAI)",
    "Cyber (CrewAI)",
    "HR (CrewAI)",
    "ESG (CrewAI)",
    "Financial (ADK)",
    "Synthesizer (ADK)",
]

# Invert order so Legal is at the top, matching the reference image layout
agents_display = agents[::-1]

means = [64.68, 36.56, 78.20, 41.41, 53.76, 109.49, 128.73][::-1]
stds = [17.15, 22.67, 17.69, 15.55, 18.41, 19.04, 10.41][::-1]

# Framework-specific color palette matching the reference image
# ADK agents: Steel Blue (#6E8FB8)
# CrewAI agents: Teal / Sea Green (#2E9B96)
# Synthesizer: Warm Amber / Gold (#E8A748)
colors = []
for name in agents_display:
    if "Synthesizer" in name:
        colors.append("#E8A748")  # Gold / Amber
    elif "CrewAI" in name:
        colors.append("#2E9B96")  # Teal / Sea Green
    else:
        colors.append("#6E8FB8")  # Steel Blue (ADK)

fig, ax = plt.subplots(figsize=(8.5, 4.5), dpi=300)
fig.patch.set_facecolor("white")
ax.set_facecolor("white")

y_pos = np.arange(len(agents_display))
bar_height = 0.65

# Plot horizontal bars with error bars
bars = ax.barh(
    y_pos,
    means,
    xerr=stds,
    height=bar_height,
    color=colors,
    edgecolor="none",
    capsize=4.5,
    error_kw={"elinewidth": 1.2, "ecolor": "black", "capthick": 1.2},
    zorder=3,
)

# Text labels next to each error bar
for idx, (mean, std) in enumerate(zip(means, stds)):
    ax.text(
        mean + std + 3.0,
        y_pos[idx],
        f"{mean:.1f} ms",
        va="center",
        ha="left",
        fontsize=9,
        fontweight="normal",
        color="#1E293B",
    )

# Formatting axes
ax.set_yticks(y_pos)
ax.set_yticklabels(agents_display, fontsize=9.5, color="#0F172A")
ax.set_xlabel(
    "Mean agent time per run, ms (± 1 SD, n = 12 fresh un-cached runs)",
    fontsize=9.5,
    fontweight="normal",
    color="#0F172A",
    labelpad=8,
)

# Title at top-left matching the exact reference style
ax.set_title(
    "Response time of each agent (un-cached / fresh mode)",
    loc="left",
    fontsize=10.5,
    fontweight="normal",
    color="#1E3A5F",
    pad=14,
)

# Set X-axis limits to accommodate text labels cleanly
ax.set_xlim(0, max(m + s for m, s in zip(means, stds)) + 22)

# Spines styling
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_color("#1E293B")
ax.spines["left"].set_linewidth(1.0)
ax.spines["bottom"].set_color("#1E293B")
ax.spines["bottom"].set_linewidth(1.0)

# Subtle vertical grid lines
ax.xaxis.grid(True, linestyle="-", alpha=0.35, color="#CBD5E1", zorder=0)
ax.yaxis.grid(False)

# Tick marks styling
ax.tick_params(axis="y", which="both", left=True, color="#1E293B", length=4)
ax.tick_params(axis="x", which="both", bottom=True, color="#1E293B", length=4, labelsize=9)

plt.tight_layout()

# Save paths
project_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
reports_dir = os.path.join(project_dir, "reports")
os.makedirs(reports_dir, exist_ok=True)
png_path = os.path.join(reports_dir, "agent_latency_without_cache.png")
plt.savefig(png_path, dpi=300, facecolor="white", bbox_inches="tight")
print(f"[+] Saved project chart to: {png_path}")

artifact_dir = r"C:\Users\SAMRADH SAHNI\.gemini\antigravity\brain\ef24de8e-bb4c-4305-926d-c5274196d0bf"
os.makedirs(artifact_dir, exist_ok=True)
artifact_png = os.path.join(artifact_dir, "agent_latency_without_cache.png")
plt.savefig(artifact_png, dpi=300, facecolor="white", bbox_inches="tight")
print(f"[+] Saved artifact chart to: {artifact_png}")

plt.close()
