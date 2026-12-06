"""Prior-work numbers (contributor-jobs.md "Job 4", SSL-24 option A). No training, no data.

Every r below is copied from the paper (table or text location in ``source_location``). ``value_type``:
- ``reported``: the paper's own number (table cell or text);
- ``derived``: computed here from reported table cells (mean of the 12 per-subject columns of Jain & Kumar 2023
  Table 5, because its "Average" column equals the S12 column; selection of the best window per axis).
``r_mean`` is always derived here: the mean of the reported x, y, z values (no paper reports a mean over axes).

Comparability with this project: every paper scores from movement onset to the hand's return (ours: the scored lift
window of docs/protocol.md), uses zero-phase filters (non-causal; ours causal), normalizes the kinematics per axis to
[0, 1], and computes Pearson r over the concatenated test samples of a subject (ours: per trial, per axis, then
averaged). Within-subject rows are not comparable with our
LOSO setting at all. Experiment 3b reproduces the two inter-subject protocols on our data.

Writes the source table to docs/prior-work/prior_work.csv and prior_work.md (tracked), and the checked copy to a new
output/proposed-model/summary/prior-work/<run-id>/ (prior_work.csv, prior_work.md), which
scripts/summarize_experiment3.py reads.

Usage (from repo root):
    .venv\\Scripts\\python scripts\\write_prior_work_table.py
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd

from eegtraj.utils.run import setup_run

DOCS = Path("docs/prior-work")
OUT = Path("output/proposed-model/summary/prior-work")

JAIN = "Jain & Kumar 2023, BSPC 86:105160"
ESI = "Jain & Kumar 2025 (ESI-GAL), CBM 186:109608"
PREMOV = "Jain & Kumar 2022 (PreMovNet), IEEE Sens. Lett. 6(7)"
SOURCE = "Pancholi, Giri et al. (Source Aware DL Framework)"
CORTICAL = "Jain & Kumar 2023, EMBC (cortical source residual CNN-LSTM)"

JAIN_PRE = ("21 (F3, Fz, F4, FC5, FC1, FC2, FC6, C3, Cz, C4, CP5, CP1, CP2, CP6, P7, P3, Pz, P4, O1, Oz, O2)", "FB1 0.5-3 Hz")
ESI_CH = "18 motor-area sensors (names not stated) / 15 Mindboggle ROIs (source)"
POOLED = "Pearson r over the concatenated test samples per subject and axis; mean over subjects"
ONSET_REST = "movement onset to hand back at rest"

# Jain & Kumar 2023 Table 5, window -350 to 0 ms, per test subject S01..S12 (copied exactly), rows x, y, z.
JAIN_T5 = {
    "mLR": [[0.463, 0.143, 0.301, 0.339, 0.272, 0.258, 0.248, 0.137, 0.265, 0.134, 0.076, 0.080],
            [0.452, 0.155, 0.299, 0.363, 0.273, 0.244, 0.228, 0.136, 0.264, 0.119, 0.075, 0.079],
            [0.248, 0.160, 0.205, 0.343, 0.207, 0.177, 0.260, 0.200, 0.264, 0.167, 0.149, 0.317]],
    "MLP": [[0.686, 0.707, 0.713, 0.716, 0.775, 0.806, 0.754, 0.759, 0.765, 0.767, 0.692, 0.631],
            [0.728, 0.725, 0.729, 0.727, 0.800, 0.812, 0.765, 0.767, 0.788, 0.776, 0.710, 0.673],
            [0.611, 0.400, 0.700, 0.636, 0.591, 0.569, 0.459, 0.676, 0.497, 0.617, 0.378, 0.495]],
    "CNN-LSTM": [[0.728, 0.726, 0.737, 0.747, 0.808, 0.810, 0.787, 0.799, 0.776, 0.798, 0.712, 0.690],
                 [0.764, 0.746, 0.753, 0.753, 0.829, 0.829, 0.790, 0.805, 0.799, 0.807, 0.732, 0.728],
                 [0.565, 0.365, 0.620, 0.498, 0.487, 0.506, 0.385, 0.617, 0.434, 0.519, 0.313, 0.462]],
}
MAIN = [i for i in range(12) if i not in (2, 5)]  # S03, S06 are the screening subjects (not in the main LOSO)


def row(paper, version, model, setting, subjects, channels, band, window, lag, xyz, value_type, source, notes,
        scored=ONSET_REST, rdef=POOLED):
    x, y, z = xyz
    return {"paper": paper, "version": version, "model": model, "setting": setting, "subjects": subjects,
            "channels": channels, "band": band, "window": window, "lag": lag, "scored_part": scored,
            "r_definition": rdef, "r_x": x, "r_y": y, "r_z": z, "r_mean": round(float(np.mean(xyz)), 3),
            "value_type": value_type, "source_location": source, "notes": notes}


def rows() -> list[dict]:
    out = []
    inter_jain = "inter-subject, LOSO (train on the other 11)"
    note_avg = ("Table 5 'Average' column equals the S12 column in every row (checked on all 15 rows); the text "
                "quotes these values as the mean.")
    for model, (x, y, z) in (("CNN-LSTM", (0.690, 0.728, 0.462)), ("MLP", (0.631, 0.673, 0.495)),
                             ("mLR", (0.080, 0.079, 0.317))):
        src = "Table 5 'Average' column, -350 to 0 ms" + ("; Sec. 4.2 text" if model == "CNN-LSTM" else "")
        out.append(row(JAIN, "journal", model, inter_jain, "12 (S01-S12)", *JAIN_PRE, "350 ms", "0 ms (window ends at "
                       "the target sample)", (x, y, z), "reported", src, note_avg))
    for model, t in JAIN_T5.items():
        a = np.array(t)
        out.append(row(JAIN, "journal", model, inter_jain, "12 (S01-S12)", *JAIN_PRE, "350 ms", "0 ms",
                       tuple(np.round(a.mean(1), 3)), "derived", "Table 5, -350 to 0 ms, mean of S01-S12 columns",
                       "Mean over the 12 test-subject columns (the paper's 'Average' column is S12)."))
        out.append(row(JAIN, "journal", model, inter_jain + "; 10 main subjects scored", "10 (without S03, S06)",
                       *JAIN_PRE, "350 ms", "0 ms", tuple(np.round(a[:, MAIN].mean(1), 3)), "derived",
                       "Table 5, -350 to 0 ms, mean of the 10 main-subject columns",
                       "Same models as above (trained on 11 subjects); only the test columns of our 10 main subjects."))
    inter_esi = "inter-subject, 4-fold (9 train + validation, 3 test)"
    out.append(row(ESI, "journal", "rEEGNet (sensor domain)", inter_esi, "12", ESI_CH.split(" / ")[0], "0.1-40 Hz",
                   "400 ms (x, y), 450 ms (z)", "50 ms", (0.753, 0.756, 0.490), "reported",
                   "Table V; Sec. III-C-3 text", "Best window per axis chosen on the test results (bold entries)."))
    out.append(row(ESI, "journal", "rEEGNet (source domain, sLORETA)", inter_esi, "12", "15 Mindboggle ROIs",
                   "0.1-40 Hz", "350 ms", "50 ms", (0.684, 0.687, 0.515), "reported", "Table V; Sec. III-C-3 text",
                   "Window chosen on the test results."))
    for dom, xyz in (("sensor", (0.203, 0.203, 0.047)), ("source", (0.201, 0.204, 0.149))):
        out.append(row(ESI, "journal", f"mLR ({dom} domain)", inter_esi, "12", ESI_CH.split(" / ")[0 if dom == "sensor"
                       else 1], "0.1-40 Hz", "450 ms", "50 ms", xyz, "reported", "Table V, 450 ms column",
                       "Largest window; mLR's best x, y window."))
    intra = "within-subject (234 / 30 / 30 trials per subject)"
    out.append(row(JAIN, "journal", "CNN-LSTM", intra, "12", *JAIN_PRE, "250 ms", "0 ms", (0.791, 0.799, 0.600),
                   "reported", "Table 3 FB1, -250 to 0 ms; Sec. 4.1.1 text", "Not comparable with LOSO."))
    out.append(row(JAIN, "journal", "mLR", intra, "12", *JAIN_PRE, "250 ms", "0 ms", (0.501, 0.512, 0.383),
                   "reported", "Table 3 FB1, -250 to 0 ms", "Not comparable with LOSO."))
    out.append(row(JAIN, "journal", "MLP (pre-movement)", intra, "12", *JAIN_PRE, "300 ms", "50 ms",
                   (0.764, 0.771, 0.623), "reported", "Table 4, -350 to -50 ms; Sec. 4.1.4 text",
                   "Not comparable with LOSO."))
    out.append(row(PREMOV, "arXiv 2205.01050v2 (= letter)", "PreMovNet-II (CNN-LSTM)", intra, "12", *JAIN_PRE,
                   "250 ms", "0 ms (window -250 to 0 ms)", (0.7908, 0.7990, 0.6005), "reported",
                   "Table 1, Average rows, 250 ms; Sec. 3 text", "Same numbers as Jain & Kumar 2023 Table 3 FB1 "
                   "(same authors, same setting). Not comparable with LOSO."))
    out.append(row(ESI, "journal", "rEEGNet (sensor domain)", intra, "12", ESI_CH.split(" / ")[0], "0.1-40 Hz",
                   "450 ms", "100 ms", (0.790, 0.795, 0.637), "reported", "Table IV; Sec. III-C-3 text",
                   "Not comparable with LOSO."))
    out.append(row(ESI, "journal", "rEEGNet (source domain)", intra, "12", "15 Mindboggle ROIs", "0.1-40 Hz",
                   "450 ms", "100 ms", (0.769, 0.777, 0.647), "reported", "Table IV; Sec. III-C-3 text",
                   "Not comparable with LOSO."))
    out.append(row(CORTICAL, "arXiv 2304.06321v1 (EMBC 2023)", "residual CNN-LSTM (source, 62 Mindboggle regions)",
                   intra, "12 (P01-P12)", "62 regions (sLORETA)", "0.1-40 Hz", "300 ms", "50 ms before onset",
                   (0.59, 0.61, 0.56), "reported", "Table I, Mean row, 300 ms; Sec. III text",
                   "Metric called 'correlation value', Pearson not named. Not comparable with LOSO."))
    out.append(row(CORTICAL, "arXiv 2304.06321v1 (EMBC 2023)", "residual CNN-LSTM (sensor, 32 channels)", intra,
                   "12 (P01-P12)", "32", "0.1-40 Hz", "300 ms", "50 ms before onset", (0.62, 0.65, 0.59), "reported",
                   "Table I, Mean row, 300 ms; Sec. III text", "Not comparable with LOSO."))
    unclear = "not stated (one 70/15/15 split of 65000 samples; per-subject rows)"
    for model, xyz, src in (("CNN-LSTM (Hybrid Model I)", (0.86, 0.90, 0.80), "Table I Average, 0.5-12 Hz; Table II"),
                            ("WPD CNN-LSTM (Hybrid Model II)", (0.86, 0.89, 0.82), "Table I Average; Table II"),
                            ("MLP (Model I)", (0.79, 0.80, 0.64), "Table I Average, 0.5-12 Hz; Table II"),
                            ("mLR", (0.43, 0.44, 0.21), "Table I Average, 0.5-12 Hz")):
        out.append(row(SOURCE, "arXiv 2103.13862v3 (related DOI 10.1109/TCYB.2022.3166604, not checked)", model,
                       unclear, "9 IDs in Table I (text: 3 excluded; also 'the 5 subjects')",
                       "18 (sLORETA-selected)", "0.5-12 Hz", "not stated", "lags 0-10 samples",
                       xyz, "reported", src, "Setting, subject count and scored part unclear; EEG from LED-on. "
                       "Not comparable with LOSO.", scored="not stated",
                       rdef="Pearson r over T samples (Eq. 20) per axis; averaging not stated"))
    return out


def markdown(t: pd.DataFrame) -> str:
    cols = ["paper", "model", "setting", "subjects", "window", "lag", "r_x", "r_y", "r_z", "r_mean", "value_type",
            "source_location"]
    head = __doc__.split("Writes the source table")[0].strip()
    inter = t[t.setting.str.startswith("inter")]
    other = t[~t.setting.str.startswith("inter")]
    notes = "\n".join(f"- {r.paper}, {r.model} ({r.setting}): {r.notes}" for r in t.itertuples() if r.notes)
    return ("# Prior-work numbers on WAY-EEG-GAL (Job 4)\n\n" + head + "\n\n## Inter-subject (closest to our setting)"
            "\n\n" + inter[cols].to_markdown(index=False) + "\n\n## Within-subject or unclear setting (not comparable)"
            "\n\n" + other[cols].to_markdown(index=False) + "\n\n## Protocol columns\n\n"
            + t[["paper", "model", "channels", "band", "scored_part", "r_definition", "version"]]
            .drop_duplicates().to_markdown(index=False) + "\n\n## Notes per row\n\n" + notes + "\n")


def main() -> None:
    argparse.ArgumentParser(description=__doc__.splitlines()[0]).parse_args()
    t = pd.DataFrame(rows())
    md = markdown(t)
    for d in (DOCS,):
        t.to_csv(d / "prior_work.csv", index=False)
        (d / "prior_work.md").write_text(md, encoding="utf-8")
    run_dir = setup_run(OUT, {"script": "write_prior_work_table", "n_rows": len(t)})
    t.to_csv(run_dir / "prior_work.csv", index=False)
    (run_dir / "prior_work.md").write_text(md, encoding="utf-8")
    (run_dir / "metrics.json").write_text(json.dumps({"rows": t.to_dict(orient="records")}, indent=2) + "\n",
                                          encoding="utf-8")
    print(f"{len(t)} rows -> {run_dir}")


if __name__ == "__main__":
    main()
