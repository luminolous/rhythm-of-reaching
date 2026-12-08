# Experiment 4: label efficiency (RQ4)

Fine-tune, hybrid input, proposed head, LOSO over the 10 main subjects. Fraction = share of each training subject's lifts (nested, stratified by weight condition, same subsets for both encoders, SSL-34); every label-derived part of a fold uses the subset, so template_cue and the head floor are given per fraction. 100 % = Experiment 1 runs. Per-subject values are averaged over decoder seeds first; mean ± SD over subjects. `residual_r_matched` is the main trial-specific metric (SSL-27).

Seeds per cell:

| encoder       |   5 |   10 |   25 |   50 |   100 |
|:--------------|----:|-----:|-----:|-----:|------:|
| lejepa_guided |   3 |    3 |    3 |    3 |     3 |
| scratch       |   3 |    3 |    3 |    3 |     3 |

Floor check: largest |floor difference| between encoders at the same fraction, seed and subject = 0.00e+00. 100 % residual_r_matched from `output/proposed-model/rescoring/matched/20261126-083428/scores.csv`.

## Table per fraction

| fraction | model | seeds | train lifts / fold | r | R² | NRMSE | residual_r_matched | residual_r_specific |
|---|---|---|---|---|---|---|---|---|
| 5 % | template_cue | - | – | 0.802 ± 0.097 | 0.510 ± 0.182 | 0.219 ± 0.035 | 0.000 ± 0.000 | – |
| 5 % | head floor (cue_phi) | - | – | 0.800 ± 0.099 | 0.524 ± 0.154 | 0.217 ± 0.031 | 0.000 ± 0.000 | – |
| 5 % | scratch | 1 2 3 | 112 | 0.798 ± 0.094 | 0.504 ± 0.157 | 0.221 ± 0.032 | 0.032 ± 0.024 | 0.062 ± 0.057 |
| 5 % | lejepa_guided | 1 2 3 | 112 | 0.801 ± 0.084 | 0.505 ± 0.150 | 0.221 ± 0.031 | 0.043 ± 0.017 | 0.072 ± 0.038 |
| 10 % | template_cue | - | – | 0.804 ± 0.099 | 0.520 ± 0.175 | 0.216 ± 0.034 | 0.000 ± 0.000 | – |
| 10 % | head floor (cue_phi) | - | – | 0.803 ± 0.102 | 0.530 ± 0.160 | 0.216 ± 0.033 | 0.000 ± 0.000 | – |
| 10 % | scratch | 1 2 3 | 217 | 0.803 ± 0.091 | 0.516 ± 0.146 | 0.218 ± 0.030 | 0.053 ± 0.029 | 0.073 ± 0.046 |
| 10 % | lejepa_guided | 1 2 3 | 217 | 0.805 ± 0.082 | 0.516 ± 0.145 | 0.218 ± 0.030 | 0.062 ± 0.035 | 0.078 ± 0.046 |
| 25 % | template_cue | - | – | 0.804 ± 0.102 | 0.522 ± 0.173 | 0.216 ± 0.034 | 0.000 ± 0.000 | – |
| 25 % | head floor (cue_phi) | - | – | 0.803 ± 0.103 | 0.530 ± 0.163 | 0.215 ± 0.033 | 0.000 ± 0.000 | – |
| 25 % | scratch | 1 2 3 | 525 | 0.811 ± 0.080 | 0.525 ± 0.137 | 0.215 ± 0.029 | 0.094 ± 0.043 | 0.117 ± 0.045 |
| 25 % | lejepa_guided | 1 2 3 | 525 | 0.803 ± 0.080 | 0.504 ± 0.141 | 0.220 ± 0.031 | 0.088 ± 0.039 | 0.105 ± 0.039 |
| 50 % | template_cue | - | – | 0.805 ± 0.099 | 0.525 ± 0.166 | 0.216 ± 0.034 | 0.000 ± 0.000 | – |
| 50 % | head floor (cue_phi) | - | – | 0.804 ± 0.099 | 0.530 ± 0.159 | 0.216 ± 0.033 | 0.000 ± 0.000 | – |
| 50 % | scratch | 1 2 3 | 1036 | 0.810 ± 0.073 | 0.516 ± 0.127 | 0.217 ± 0.027 | 0.107 ± 0.041 | 0.130 ± 0.047 |
| 50 % | lejepa_guided | 1 2 3 | 1036 | 0.811 ± 0.067 | 0.514 ± 0.124 | 0.217 ± 0.027 | 0.105 ± 0.046 | 0.122 ± 0.047 |
| 100 % | template_cue | - | – | 0.803 ± 0.100 | 0.524 ± 0.162 | 0.216 ± 0.033 | 0.000 ± 0.000 | – |
| 100 % | head floor (cue_phi) | - | – | 0.804 ± 0.096 | 0.528 ± 0.157 | 0.216 ± 0.032 | 0.000 ± 0.000 | – |
| 100 % | scratch | 1 2 3 | all | 0.817 ± 0.062 | 0.525 ± 0.113 | 0.215 ± 0.025 | 0.131 ± 0.055 | 0.149 ± 0.047 |
| 100 % | lejepa_guided | 1 2 3 | all | 0.815 ± 0.058 | 0.519 ± 0.119 | 0.216 ± 0.026 | 0.121 ± 0.062 | 0.140 ± 0.056 |

## Primary readout: Δ(lejepa_guided − scratch) (Wilcoxon over subjects)

| fraction | metric | mean diff ± SD | n+ / n | p |
|---|---|---|---|---|
| 5 % | r | +0.0035 ± 0.0195 | 3 / 10 | 0.6250 |
| 5 % | r2 | +0.0009 ± 0.0334 | 3 / 10 | 0.9219 |
| 5 % | nrmse | -0.0004 ± 0.0072 | 5 / 10 | 1.0000 |
| 5 % | residual_r_matched | +0.0114 ± 0.0280 | 6 / 10 | 0.3223 |
| 5 % | residual_r_specific | +0.0102 ± 0.0343 | 5 / 10 | 0.3750 |
| 10 % | r | +0.0022 ± 0.0153 | 5 / 10 | 0.6250 |
| 10 % | r2 | -0.0003 ± 0.0301 | 6 / 10 | 0.9219 |
| 10 % | nrmse | +0.0002 ± 0.0074 | 4 / 10 | 1.0000 |
| 10 % | residual_r_matched | +0.0092 ± 0.0278 | 6 / 10 | 0.3750 |
| 10 % | residual_r_specific | +0.0048 ± 0.0307 | 5 / 10 | 0.7695 |
| 25 % | r | -0.0085 ± 0.0092 | 1 / 10 | 0.0195 |
| 25 % | r2 | -0.0216 ± 0.0277 | 2 / 10 | 0.0273 |
| 25 % | nrmse | +0.0052 ± 0.0062 | 7 / 10 | 0.0273 |
| 25 % | residual_r_matched | -0.0057 ± 0.0340 | 5 / 10 | 0.8457 |
| 25 % | residual_r_specific | -0.0119 ± 0.0376 | 3 / 10 | 0.3223 |
| 50 % | r | +0.0007 ± 0.0135 | 5 / 10 | 0.7695 |
| 50 % | r2 | -0.0014 ± 0.0203 | 4 / 10 | 0.6953 |
| 50 % | nrmse | +0.0002 ± 0.0042 | 6 / 10 | 0.6953 |
| 50 % | residual_r_matched | -0.0019 ± 0.0236 | 5 / 10 | 0.7695 |
| 50 % | residual_r_specific | -0.0078 ± 0.0185 | 3 / 10 | 0.2324 |
| 100 % | r | -0.0021 ± 0.0136 | 4 / 10 | 0.6250 |
| 100 % | r2 | -0.0052 ± 0.0286 | 5 / 10 | 0.6953 |
| 100 % | nrmse | +0.0016 ± 0.0064 | 6 / 10 | 0.3750 |
| 100 % | residual_r_matched | -0.0094 ± 0.0196 | 3 / 10 | 0.1934 |
| 100 % | residual_r_specific | -0.0093 ± 0.0247 | 4 / 10 | 0.3223 |

## Encoder minus the floors of the same fraction (Wilcoxon over subjects)

| fraction | encoder | floor | metric | mean diff | n+ / n | p |
|---|---|---|---|---|---|---|
| 5 % | scratch | template_cue | r | -0.0043 | 3 / 10 | 0.3223 |
| 5 % | scratch | template_cue | r2 | -0.0063 | 3 / 10 | 0.1602 |
| 5 % | scratch | template_cue | nrmse | +0.0025 | 7 / 10 | 0.1602 |
| 5 % | scratch | template_cue | residual_r_matched | +0.0320 | 9 / 10 | 0.0039 |
| 5 % | scratch | head floor (cue_phi) | r | -0.0023 | 4 / 10 | 0.4316 |
| 5 % | scratch | head floor (cue_phi) | r2 | -0.0200 | 2 / 10 | 0.1602 |
| 5 % | scratch | head floor (cue_phi) | nrmse | +0.0037 | 7 / 10 | 0.2324 |
| 5 % | scratch | head floor (cue_phi) | residual_r_matched | +0.0320 | 9 / 10 | 0.0039 |
| 5 % | lejepa_guided | template_cue | r | -0.0007 | 3 / 10 | 0.2754 |
| 5 % | lejepa_guided | template_cue | r2 | -0.0054 | 4 / 10 | 0.5566 |
| 5 % | lejepa_guided | template_cue | nrmse | +0.0021 | 6 / 10 | 0.4316 |
| 5 % | lejepa_guided | template_cue | residual_r_matched | +0.0433 | 10 / 10 | 0.0020 |
| 5 % | lejepa_guided | head floor (cue_phi) | r | +0.0012 | 3 / 10 | 0.4316 |
| 5 % | lejepa_guided | head floor (cue_phi) | r2 | -0.0192 | 3 / 10 | 0.2324 |
| 5 % | lejepa_guided | head floor (cue_phi) | nrmse | +0.0033 | 7 / 10 | 0.3750 |
| 5 % | lejepa_guided | head floor (cue_phi) | residual_r_matched | +0.0433 | 10 / 10 | 0.0020 |
| 10 % | scratch | template_cue | r | -0.0015 | 4 / 10 | 0.6953 |
| 10 % | scratch | template_cue | r2 | -0.0040 | 5 / 10 | 0.8457 |
| 10 % | scratch | template_cue | nrmse | +0.0015 | 5 / 10 | 0.6953 |
| 10 % | scratch | template_cue | residual_r_matched | +0.0527 | 9 / 10 | 0.0039 |
| 10 % | scratch | head floor (cue_phi) | r | +0.0002 | 4 / 10 | 0.6953 |
| 10 % | scratch | head floor (cue_phi) | r2 | -0.0142 | 4 / 10 | 0.4316 |
| 10 % | scratch | head floor (cue_phi) | nrmse | +0.0023 | 6 / 10 | 0.5566 |
| 10 % | scratch | head floor (cue_phi) | residual_r_matched | +0.0527 | 9 / 10 | 0.0039 |
| 10 % | lejepa_guided | template_cue | r | +0.0007 | 4 / 10 | 0.4316 |
| 10 % | lejepa_guided | template_cue | r2 | -0.0044 | 4 / 10 | 0.4922 |
| 10 % | lejepa_guided | template_cue | nrmse | +0.0016 | 6 / 10 | 0.4922 |
| 10 % | lejepa_guided | template_cue | residual_r_matched | +0.0619 | 10 / 10 | 0.0020 |
| 10 % | lejepa_guided | head floor (cue_phi) | r | +0.0024 | 3 / 10 | 0.4316 |
| 10 % | lejepa_guided | head floor (cue_phi) | r2 | -0.0145 | 3 / 10 | 0.2324 |
| 10 % | lejepa_guided | head floor (cue_phi) | nrmse | +0.0024 | 7 / 10 | 0.2324 |
| 10 % | lejepa_guided | head floor (cue_phi) | residual_r_matched | +0.0619 | 10 / 10 | 0.0020 |
| 25 % | scratch | template_cue | r | +0.0075 | 5 / 10 | 1.0000 |
| 25 % | scratch | template_cue | r2 | +0.0032 | 4 / 10 | 0.8457 |
| 25 % | scratch | template_cue | nrmse | -0.0013 | 6 / 10 | 1.0000 |
| 25 % | scratch | template_cue | residual_r_matched | +0.0940 | 10 / 10 | 0.0020 |
| 25 % | scratch | head floor (cue_phi) | r | +0.0081 | 5 / 10 | 0.8457 |
| 25 % | scratch | head floor (cue_phi) | r2 | -0.0045 | 4 / 10 | 0.5566 |
| 25 % | scratch | head floor (cue_phi) | nrmse | -0.0005 | 6 / 10 | 0.9219 |
| 25 % | scratch | head floor (cue_phi) | residual_r_matched | +0.0940 | 10 / 10 | 0.0020 |
| 25 % | lejepa_guided | template_cue | r | -0.0010 | 3 / 10 | 0.5566 |
| 25 % | lejepa_guided | template_cue | r2 | -0.0184 | 3 / 10 | 0.4316 |
| 25 % | lejepa_guided | template_cue | nrmse | +0.0040 | 7 / 10 | 0.5566 |
| 25 % | lejepa_guided | template_cue | residual_r_matched | +0.0883 | 10 / 10 | 0.0020 |
| 25 % | lejepa_guided | head floor (cue_phi) | r | -0.0004 | 3 / 10 | 0.6953 |
| 25 % | lejepa_guided | head floor (cue_phi) | r2 | -0.0261 | 3 / 10 | 0.1934 |
| 25 % | lejepa_guided | head floor (cue_phi) | nrmse | +0.0047 | 7 / 10 | 0.1934 |
| 25 % | lejepa_guided | head floor (cue_phi) | residual_r_matched | +0.0883 | 10 / 10 | 0.0020 |
| 50 % | scratch | template_cue | r | +0.0054 | 5 / 10 | 0.8457 |
| 50 % | scratch | template_cue | r2 | -0.0090 | 3 / 10 | 0.3223 |
| 50 % | scratch | template_cue | nrmse | +0.0014 | 7 / 10 | 0.3750 |
| 50 % | scratch | template_cue | residual_r_matched | +0.1070 | 10 / 10 | 0.0020 |
| 50 % | scratch | head floor (cue_phi) | r | +0.0061 | 4 / 10 | 0.9219 |
| 50 % | scratch | head floor (cue_phi) | r2 | -0.0138 | 3 / 10 | 0.2324 |
| 50 % | scratch | head floor (cue_phi) | nrmse | +0.0017 | 6 / 10 | 0.3750 |
| 50 % | scratch | head floor (cue_phi) | residual_r_matched | +0.1070 | 10 / 10 | 0.0020 |
| 50 % | lejepa_guided | template_cue | r | +0.0061 | 4 / 10 | 1.0000 |
| 50 % | lejepa_guided | template_cue | r2 | -0.0104 | 3 / 10 | 0.4922 |
| 50 % | lejepa_guided | template_cue | nrmse | +0.0015 | 7 / 10 | 0.5566 |
| 50 % | lejepa_guided | template_cue | residual_r_matched | +0.1050 | 10 / 10 | 0.0020 |
| 50 % | lejepa_guided | head floor (cue_phi) | r | +0.0069 | 4 / 10 | 1.0000 |
| 50 % | lejepa_guided | head floor (cue_phi) | r2 | -0.0153 | 3 / 10 | 0.3223 |
| 50 % | lejepa_guided | head floor (cue_phi) | nrmse | +0.0018 | 6 / 10 | 0.5566 |
| 50 % | lejepa_guided | head floor (cue_phi) | residual_r_matched | +0.1050 | 10 / 10 | 0.0020 |
| 100 % | scratch | template_cue | r | +0.0144 | 4 / 10 | 0.6953 |
| 100 % | scratch | template_cue | r2 | +0.0003 | 4 / 10 | 0.8457 |
| 100 % | scratch | template_cue | nrmse | -0.0017 | 6 / 10 | 0.9219 |
| 100 % | scratch | template_cue | residual_r_matched | +0.1308 | 10 / 10 | 0.0020 |
| 100 % | scratch | head floor (cue_phi) | r | +0.0131 | 4 / 10 | 0.6953 |
| 100 % | scratch | head floor (cue_phi) | r2 | -0.0036 | 4 / 10 | 0.7695 |
| 100 % | scratch | head floor (cue_phi) | nrmse | -0.0014 | 5 / 10 | 0.9219 |
| 100 % | scratch | head floor (cue_phi) | residual_r_matched | +0.1308 | 10 / 10 | 0.0020 |
| 100 % | lejepa_guided | template_cue | r | +0.0123 | 3 / 10 | 0.8457 |
| 100 % | lejepa_guided | template_cue | r2 | -0.0049 | 3 / 10 | 0.4922 |
| 100 % | lejepa_guided | template_cue | nrmse | -0.0001 | 7 / 10 | 0.6953 |
| 100 % | lejepa_guided | template_cue | residual_r_matched | +0.1214 | 10 / 10 | 0.0020 |
| 100 % | lejepa_guided | head floor (cue_phi) | r | +0.0111 | 3 / 10 | 0.9219 |
| 100 % | lejepa_guided | head floor (cue_phi) | r2 | -0.0089 | 3 / 10 | 0.4316 |
| 100 % | lejepa_guided | head floor (cue_phi) | nrmse | +0.0002 | 7 / 10 | 0.6250 |
| 100 % | lejepa_guided | head floor (cue_phi) | residual_r_matched | +0.1214 | 10 / 10 | 0.0020 |

## Figure

![score vs label fraction](score_vs_fraction.png)

Dashed / dotted lines: template_cue / head floor at 100 %; grey line: template_cue at each fraction (the floors use the same label subset). Error bars: SD over subjects.

## Limitations

- Two encoders only (scratch, lejepa_guided), hybrid input, fine-tune, proposed head (SSL-33).
- One label subset per fraction (fixed permutation, seed 0; nested and stratified by weight condition, SSL-34); decoder seeds cover decoder variation only, not subset variation.
- Inner-validation subjects keep all their lifts, so early stopping and learning-rate selection use full labels at every fraction.
- The 100 % point reuses Experiment 1 runs; their residual_r_matched is rescored from saved predictions (scripts/rescore_matched.py).
- One pretraining run of lejepa_guided; pretraining includes the unlabelled WAY-EEG-GAL recordings of every subject (design.md D1).
- EEG statistics per subject from its own unlabelled recording (transductive, D9).
