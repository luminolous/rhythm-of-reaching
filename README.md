<div align="center">

<h1>Beneath the Rhythm of Reaching</h1>

<h3>Self-Supervised EEG Pretraining and the Movement-Timing Floor in Continuous Hand-Trajectory Decoding</h3>

<p>Offline decoding of the 3D wrist trajectory from scalp EEG on WAY-EEG-GAL. Five self-supervised pretraining objectives, an EEG foundation model, three input branches, and four output heads, each scored against a decoder that sees no EEG at all: the mean reach placed at the right time after the cue.</p>

<p>
<img alt="Python 3.12" src="https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white">
<img alt="PyTorch 2.14 cu130" src="https://img.shields.io/badge/PyTorch-2.14%20cu130-EE4C2C?logo=pytorch&logoColor=white">
<img alt="MNE 1.13" src="https://img.shields.io/badge/MNE-1.13-1F5C99">
<img alt="braindecode 1.8" src="https://img.shields.io/badge/braindecode-1.8-4B8BBE">
<img alt="Tests 284" src="https://img.shields.io/badge/pytest-284%20tests-0A9EDC?logo=pytest&logoColor=white">
<img alt="License MIT" src="https://img.shields.io/badge/License-MIT-4C9A2A">
</p>

<p>
<a href="#the-method"><b>Method</b></a> ·
<a href="#results"><b>Results</b></a> ·
<a href="#demo-app"><b>Demo app</b></a> ·
<a href="#reproducing"><b>Reproducing</b></a> ·
<a href="#limitations"><b>Limitations</b></a> ·
<a href="docs/contributors.md"><b>Contributors</b></a> ·
<a href="https://github.com/WayanRadit29/eeg-trajectory-demo"><b>Demo app repo</b></a> ·
<a href="https://github.com/luminolous/physio-ssl-trajectory/issues"><b>Report an issue</b></a>
</p>

</div>

<hr>

<p align="center">
  <img src="docs/assets/rhythm-of-reaching-poster.jpg" width="100%"
       alt="Six-panel comic: a no-EEG template already reaches r = 0.80 on a reach-and-lift task, so correlation mostly measures timing; the trial-specific metric M shows what EEG adds.">
</p>

<p align="center"><em>On stereotyped reaching, correlation mostly measures timing. A cue-locked template without EEG reaches r = 0.803; our decoder ties it on r (0.815) but beats it on the trial-specific metric M (0.129 vs 0) in all 10 test subjects.</em></p>

A participant in WAY-EEG-GAL sees an LED, reaches for an object, lifts it, holds it, and puts it back. 3,528 lifts from 12 people follow the same path at nearly the same pace. So a decoder can predict much of the wrist trajectory from the clock alone. We call that decoder `template_cue`: the mean trajectory of the training subjects, read off at the time since LED-on. It reaches r = 0.803 across ten held-out subjects and uses no EEG.

We built a decoder around that fact. An EEG encoder, pretrained without labels, and two eye-signal proxies feed a head that warps a movement template in time and adds a residual. We then asked four questions, each answered against the template and against a second floor, the head floor: the phase-warp head run on its cue-locked phase prior, with no input signal.

| | Question | Experiment |
|---|---|---|
| RQ1 | Does a physiology-guided self-supervised encoder give the EEG branch information the eye signals lack? | 1: five pretraining objectives, random init, and LaBraM, frozen and fine-tuned |
| RQ2 | Where does the trial-specific information come from: EEG, eye signals, or both? | 2: neural, ocular, hybrid input; channel-group occlusion |
| RQ3 | Does the phase-warp head beat simpler heads? | 3: direct, residual, global warp, phase-warp; three ablations |
| RQ4 | Does pretraining help when labels are scarce? | 4: 5, 10, 25, 50, 100 % of the training lifts |

The short answers, over 10 leave-one-subject-out test folds:

- Each template-based decoder ties `template_cue` on r (0.769 to 0.823 against 0.803, no significant difference). Each also carries a small trial-specific part that the floors lack: `residual_r_matched` 0.051 to 0.162 against 0, positive in 10 of 10 subjects.
- **RQ1, no.** No pretraining objective beats random initialization on r. The physiology-guided LeJEPA encoder, the one we designed, is the only pretrained encoder that falls significantly below its random-init control on the trial-specific metric (frozen, −0.013, p = 0.049).
- **RQ2.** The eye-signal proxies alone reach `residual_r_matched` 0.096. The EEG encoder alone reaches 0.129 (p = 0.049 against ocular-only), and combining the two does not add to it. Occipital and contralateral sensorimotor channels carry most of the EEG share.
- **RQ3.** Residual, global-warp, and phase-warp heads do not differ. A head without a template (direct regression) drops to r = 0.538. Removing the phase uncertainty costs r 0.058 in 10 of 10 subjects.
- **RQ4, no.** With 5 % of the labels, the pretrained encoder leads scratch by 0.011 on `residual_r_matched` (p = 0.32). From 25 % on, scratch leads.
- **LaBraM**, pretrained on 2,535 hours of EEG, scores worse frozen than its own random weights. Fine-tuned, it reaches the scratch level.
- **Prior work.** Two published cross-subject decoders, reproduced on our pipeline, reach paper-style r 0.457 and 0.477 against reported 0.627 and 0.666. `template_cue` under their protocol reaches 0.676 and 0.679.

## Contents

- [The method](#the-method)
- [Results](#results)
- [Demo app](#demo-app)
- [Reproducing](#reproducing)
- [Repository layout](#repository-layout)
- [Project stages and documents](#project-stages-and-documents)
- [Limitations](#limitations)
- [Contributors](#contributors)
- [References](#references)

## The method

<p align="center"><img src="docs/assets/architecture.png" width="100%" alt="Architecture: (a) self-supervised pretraining with context view, channel gate, masked patches, ICA-cleaned target view, predictor and SIGReg loss; (b) trajectory decoder with EEG encoder, causal convolution over VEOG and HEOG, fusion and four output heads, compared with a cue-locked template; (c) phase-warp head with clock tracker, movement phase with uncertainty, per-weight templates, and warp plus amplitude plus residual"></p>
<p align="center"><sub>(a) Stage 1 pretrains the EEG encoder without labels. (b) Stage 2 fuses the encoder with the eye-signal branch and predicts the wrist position every 0.2 s. (c) The phase-warp head tracks movement phase and warps a template per object weight.</sub></p>

### Data and protocol

[WAY-EEG-GAL](https://doi.org/10.1038/sdata.2014.47) (Luciw, Jarocka & Edin, 2014): 12 participants, 32 EEG channels at 500 Hz, wrist kinematics, 3,936 grasp-and-lift trials. [`docs/dataset.md`](docs/dataset.md) describes the files as they are on disk. The locked protocol is in [`docs/protocol.md`](docs/protocol.md). Its main points:

- **Target:** wrist position (x, y, z), re-centered at movement onset. We derive the onset from wrist speed, because `tHandStart` is off by more than 0.3 s in 113 of 3,528 lifts.
- **Signals:** EEG and targets at 100 Hz, causal filters, 2 s of EEG history before each output sample.
- **Split:** leave-one-subject-out over 10 main subjects. P3 and P6 served for screening and model choices and never appear as a test fold. Two training subjects form the inner validation set.
- **Scored segment:** from 0.5 s before onset to `tHandStop`.
- **r:** Pearson r per trial and per axis, averaged over trials, then axes, giving one value per subject.
- **`residual_r_matched`** (the trial-specific metric): subtract `template_cue` from the prediction and the target, correlate the prediction's residual with its own trial's residual, and subtract the correlation with another trial's residual on the same time bins. Any predictor that is one function of time since LED-on scores exactly 0.
- **Tests:** two-sided Wilcoxon signed-rank over the 10 test subjects, uncorrected. The smallest possible p is 0.002.

### Stage 1: self-supervised pretraining

The encoder cuts each 2 s window into ten 0.2 s patches. A trainable channel gate, initialized from a physiological prior over the 32 channels, weights the input. We mask a block of 3 to 5 patches and train a predictor to recover the target-view embeddings of the masked patches. The pretraining set holds 11.7 hours of unlabeled EEG from all 12 subjects (lifts, gaps between lifts, and a separate rest recording).

| Variant | Target view | Collapse prevention |
|---|---|---|
| `lejepa_guided` | ICA-cleaned EEG, weighted per channel by the physiological prior | SIGReg (LeJEPA) |
| `lejepa_unguided` | same EEG as the context | SIGReg |
| `jepa_guided` | ICA-cleaned, weighted | EMA target encoder |
| `jepa_unguided` | same EEG as the context | EMA target encoder |
| `mae` | reconstruct the masked patches | none needed |
| `random0` | no pretraining (random init; "scratch" when fine-tuned) | |
| LaBraM-Base | external foundation model, 2,535 h of EEG including WAY-EEG-GAL | |

Each variant trains for 3,000 steps at batch 256 with λ = 0.05 ([`configs/pretrain/pretrain.yaml`](configs/pretrain/pretrain.yaml)).

### Stage 2: trajectory decoder

- **Neural branch:** the pretrained encoder on all 32 channels, frozen or fine-tuned.
- **Ocular branch:** VEOG = mean(Fp1, Fp2) and HEOG = F7 − F8, computed from the same EEG, through a two-layer causal convolution. No pretraining.
- **Hybrid:** both branches fused per 0.2 s patch.
- **Heads:** `direct` regresses the position. `residual` adds a correction to `template_cue`. `global warp` stretches one template per trial. `phase-warp` (the code calls it `proposed`) tracks a clock that runs at 0.5× to 2× real time, estimates the movement phase with an uncertainty σ, and warps one template per object weight (165, 330, 660 g), then adds an amplitude and a residual. Auxiliary phase labels (reach, load, hold, replace, release) guide training only.

## Results

Mean ± SD over the 10 test subjects. The full tables, per-subject values, and every paired test are in [`docs/proposed-model-results.md`](docs/proposed-model-results.md), and each number there names the run directory it comes from.

<p align="center"><img src="output/proposed-model/summary/readme/20261209-042954/overview.png" width="100%" alt="Dot plot of r and residual_r_matched for 18 configurations: the floors, ocular-only, hybrid frozen and fine-tuned encoders, LaBraM rows, and the direct head"></p>
<p align="center"><sub>Each dot is the mean over 10 test subjects, each bar one SD over subjects. Left: every template-based decoder sits on the <code>template_cue</code> line. Right: each one keeps a trial-specific part above the floors' 0. Script: <a href="scripts/plot_readme_overview.py"><code>scripts/plot_readme_overview.py</code></a>.</sub></p>

### RQ1: pretraining objective

Hybrid input, phase-warp head, 3 decoder seeds. Δ is hybrid minus ocular-only (ocular-only: r 0.804, matched 0.096). **Bold p** < 0.05.

| Encoder | Setting | r | matched | Δmatched (n+, p) |
|---|---|---|---|---|
| lejepa_guided | frozen | 0.807 | 0.094 | −0.002 (4/10, 0.85) |
| lejepa_unguided | frozen | 0.810 | 0.101 | +0.005 (5/10, 0.85) |
| jepa_guided | frozen | 0.807 | 0.100 | +0.004 (5/10, 0.77) |
| jepa_unguided | frozen | 0.816 | 0.134 | +0.038 (8/10, **0.010**) |
| mae | frozen | 0.809 | 0.110 | +0.014 (5/10, 0.38) |
| random init | frozen | 0.810 | 0.107 | +0.011 (7/10, 0.38) |
| lejepa_guided | fine-tune | 0.815 | 0.121 | +0.025 (6/10, 0.19) |
| lejepa_unguided | fine-tune | 0.815 | 0.124 | +0.028 (7/10, **0.049**) |
| jepa_unguided | fine-tune | 0.820 | 0.160 | +0.064 (9/10, **0.004**) |
| mae | fine-tune | 0.819 | 0.147 | +0.051 (8/10, **0.014**) |
| scratch | fine-tune | 0.817 | 0.131 | +0.035 (8/10, **0.010**) |

Against its own control, only `jepa_unguided` gains on matched (frozen +0.027, fine-tune +0.029). `lejepa_guided` loses 0.013 against frozen random init (p = 0.049). On r, no pretrained encoder differs from its control by more than 0.005.

**LaBraM-Base** (hybrid, phase-warp head):

| Configuration | seeds | r | matched |
|---|---|---|---|
| frozen, pretrained | 3 | 0.769 | 0.063 |
| frozen, random weights | 3 | 0.802 | 0.098 |
| fine-tune, pretrained | 1 | 0.800 | 0.104 |
| fine-tune, pretrained, without fold P2 | 1 | 0.810 | 0.098 |

Frozen pretrained LaBraM falls below its random weights on matched in 10 of 10 subjects (−0.036, p = 0.002). In fold P2 the fine-tuned encoder collapsed to near-constant features, so that fold's predictions come from the eye signals and the template; the table gives the numbers with and without it.

### RQ2: information sources

<p align="center"><img src="output/proposed-model/summary/experiment2/20261127-095122/experiment2.png" width="100%" alt="Left: residual_r_matched per subject for ocular, neural and hybrid input. Middle and right: drop in residual_r_matched and r when one channel group of the neural input is zeroed"></p>

| Branch | r | matched |
|---|---|---|
| neural only | 0.818 | 0.129 |
| hybrid | 0.815 | 0.121 |
| ocular only | 0.805 | 0.096 |
| `template_cue` | 0.803 | 0 |

Neural-only beats ocular-only on matched (+0.033, 7/10, p = 0.049). Hybrid beats neither. Zeroing a channel group in the neural input costs the most for the occipital group (matched −0.035, 10/10) and the contralateral sensorimotor group (−0.028, 8/10). The occipital share points to visual and eye-related activity as well as motor cortex.

### RQ3: output head

Fine-tune, hybrid, `lejepa_guided`. Heads with 3 seeds, ablations with 1.

| Head | r | matched | spread ratio |
|---|---|---|---|
| direct | 0.538 | 0.086 | 2.89 |
| residual | 0.810 | 0.119 | 0.71 |
| global warp | 0.813 | 0.144 | 0.67 |
| phase-warp | 0.815 | 0.129 | 0.66 |
| phase-warp, no phase uncertainty | 0.754 | 0.048 | |
| phase-warp, no auxiliary head | 0.813 | 0.122 | |
| phase-warp, single template | 0.815 | 0.129 | |

The three template-based heads do not differ on any metric. Their predictions keep about two thirds of the trial-to-trial spread of the target (spread ratio 0.66 to 0.71), yet that spread does not follow the trial's own peak height, reach distance, duration, peak speed, or onset time (|r| ≤ 0.11). Timing errors account for about 30 % of the error of each template-based head. All heads have 584k to 585k parameters and run in 0.07 to 0.21 ms per output step on the GPU.

### RQ4: label efficiency

<p align="center"><img src="output/proposed-model/summary/experiment4/20261206-151435/score_vs_fraction.png" width="100%" alt="r and residual_r_matched against the fraction of labelled training lifts for scratch and lejepa_guided"></p>

| Fraction (lifts per fold) | scratch matched | lejepa_guided matched | Δ (n+, p) |
|---|---|---|---|
| 5 % (112) | 0.032 | 0.043 | +0.011 (6/10, 0.32) |
| 10 % (217) | 0.053 | 0.062 | +0.009 (6/10, 0.38) |
| 25 % (525) | 0.094 | 0.088 | −0.006 (5/10, 0.85) |
| 50 % (1,036) | 0.107 | 0.105 | −0.002 (5/10, 0.77) |
| 100 % (2,058) | 0.131 | 0.121 | −0.009 (3/10, 0.19) |

Both encoders stay above the floors on matched at each fraction and tie them on r. The one significant difference, r at 25 %, favors scratch (p = 0.020).

### Prior work, reproduced

We ran two published cross-subject decoders through our data pipeline under each paper's own split (leave one of 12 subjects out) and scoring. *Paper-style r* pools the test samples of a subject per axis, as the papers do.

| Paper, model | Reported r | Reproduced, paper-style r | `template_cue`, same protocol |
|---|---|---|---|
| Jain & Kumar 2023, CNN-LSTM | 0.627 | 0.457 | 0.676 |
| Jain & Kumar 2023, mLR | 0.159 | 0.455 | 0.676 |
| Jain & Kumar 2025 (ESI-GAL), rEEGNet, sensor domain | 0.666 | 0.477 | 0.679 |

The "Average" column of Jain & Kumar 2023, Table 5, equals its S12 column in all 15 rows; the mean of the 12 subject columns is 0.673 for the CNN-LSTM. [`docs/proposed-model-results.md`](docs/proposed-model-results.md#experiment-3b-prior-work-reproduction) lists nine protocol differences that could explain the gap, and [`docs/prior-work/`](docs/prior-work) holds the protocol checks against each paper.

For context, the EEG-only baselines of the first project stage (0.5 s history, no template) reached r 0.331 (ridge) to 0.499 (CNN-LSTM) ([`docs/baseline-results.md`](docs/baseline-results.md)).

## Demo app

An interactive app that replays decoded trajectories is in development in a separate repository: [WayanRadit29/eeg-trajectory-demo](https://github.com/WayanRadit29/eeg-trajectory-demo).

<!--
  DEMO VIDEO. GitHub plays an .mp4 in a README only from an uploaded attachment URL:
  1. Open any issue or the README editor on github.com and drag the .mp4 into the text box.
  2. Copy the https://github.com/user-attachments/assets/... URL that GitHub inserts.
  3. Paste that URL on its own line below, in place of this comment.
-->

## Reproducing

The commands run from the repository root on Windows with an NVIDIA GPU (we used an RTX 4050 Laptop, 6 GB). The run budget of this stage was about 40 to 50 GPU hours.

**1. Environment** (Python 3.12, [uv](https://docs.astral.sh/uv/)). `requirements.txt` pins every package and points to the CUDA 13.0 build of PyTorch.

```powershell
uv venv .venv --python 3.12
```

```powershell
uv pip install --python .venv -r requirements.txt
```

```powershell
uv pip install --python .venv -e .
```

```powershell
.venv\Scripts\python scripts\check_env.py
```

**2. Data.** Download WAY-EEG-GAL and place the files of each participant in `dataset/raw/P1` to `dataset/raw/P12` (9.9 GB). The code never writes there.

**3. Preprocessing and caches.**

| Step | Command |
|---|---|
| Labeled cache | `.venv\Scripts\python scripts\build_cache.py --config configs\cache\default.yaml` |
| ICA-cleaned cache (fits the ocular ICA for the target view) | `.venv\Scripts\python scripts\build_cache.py --config configs\cache\broadband_ica.yaml` |
| Unlabeled streams | `.venv\Scripts\python scripts\build_unlabeled_stream.py --config configs\cache\unlabeled_stream.yaml` |
| Cleaned unlabeled streams | `.venv\Scripts\python scripts\build_unlabeled_stream.py --config configs\cache\unlabeled_stream_ica.yaml` |
| Movement templates | `.venv\Scripts\python scripts\build_landmark_templates.py --config configs\decoder\templates.yaml` |

**4. Pretraining**, once per variant (`lejepa_guided`, `lejepa_unguided`, `jepa_guided`, `jepa_unguided`, `mae`):

```powershell
.venv\Scripts\python scripts\pretrain.py --config configs\pretrain\pretrain.yaml --variant lejepa_guided
```

**5. Experiments.** Each runner skips finished runs, so you can restart it after a crash. Add `--dry-run` to list the runs first.

| Experiment | Command |
|---|---|
| 1, stage 1 and occlusion | `.venv\Scripts\python scripts\run_experiment1.py --stage 1`, then `--stage occlusion` and `--stage 2` |
| 1, LaBraM rows | `.venv\Scripts\python scripts\run_labram.py` (weights at `../weights/labram/labram-base.pth`) |
| 3, heads and ablations | `.venv\Scripts\python scripts\run_experiment3.py --stage heads`, then `--stage ablation` |
| 3b, prior work | `.venv\Scripts\python scripts\run_prior.py --paper jain_kumar_2023 --folds loso_all`, same with `--paper esi_gal_sensor` |
| 4, label fractions | `.venv\Scripts\python scripts\run_experiment4.py` |
| One decoder run | `.venv\Scripts\python scripts\run_decoder.py --config configs\decoder\proposed.yaml --setting finetune` |

Experiment 2 reuses Experiment 1 runs. A short end-to-end check of the decoder:

```powershell
.venv\Scripts\python scripts\run_decoder.py --config configs\decoder\proposed.yaml --smoke
```

**6. Summaries, figures, and tests.**

| Output | Command |
|---|---|
| Experiment summaries | `scripts\summarize_experiment1.py` to `summarize_experiment4.py`, `scripts\summarize_occlusion.py` |
| Prior-work table | `scripts\write_prior_work_table.py` |
| Appendix of the results document | `scripts\build_results_appendix.py` |
| README overview figure | `scripts\plot_readme_overview.py` |
| Tests (CPU) | `.venv\Scripts\python -m pytest -q` |

Each script writes a new time-stamped directory under `output/` with its resolved config, log, environment, and metrics, and never overwrites an earlier run.

## Repository layout

```
physio-ssl-trajectory/
├── src/eegtraj/
│   ├── data/              raw IO, cache, LOSO splits, windows, unlabeled streams, label fractions
│   ├── preprocessing/     filters, re-reference, bad channels, ocular ICA, onset, kinematics
│   ├── models/            encoder, pretraining objectives, decoder and heads, trainer, LaBraM wrapper
│   ├── metrics/           per-trial r, residual_r_matched, flexibility and timing metrics
│   ├── baselines/         ridge, EEGNet, ShallowConvNet, CNN-LSTM, Kalman, templates
│   ├── diagnostics/       neurophysiology checks, oracle warp, lag profile, electrode reduction
│   ├── prior/             prior-work modules and their runner
│   └── visualization/     movement time-lapse
├── scripts/               command line entry points (build, pretrain, run, summarize)
├── configs/               YAML configs per stage
├── tests/                 pytest, CPU only; contrib/ holds contributor demos
├── notebook/              exploration and visualization only
├── output/                run outputs per stage: data-baselines/, diagnostics/, proposed-model/
├── docs/                  protocol, dataset, results, prior-work checks, contributors
└── dataset/               raw/ and cache/ (not tracked)
```

## Project stages and documents

The project ran in three stages. Each one wrote its outputs under its own folder in `output/`.

| Stage | Question | Document |
|---|---|---|
| Data and baselines | How far do standard EEG decoders get, and what does the template reach? | [`docs/baseline-results.md`](docs/baseline-results.md) |
| Diagnostics | Where does the decoded signal come from (eyes, EMG, timing)? Which history, montage, and alignment? | [`docs/diagnostics-results.md`](docs/diagnostics-results.md) |
| Self-supervised decoder | RQ1 to RQ4 above | [`docs/proposed-model-results.md`](docs/proposed-model-results.md) |

The protocol ([`docs/protocol.md`](docs/protocol.md)) records each decision with its date and reason.

## Limitations

- **Transductive normalization.** We z-score each subject's EEG, the test subject's included, with statistics from that subject's unlabeled recording. We did not run the planned variant with training-subject statistics.
- **Transductive pretraining.** Each encoder saw the unlabeled EEG of all 12 subjects, and LaBraM's corpus contains WAY-EEG-GAL. We did not run per-fold pretraining.
- **One seed** for the ablations, the prior-work reproductions, and LaBraM fine-tuning. Each encoder variant has one pretraining run, so decoder seeds cover decoder variance only.
- **Budget cuts.** A deadline and a 6 GB GPU limited the plan to about 40 to 50 GPU hours. We skipped fine-tuning `jepa_guided`, a LaBraM fine-tune with random weights, and extra seeds. The results document lists each cut.
- **Ten test subjects**, uncorrected tests. The smallest p is 0.002, and several p values near 0.05 would not survive a correction.
- **The neural branch is not pure motor EEG.** It sees Fp1, Fp2, and the occipital channels, and occlusion shows that it uses them.
- **Offline only.** The filters and encoders are causal, but we ran no closed-loop or real-time test.
- **Prior-work reproduction** without the authors' code. Onset definition, ICA selection, and fold layout differ from the papers.

## Contributors

[`docs/contributors.md`](docs/contributors.md) lists who did what. The prior-work modules in `src/eegtraj/prior/` and the LaBraM wrapper started as contributor code, checked against each paper in [`docs/prior-work/`](docs/prior-work).

## References

1. Luciw, M. D., Jarocka, E., & Edin, B. B. (2014). Multi-channel EEG recordings during 3,936 grasp and lift trials with varying weight and friction. *Scientific Data*, 1, 140047.
2. Balestriero, R., & LeCun, Y. (2025). LeJEPA: Provable and scalable self-supervised learning without the heuristics. *arXiv:2511.08544*.
3. Assran, M., Duval, Q., Misra, I., et al. (2023). Self-supervised learning from images with a joint-embedding predictive architecture. *CVPR*.
4. He, K., Chen, X., Xie, S., Li, Y., Dollár, P., & Girshick, R. (2022). Masked autoencoders are scalable vision learners. *CVPR*.
5. Jiang, W.-B., Zhao, L.-M., & Lu, B.-L. (2024). Large brain model for learning generic representations with tremendous EEG data in BCI. *ICLR*.
6. Jain, A., & Kumar, L. (2023). Subject-independent trajectory prediction using pre-movement EEG during grasp and lift task. *Biomedical Signal Processing and Control*, 86, 105160.
7. Jain, A., & Kumar, L. (2025). ESI-GAL: EEG source imaging-based trajectory estimation for grasp and lift task. *Computers in Biology and Medicine*, 186, 109608.
8. Lawhern, V. J., Solon, A. J., Waytowich, N. R., et al. (2018). EEGNet: A compact convolutional neural network for EEG-based brain-computer interfaces. *Journal of Neural Engineering*, 15(5), 056013.

## License

Code: [MIT](LICENSE). Data: WAY-EEG-GAL, see its [publication](https://doi.org/10.1038/sdata.2014.47) for terms of use.
