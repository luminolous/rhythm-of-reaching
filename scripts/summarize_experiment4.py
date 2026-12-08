"""Experiment 4 summary (RQ4, label efficiency; design.md "Experiment 4", SSL-24, SSL-27, SSL-33, SSL-34). ANALYSIS ONLY.

Runs: fine-tune, hybrid input, proposed head; encoders scratch (random init, ``random0``) and lejepa_guided; decoder
seeds 1-3. Label fractions 5 / 10 / 25 / 50 % are ``exp4`` runs (``scripts/run_experiment4.py``); 100 % reuses the
Experiment 1 runs ``exp1__proposed_hybrid_finetune_{random0,lejepa_guided}`` (same resolved config apart from the name,
whole-stream / model saving, occlusion and ``templates.pooled: false``, which is the default). Those runs predate SSL-27,
so their ``residual_r_matched`` comes from the newest ``output/proposed-model/rescoring/matched/<run-id>/scores.csv``
(``scripts/rescore_matched.py``); their r is checked against it.

At fraction f every label-derived part of a fold uses the subset (SSL-34), so template_cue and the head floor (cue_phi)
are reported per fraction. They do not depend on the encoder; the script checks that both encoders give the same floors.
The floors' residual_r_matched is 0 by construction.

Tables:
- Per fraction and encoder: mean +- SD over the 10 test subjects (seeds averaged per subject first) of r, R2, NRMSE,
  residual_r_matched (main trial-specific metric, SSL-27) and residual_r_specific; template_cue and head floor rows of
  the same fraction; mean training lifts per fold.
- Primary readout (design.md RQ4): Delta(lejepa_guided - scratch) per fraction, Wilcoxon over subjects, n+.
- Each encoder minus template_cue and minus the head floor of the same fraction (residual_r_specific not compared).
Figure: score vs label fraction per encoder (mean +- SD over subjects) for r and residual_r_matched; dashed lines are
the 100 % template_cue and head floor (SSL-34), the grey line is template_cue at each fraction.

Writes to a new output/proposed-model/summary/experiment4/<run-id>/: per_subject.csv, table.csv, delta.csv,
vs_floors.csv, score_vs_fraction.png, score_vs_fraction.pdf, summary.md, metrics.json.

Usage (from repo root):
    .venv\\Scripts\\python scripts\\summarize_experiment4.py
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from scipy.stats import wilcoxon  # noqa: E402

from eegtraj.utils.run import setup_run  # noqa: E402

DECODER = Path("output/proposed-model/decoder")
RESCORED = Path("output/proposed-model/rescoring/matched")
OUT = Path("output/proposed-model/summary/experiment4")
ENCODERS = {"random0": "scratch", "lejepa_guided": "lejepa_guided"}
PRETRAINED, SCRATCH = "lejepa_guided", "scratch"
FRACTIONS = (5, 10, 25, 50, 100)
METRICS = ("r", "r2", "nrmse", "residual_r_matched", "residual_r_specific")
FLOOR_METRICS = ("r", "r2", "nrmse", "residual_r_matched")  # rrs is not compared with rigid floors (SSL-27)
FLOORS = {"template_cue": "floor_template_cue", "head floor (cue_phi)": "floor_cue_phi"}
# Light-mode categorical slots 1-2 of the dataviz reference palette (validated: CVD dE 26.6, normal dE 35.2).
COLORS = {SCRATCH: "#f47230", PRETRAINED: "#257de0"}
MARKERS = {SCRATCH: "s", PRETRAINED: "o"}
TEXT, TEXT2 = "#191919", "#666666"
LIMITATIONS = [
    "Two encoders only (scratch, lejepa_guided), hybrid input, fine-tune, proposed head (SSL-33).",
    "One label subset per fraction (fixed permutation, seed 0; nested and stratified by weight condition, SSL-34); "
    "decoder seeds cover decoder variation only, not subset variation.",
    "Inner-validation subjects keep all their lifts, so early stopping and learning-rate selection use full labels at "
    "every fraction.",
    "The 100 % point reuses Experiment 1 runs; their residual_r_matched is rescored from saved predictions "
    "(scripts/rescore_matched.py).",
    "One pretraining run of lejepa_guided; pretraining includes the unlabelled WAY-EEG-GAL recordings of every subject "
    "(design.md D1).",
    "EEG statistics per subject from its own unlabelled recording (transductive, D9).",
]


def matched_scores() -> pd.DataFrame:
    tables = sorted(RESCORED.glob("2*/scores.csv"))
    if not tables:
        raise SystemExit(f"no rescored matched scores under {RESCORED}; run scripts/rescore_matched.py")
    t = pd.read_csv(tables[-1])
    t.attrs["source"] = tables[-1].as_posix()
    return t


def run_dirs(name: str, enc: str) -> list[tuple[Path, int]]:
    """(run, fraction %) for finished, non-smoke runs."""
    out = []
    for p in sorted((DECODER / f"{name}__proposed_hybrid_finetune_{enc}").glob("*/metrics.json")):
        run = p.parent
        if run.name.endswith("_smoke"):
            continue
        m = re.search(r"_frac(\d{3})$", run.name)
        frac = int(m.group(1)) if m else 100
        if (name == "exp4") != bool(m):
            continue
        out.append((run, frac))
    return out


def collect() -> tuple[pd.DataFrame, list[dict], str]:
    matched = matched_scores()
    rows, run_rows = [], []
    for enc, label in ENCODERS.items():
        for name in ("exp4", "exp1"):
            for run, frac in run_dirs(name, enc):
                m = json.loads((run / "metrics.json").read_text(encoding="utf-8"))
                seed = int(m["decoder_seed"])
                lifts = [f.get("train_lifts") for f in m["per_fold"]]
                run_rows.append({"encoder": label, "fraction": frac, "seed": seed, "run": run.as_posix(),
                                 "train_lifts_mean": float(np.mean(lifts)) if all(lifts) else np.nan,
                                 "wall_min": m["wall_seconds"] / 60})
                for s, sc in m["per_subject"].items():
                    row = {"encoder": label, "fraction": frac, "seed": seed, "subject": s, "run": run.as_posix(),
                           **{k: sc.get(k, np.nan) for k in METRICS}}
                    if "residual_r_matched" not in sc:
                        hit = matched[(matched.run == run.as_posix()) & (matched.subject == s)]
                        if len(hit) != 1:
                            raise SystemExit(f"no rescored residual_r_matched for {run} {s}")
                        if abs(float(hit.r.iloc[0]) - sc["r"]) > 1e-6:
                            raise SystemExit(f"rescored r differs from metrics.json for {run} {s}")
                        row["residual_r_matched"] = float(hit.residual_r_matched.iloc[0])
                    for flabel, key in FLOORS.items():
                        for k in METRICS[:3]:
                            row[f"{flabel}|{k}"] = m[key][s][k]
                        row[f"{flabel}|residual_r_matched"] = 0.0
                    rows.append(row)
    if not rows:
        raise SystemExit(f"no finished Experiment 4 runs under {DECODER}")
    return pd.DataFrame(rows), run_rows, matched.attrs["source"]


def check_floors(ps: pd.DataFrame) -> float:
    """Largest |difference| of the floors between encoders at the same fraction, subject and seed (should be 0)."""
    cols = [c for c in ps.columns if "|" in c]
    a = ps[ps.encoder == SCRATCH].set_index(["fraction", "seed", "subject"])[cols]
    b = ps[ps.encoder == PRETRAINED].set_index(["fraction", "seed", "subject"])[cols]
    common = a.index.intersection(b.index)
    return float((a.loc[common] - b.loc[common]).abs().to_numpy().max()) if len(common) else np.nan


def subject_means(ps: pd.DataFrame, enc: str, frac: int) -> pd.DataFrame:
    return ps[(ps.encoder == enc) & (ps.fraction == frac)].groupby("subject").mean(numeric_only=True)


def paired(a: pd.Series, b: pd.Series) -> dict:
    """a - b over subjects (aligned by index)."""
    d = (a - b).dropna()
    p = float(wilcoxon(d).pvalue) if len(d) >= 5 and (d != 0).any() else np.nan
    return {"mean_diff": float(d.mean()), "sd_diff": float(d.std(ddof=1)) if len(d) > 1 else np.nan,
            "n_subjects": int(len(d)), "n_pos": int((d > 0).sum()), "p_wilcoxon": p}


def tables(ps: pd.DataFrame, run_rows: list[dict]) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    rr = pd.DataFrame(run_rows)
    rows, delta, vs = [], [], []
    for frac in FRACTIONS:
        sms = {e: subject_means(ps, e, frac) for e in (SCRATCH, PRETRAINED)}
        sms = {e: sm for e, sm in sms.items() if len(sm)}
        if not sms:
            continue
        ref = next(iter(sms.values()))
        for flabel in FLOORS:
            rows.append({"fraction": frac, "model": flabel, "seeds": "-", "n_subjects": len(ref),
                         "train_lifts_mean": np.nan,
                         **{f"{k}_mean": ref[f"{flabel}|{k}"].mean() for k in FLOOR_METRICS},
                         **{f"{k}_sd": ref[f"{flabel}|{k}"].std(ddof=1) for k in FLOOR_METRICS}})
        for e, sm in sms.items():
            sel = rr[(rr.encoder == e) & (rr.fraction == frac)]
            rows.append({"fraction": frac, "model": e, "seeds": " ".join(map(str, sorted(sel.seed))),
                         "n_subjects": len(sm), "train_lifts_mean": sel.train_lifts_mean.mean(),
                         **{f"{k}_mean": sm[k].mean() for k in METRICS},
                         **{f"{k}_sd": sm[k].std(ddof=1) for k in METRICS}})
            for flabel in FLOORS:
                for k in FLOOR_METRICS:
                    vs.append({"fraction": frac, "encoder": e, "floor": flabel, "metric": k,
                               **paired(sm[k], sm[f"{flabel}|{k}"])})
        if len(sms) == 2:
            for k in METRICS:
                delta.append({"fraction": frac, "metric": k, **paired(sms[PRETRAINED][k], sms[SCRATCH][k])})
    return pd.DataFrame(rows), pd.DataFrame(delta), pd.DataFrame(vs)


def figure(table: pd.DataFrame, path: Path) -> None:
    panels = (("r", "r (per trial, per axis)"), ("residual_r_matched", "residual_r_matched"))
    fig, axes = plt.subplots(1, 2, figsize=(9.0, 3.6), constrained_layout=True)
    fracs = [f for f in FRACTIONS if (table.fraction == f).any()]
    xpos = {f: i for i, f in enumerate(fracs)}
    full = table[table.fraction == 100]
    for ax, (k, title) in zip(axes, panels):
        for flabel, ls in (("template_cue", "--"), ("head floor (cue_phi)", ":")):
            row = full[full.model == flabel]
            if len(row) and k == "r":
                ax.axhline(float(row[f"{k}_mean"].iloc[0]), color=TEXT2, ls=ls, lw=1.2,
                           label=f"{flabel} (100 %)")
        if k == "r":
            cue = table[table.model == "template_cue"].sort_values("fraction")
            ax.plot([xpos[f] for f in cue.fraction], cue[f"{k}_mean"], color="#b0b0b0", lw=1.5, marker="d",
                    ms=6, label="template_cue (same fraction)", zorder=2)
        else:
            ax.axhline(0.0, color=TEXT2, ls="--", lw=1.2, label="floors (0 by construction)")
        ends = {}
        for i, e in enumerate((SCRATCH, PRETRAINED)):
            d = table[table.model == e].sort_values("fraction")
            if not len(d):
                continue
            x = np.array([xpos[f] for f in d.fraction]) + (i - 0.5) * 0.08
            ax.errorbar(x, d[f"{k}_mean"], yerr=d[f"{k}_sd"], color=COLORS[e], marker=MARKERS[e], ms=8, lw=2,
                        capsize=3, elinewidth=1.0, label=e, zorder=3,
                        markeredgecolor="white", markeredgewidth=1.5)
            ends[e] = (x[-1], float(d[f"{k}_mean"].iloc[-1]))
        top = max(ends, key=lambda e: ends[e][1]) if ends else None
        for e, (x_end, y_end) in ends.items():  # direct labels: the higher end point is labelled above
            ax.annotate(e, (x_end, y_end), xytext=(9, 5 if e == top else -11), textcoords="offset points",
                        fontsize=8, color=TEXT)
        ax.set_xticks(range(len(fracs)), [f"{f} %" for f in fracs])
        ax.set_xlim(-0.3, len(fracs) - 0.1)
        ax.set_xlabel("labelled training lifts per subject", color=TEXT)
        ax.set_title(title, color=TEXT, fontsize=10, loc="left")
        ax.grid(axis="y", color="#e6e6e6", lw=0.8)
        ax.set_axisbelow(True)
        for side in ("top", "right"):
            ax.spines[side].set_visible(False)
        for side in ("left", "bottom"):
            ax.spines[side].set_color("#bbbbbb")
        ax.tick_params(colors=TEXT2, labelsize=8)
    axes[0].legend(fontsize=7, frameon=False, loc="lower right")
    axes[1].legend(fontsize=7, frameon=False, loc="upper left")
    fig.suptitle("Experiment 4: score vs label fraction (mean ± SD over 10 test subjects)", fontsize=10, color=TEXT,
                 x=0.01, ha="left")
    fig.savefig(path.with_suffix(".png"), dpi=200, facecolor="white")
    fig.savefig(path.with_suffix(".pdf"), facecolor="white")
    plt.close(fig)


def fmt(v, nd=3):
    return "–" if v is None or (isinstance(v, float) and not np.isfinite(v)) else f"{v:.{nd}f}"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.parse_args()
    ps, run_rows, matched_source = collect()
    floor_diff = check_floors(ps)
    run_dir = setup_run(OUT, {"script": "summarize_experiment4", "matched_scores": matched_source,
                              "runs": [r["run"] for r in run_rows]})
    ps.to_csv(run_dir / "per_subject.csv", index=False)
    table, delta, vs = tables(ps, run_rows)
    table.to_csv(run_dir / "table.csv", index=False)
    delta.to_csv(run_dir / "delta.csv", index=False)
    vs.to_csv(run_dir / "vs_floors.csv", index=False)
    figure(table, run_dir / "score_vs_fraction")

    counts = pd.DataFrame(run_rows).groupby(["encoder", "fraction"]).seed.nunique().unstack("fraction")
    md = ["# Experiment 4: label efficiency (RQ4)", "",
          "Fine-tune, hybrid input, proposed head, LOSO over the 10 main subjects. Fraction = share of each training "
          "subject's lifts (nested, stratified by weight condition, same subsets for both encoders, SSL-34); every "
          "label-derived part of a fold uses the subset, so template_cue and the head floor are given per fraction. "
          "100 % = Experiment 1 runs. Per-subject values are averaged over decoder seeds first; mean ± SD over "
          "subjects. `residual_r_matched` is the main trial-specific metric (SSL-27).", "",
          f"Seeds per cell:\n\n{counts.to_markdown()}", "",
          f"Floor check: largest |floor difference| between encoders at the same fraction, seed and subject = "
          f"{floor_diff:.2e}. 100 % residual_r_matched from `{matched_source}`.", "",
          "## Table per fraction", "",
          "| fraction | model | seeds | train lifts / fold | r | R² | NRMSE | residual_r_matched | residual_r_specific |",
          "|---|---|---|---|---|---|---|---|---|"]
    for _, r in table.iterrows():
        cell = lambda k: (f"{fmt(r.get(f'{k}_mean'))} ± {fmt(r.get(f'{k}_sd'))}"
                          if np.isfinite(r.get(f"{k}_mean", np.nan)) else "–")
        lifts = "all" if r.fraction == 100 and r.model in ENCODERS.values() else fmt(r.train_lifts_mean, 0)
        md.append(f"| {r.fraction} % | {r.model} | {r.seeds} | {lifts} | {cell('r')} | {cell('r2')} | "
                  f"{cell('nrmse')} | {cell('residual_r_matched')} | {cell('residual_r_specific')} |")
    md += ["", "## Primary readout: Δ(lejepa_guided − scratch) (Wilcoxon over subjects)", "",
           "| fraction | metric | mean diff ± SD | n+ / n | p |", "|---|---|---|---|---|"]
    for _, d in delta.iterrows():
        md.append(f"| {d.fraction} % | {d.metric} | {d.mean_diff:+.4f} ± {fmt(d.sd_diff, 4)} | "
                  f"{d.n_pos} / {d.n_subjects} | {fmt(d.p_wilcoxon, 4)} |")
    md += ["", "## Encoder minus the floors of the same fraction (Wilcoxon over subjects)", "",
           "| fraction | encoder | floor | metric | mean diff | n+ / n | p |", "|---|---|---|---|---|---|---|"]
    for _, v in vs.iterrows():
        md.append(f"| {v.fraction} % | {v.encoder} | {v.floor} | {v.metric} | {v.mean_diff:+.4f} | "
                  f"{v.n_pos} / {v.n_subjects} | {fmt(v.p_wilcoxon, 4)} |")
    md += ["", "## Figure", "", "![score vs label fraction](score_vs_fraction.png)", "",
           "Dashed / dotted lines: template_cue / head floor at 100 %; grey line: template_cue at each fraction "
           "(the floors use the same label subset). Error bars: SD over subjects.", "",
           "## Limitations", "", *[f"- {l}" for l in LIMITATIONS], ""]
    (run_dir / "summary.md").write_text("\n".join(md), encoding="utf-8")
    (run_dir / "metrics.json").write_text(json.dumps(
        {"table": table.to_dict(orient="records"), "delta": delta.to_dict(orient="records"),
         "vs_floors": vs.to_dict(orient="records"), "floor_check_max_abs_diff": floor_diff,
         "matched_scores": matched_source, "runs": run_rows, "limitations": LIMITATIONS},
        indent=2, default=float) + "\n", encoding="utf-8")
    print(f"Summary: {run_dir / 'summary.md'}")


if __name__ == "__main__":
    main()
