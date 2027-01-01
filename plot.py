"""Recreate the README figure with Python and Matplotlib."""

from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

root = Path(__file__).resolve().parent
blue, orange = "#2466a8", "#d45b16"
plt.rcParams.update(
    {
        "font.size": 11,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.edgecolor": "#8996a0",
        "axes.titlepad": 13,
        "axes.titleweight": "semibold",
        "axes.axisbelow": True,
        "grid.color": "#dbe2ea",
        "axes.labelpad": 8,
    }
)

data = np.genfromtxt(root / "example.txt", delimiter=",", names=True)
fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4), layout="constrained")
for ax in (a, b):
    ax.grid()
a.plot(data["x"], data["y"], ls=":", color="#799aba")
a.scatter(data["x"], data["y"], s=52, color=blue, zorder=3)
for f, x, y in zip(data["frame"], data["x"], data["y"]):
    a.annotate(
        f"Frame {int(f)}",
        (x, y),
        xytext=(7, 5),
        textcoords="offset points",
        fontsize=10,
    )
a.set(
    xlim=(18, 37),
    ylim=(35, 17),
    xlabel="Horizontal position (px)",
    ylabel="Vertical position (px)",
    title="Example track in image coordinates",
)
b.bar(
    ["0 to 1", "1 to 3", "3 to 4"],
    data["pixels_per_second"][1:],
    color=blue,
    width=0.55,
)
b.set(
    ylabel="Speed (px/s)",
    xlabel="Frame interval",
    title="Apparent motion at 30 frames/s",
    ylim=(0, 180),
)
b.bar_label(b.containers[0], padding=4)

fig.savefig(root / "preview.jpg", dpi=180, pil_kwargs={"quality": 95, "subsampling": 0})
