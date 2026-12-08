"""Overview figure for the README: r and residual_r_matched per decoder configuration.

Reads the Experiment 1 and Experiment 3 summary runs and draws one dot (mean over the 10 test subjects,
bar = SD over subjects) per configuration, with the two rigid floors as reference lines.

Run from the repo root:
    .venv\\Scripts\\python scripts/plot_readme_overview.py
"""

from __future__ import annotations

import argparse
import json
import platform
import sys
from datetime import datetime
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
SUMMARY = ROOT / "output" / "proposed-model" / "summary"
EXP1 = SUMMARY / "experiment1" / "20261206-151620" / "configs.csv"
EXP3 = SUMMARY / "experiment3" / "20261206-152309" / "main_table.csv"

COLORS = {"floor": "#8a8a8a", "in-domain": "#257de0", "LaBraM": "#f47230"}
ENCODER_LABEL = {
    "lejepa_guided": "LeJEPA, guided",
    "lejepa_unguided": "LeJEPA, unguided",
    "jepa_guided": "JEPA, guided",
    "jepa_unguided": "JEPA, unguided",
    "mae": "MAE",
    "random0": "random init",
}


def build_rows() -> pd.DataFrame:
    exp1 = pd.read_csv(EXP1)
    exp3 = pd.read_csv(EXP3)
    rows = []

    def add(label, group, r, r_sd, m, m_sd):
        rows.append(dict(label=label, group=group, r=r, r_sd=r_sd, m=m, m_sd=m_sd))

    floor = exp3.set_index("model")
    for name, label in [("template_cue", "template_cue (no EEG)"), ("head floor (cue_phi)", "head floor (no EEG)")]:
        f = floor.loc[name]
        add(label, "floor", f.r_mean, f.r_sd, 0.0, 0.0)

    def exp1_row(branches, setting, encoder):
        sel = exp1[(exp1.branches == branches) & (exp1.setting == setting) & (exp1.encoder == encoder)]
        assert len(sel) == 1, (branches, setting, encoder)
        return sel.iloc[0]

    def add_exp1(label, group, branches, setting, encoder):
        s = exp1_row(branches, setting, encoder)
        add(label, group, s.r_mean, s.r_sd, s.residual_r_matched_mean, s.residual_r_matched_sd)

    add_exp1("ocular only", "in-domain", "ocular", "frozen", "noenc")
    for enc in ["lejepa_guided", "lejepa_unguided", "jepa_guided", "jepa_unguided", "mae", "random0"]:
        add_exp1(f"hybrid, frozen, {ENCODER_LABEL[enc]}", "in-domain", "hybrid", "frozen", enc)
    for enc in ["lejepa_guided", "lejepa_unguided", "jepa_unguided", "mae", "random0"]:
        name = "scratch" if enc == "random0" else ENCODER_LABEL[enc]
        add_exp1(f"hybrid, fine-tune, {name}", "in-domain", "hybrid", "finetune", enc)
    add_exp1("LaBraM, frozen, pretrained", "LaBraM", "hybrid", "frozen", "external-labram")
    add_exp1("LaBraM, frozen, random weights", "LaBraM", "hybrid", "frozen", "external-labram-random0")
    add_exp1("LaBraM, fine-tune, pretrained", "LaBraM", "hybrid", "finetune", "external-labram")

    d = floor.loc["direct"]
    add("direct head (no template)", "in-domain", d.r_mean, d.r_sd, d.residual_r_matched_mean,
        d.residual_r_matched_sd)
    return pd.DataFrame(rows)


def plot(df: pd.DataFrame, out: Path) -> None:
    plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})
    fig, axes = plt.subplots(1, 2, figsize=(11, 6.4), sharey=True, gridspec_kw={"wspace": 0.06})
    y = list(range(len(df)))[::-1]
    cue = df.iloc[0]
    panels = [("r", "r_sd", "r (per trial, per axis)", (0.3, 0.95)),
              ("m", "m_sd", "residual_r_matched (trial-specific part)", (-0.03, 0.25))]
    for ax, (col, sd, title, xlim) in zip(axes, panels):
        ax.grid(axis="x", color="#e4e4e4", linewidth=0.8)
        ax.set_axisbelow(True)
        ref = cue.r if col == "r" else 0.0
        ax.axvline(ref, color=COLORS["floor"], linestyle="--", linewidth=1.2, zorder=1)
        for yi, (_, row) in zip(y, df.iterrows()):
            c = COLORS[row.group]
            ax.errorbar(row[col], yi, xerr=row[sd], fmt="none", ecolor=c, elinewidth=1.6, capsize=0, zorder=2)
            ax.plot(row[col], yi, "o", color=c, markersize=7, markeredgecolor="white", markeredgewidth=1.5,
                    zorder=3)
        ax.set_xlim(*xlim)
        ax.set_title(title, loc="left", fontsize=11)
        ax.tick_params(axis="y", length=0)
    axes[0].set_yticks(y)
    axes[0].set_yticklabels(df.label)
    axes[0].annotate("template_cue", xy=(cue.r, len(df) - 0.4), xytext=(-4, 0), textcoords="offset points",
                     ha="right", va="center", fontsize=9, color="#555555")
    axes[1].annotate("floors = 0", xy=(0.0, len(df) - 0.4), xytext=(4, 0), textcoords="offset points",
                     ha="left", va="center", fontsize=9, color="#555555")
    handles = [plt.Line2D([], [], marker="o", linestyle="", color=c, markersize=7, label=g)
               for g, c in COLORS.items()]
    axes[1].legend(handles=handles, loc="upper right", frameon=False)
    fig.suptitle("Mean ± SD over 10 LOSO test subjects (WAY-EEG-GAL), phase-warp head unless named",
                 x=0.01, ha="left", fontsize=11)
    fig.subplots_adjust(left=0.25, right=0.98, top=0.88, bottom=0.07)
    for ext in ("png", "pdf"):
        fig.savefig(out / f"overview.{ext}", dpi=160)
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out-root", type=Path, default=SUMMARY / "readme")
    args = parser.parse_args()
    out = args.out_root / datetime.now().strftime("%Y%m%d-%H%M%S")
    out.mkdir(parents=True, exist_ok=False)
    df = build_rows()
    df.to_csv(out / "overview.csv", index=False)
    plot(df, out)
    (out / "config.yaml").write_text(
        f"script: scripts/plot_readme_overview.py\nexperiment1: {EXP1.relative_to(ROOT).as_posix()}\n"
        f"experiment3: {EXP3.relative_to(ROOT).as_posix()}\n", encoding="utf-8")
    (out / "env.txt").write_text(f"python {sys.version}\nplatform {platform.platform()}\n"
                                 f"matplotlib {matplotlib.__version__}\npandas {pd.__version__}\n",
                                 encoding="utf-8")
    print(json.dumps({"out": out.relative_to(ROOT).as_posix(), "rows": len(df)}))


if __name__ == "__main__":
    main()
