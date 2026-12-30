"""Retrospective Bosh measurements. Run with PYTHONPATH=src from repository root."""

from itertools import product
import numpy as np

from readingthecourt.geometry import distance, gap_contributions


def endpoint_changes(gaps, start, end, radius):
    """Rows are time, columns are fixed defenders. Last column is nearest change."""
    gaps = np.asarray(gaps, float)
    if (
        radius < 0
        or start < radius
        or end + radius >= len(gaps)
        or end - start <= 2 * radius
    ):
        raise ValueError("Endpoint neighborhoods must fit and remain in time order")
    values = np.column_stack((gaps, gaps.min(axis=1)))
    shifts = range(-radius, radius + 1)
    return np.array(
        [values[end + b] - values[start + a] for a, b in product(shifts, repeat=2)]
    )


def plot(rows, gaps, defenders, a, b):
    """Show the full approach and the timing grid using observed data."""
    import matplotlib.pyplot as plt
    from matplotlib.colors import TwoSlopeNorm
    from pathlib import Path

    t = np.array([(r[0] - rows[a][0]) / 1000 for r in rows])
    use = (t >= -0.245) & (t <= 1.45)
    fig, (left, right) = plt.subplots(
        1, 2, figsize=(12, 5.4), gridspec_kw={"width_ratios": [1.65, 1]}
    )
    fig.subplots_adjust(top=0.71, bottom=0.25, left=0.075, right=0.965, wspace=0.37)
    fig.text(
        0.05,
        0.90,
        "Bosh gained space as Nowitzki closed in",
        weight="bold",
        size=20,
        color="#142d40",
    )
    fig.text(
        0.05,
        0.835,
        "Dallas at Miami   /   Q2   /   Estimated pass from 1:14.17 to 1:13.58   /   0.60 seconds of tracking time",
        color="#466073",
    )
    left.axvspan(0, t[b], color="#edf2f5", zorder=-1)
    for player, color, name in [
        (2585, "#127b76", "Pachulia"),
        (1717, "#b65322", "Nowitzki"),
    ]:
        left.plot(
            t[use], gaps[use, defenders.index(player)], label=name, color=color, lw=3.5
        )
    left.plot(
        t[use],
        gaps[use].min(axis=1),
        color="#172c43",
        ls="--",
        lw=1.4,
        label="Nearest of five",
    )
    left.set(
        xlabel="Seconds from estimated pass start",
        ylabel="Horizontal gap to Bosh (ft)",
        xticks=[-0.2, 0, 0.2, 0.4, 0.6, 0.8, 1, 1.2, 1.4],
    )
    left.spines[["top", "right"]].set_visible(False)
    left.grid(axis="y", alpha=0.22)
    left.legend(frameon=False, ncol=3, fontsize=9, loc="lower left")
    left.annotate(
        "Nearest changes",
        xy=(0.40, 17.03),
        xytext=(0.12, 11.5),
        arrowprops={"arrowstyle": "->"},
        fontsize=9,
    )
    left.set_title("Two defenders, one minimum", loc="left", weight="bold", pad=12)
    grid = endpoint_changes(gaps, a, b, 2)[:, -1].reshape(5, 5)
    right.imshow(grid, cmap="BrBG", norm=TwoSlopeNorm(vmin=-0.45, vcenter=0, vmax=2.3))
    for (i, j), v in np.ndenumerate(grid):
        right.text(
            j,
            i,
            f"{v:+.2f}",
            ha="center",
            va="center",
            color="white" if v > 1.18 else "#092f37",
            fontsize=9,
            weight="bold" if i == j == 2 else "normal",
        )
    right.add_patch(
        plt.Rectangle((1.5, 1.5), 1, 1, fill=False, lw=2, edgecolor="#172c43")
    )
    right.set(
        xticks=range(5),
        yticks=range(5),
        xticklabels=range(-2, 3),
        yticklabels=range(-2, 3),
        xlabel="Catch shift (frames)",
        ylabel="Start shift (frames)",
    )
    right.set_title("Change in nearest gap (ft)", weight="bold", fontsize=11, pad=12)
    fig.text(
        0.05,
        0.075,
        "Positive = wider gap. The outlined cell uses the pilot landmarks. Each step is about 40 ms. All 25 cells describe the same pass.",
        size=10,
        color="#466073",
    )
    fig.savefig(Path(__file__).with_name("bosh_closeout.png"), dpi=155)
    plt.close(fig)


def bosh():
    from check_pilots import interval, xy

    rows = interval("0021500491", "207", 82.5, 71.35)
    defenders = sorted(p[1] for p in rows[0][4] if p[0] == 1610612742)
    gaps = np.array(
        [[distance(xy(row, 2547), xy(row, p)) for p in defenders] for row in rows]
    )
    a, b = [
        next(i for i, r in enumerate(rows) if r[1] == clock) for clock in (74.17, 73.58)
    ]
    plot(rows, gaps, defenders, a, b)
    print("Actual elapsed ms", rows[b][0] - rows[a][0])
    for i in range(a + 1, b + 1):
        if gaps[i - 1].argmin() != gaps[i].argmin():
            print("Nearest changed between", rows[i - 1][1], rows[i][1])
    for pid in (2585, 1717):
        paths = [
            np.array([xy(row, player) for row in rows[a : b + 1]])
            for player in (2547, pid)
        ]
        r, d = gap_contributions(*paths)
        print(pid, "Bosh and opponent contributions in feet", r.sum(), d.sum())
    for h in range(4):
        changes = endpoint_changes(gaps, a, b, h)
        print("Radius", h, "wider", sum(changes[:, -1] > 0), "of", len(changes))
        for col in (defenders.index(2585), defenders.index(1717), -1):
            print(
                "nearest" if col == -1 else defenders[col],
                changes[:, col].min(),
                changes[:, col].max(),
            )


if __name__ == "__main__":
    bosh()
