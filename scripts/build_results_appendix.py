"""Build the appendix of docs/proposed-model-results.md from the experiment summaries. No training, no new numbers.

Each appendix section is the summary.md of one experiment summary run, copied unchanged apart from:
- heading levels moved down two steps (each source sits under its "### A<n>" title);
- neutral labels (tasks.md "Summary"): the head ``proposed`` -> ``phase-warp``, the group ``ours`` -> ``in-domain``,
  ``external-labram`` -> ``LaBraM``, ``external-labram-random0`` -> ``LaBraM (random weights)``. Paths and run names
  (``output/proposed-model/...``, ``exp3__proposed_hybrid_...``) keep their literal names;
- sections that repeat another appendix section are dropped (Experiment 3 "Prior work", which is the prior-work table
  below, and "Limitations", which are collected in the main text).
The text between ``<!-- appendix:start -->`` and ``<!-- appendix:end -->`` in docs/proposed-model-results.md is
replaced; the same appendix and the list of sources go to a new output/proposed-model/summary/results/<run-id>/.

Usage (from repo root):
    .venv\\Scripts\\python scripts\\build_results_appendix.py
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from eegtraj.utils.run import setup_run

DOC = Path("docs/proposed-model-results.md")
OUT = Path("output/proposed-model/summary/results")
S = Path("output/proposed-model/summary")
SOURCES = [  # (appendix title, summary.md, headings to drop)
    ("A1. Experiment 1 (RQ1) and LaBraM rows", S / "experiment1/20261206-151620/summary.md", ()),
    ("A2. Experiment 1 neural-branch occlusion", S / "occlusion/20261127-095056/summary.md", ()),
    ("A3. Experiment 2 (RQ2)", S / "experiment2/20261127-095122/summary.md", ()),
    ("A4. Experiment 3 (RQ3)", S / "experiment3/20261206-152309/summary.md", ("Prior work", "Limitations")),
    ("A5. Experiment 4 (RQ4)", S / "experiment4/20261206-151435/summary.md", ("Limitations", "Figure")),
    ("A6. Prior-work numbers (Job 4)", S / "prior-work/20261206-152251/prior_work.md", ()),
]
START, END = "<!-- appendix:start -->", "<!-- appendix:end -->"
RENAMES = [
    (re.compile(r"external-labram-random0"), "LaBraM (random weights)"),
    (re.compile(r"(?<![/_\w-])external-labram(?![\w-])"), "LaBraM"),
    (re.compile(r"(?<![/_\w-])proposed(?![\w-])"), "phase-warp"),
    (re.compile(r"\|\s*ours\s*\|"), "| in-domain |"),
    (re.compile(r"\bours\b"), "this study"),
]


PROTECTED = re.compile(r"(\S*(?:output/|__)[^\s|]*)")  # paths and run-folder names keep their literal names


def neutral(text: str) -> str:
    parts = PROTECTED.split(text)
    return "".join(p if i % 2 else _apply(p) for i, p in enumerate(parts))


def _apply(s: str) -> str:
    for pat, rep in RENAMES:
        s = pat.sub(rep, s)
    return s


def section(title: str, path: Path, drop: tuple[str, ...]) -> str:
    text = path.read_text(encoding="utf-8")
    keep, skipping = [], False
    for line in text.splitlines():
        m = re.match(r"^(#+)\s+(.*)$", line)
        if m:
            level, head = len(m.group(1)), m.group(2)
            if level == 1:
                continue  # replaced by the appendix title
            if level == 2:
                skipping = any(head.startswith(d) for d in drop)
            if not skipping:
                keep.append("#" * (level + 2) + " " + head)
            continue
        if not skipping:
            keep.append(line)
    body = neutral("\n".join(keep).strip())
    return f"### {title}\n\nSource: `{path.parent.as_posix()}/` (summary.md; CSV files and the run list in config.yaml)." \
           f"\n\n{body}\n"


def main() -> None:
    argparse.ArgumentParser(description=__doc__.splitlines()[0]).parse_args()
    appendix = "\n".join(section(*s) for s in SOURCES)
    doc = DOC.read_text(encoding="utf-8")
    if START not in doc or END not in doc:
        raise SystemExit(f"{DOC} has no {START} / {END} markers")
    head, rest = doc.split(START, 1)
    _, tail = rest.split(END, 1)
    DOC.write_text(f"{head}{START}\n\n{appendix}\n{END}{tail}", encoding="utf-8")
    run_dir = setup_run(OUT, {"script": "build_results_appendix", "sources": [str(s[1]) for s in SOURCES]})
    (run_dir / "appendix.md").write_text(appendix, encoding="utf-8")
    (run_dir / "sources.json").write_text(json.dumps([{"title": t, "summary": p.as_posix()} for t, p, _ in SOURCES],
                                                     indent=2) + "\n", encoding="utf-8")
    print(f"appendix: {len(appendix.splitlines())} lines -> {DOC}, {run_dir}")


if __name__ == "__main__":
    main()
