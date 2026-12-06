### A1. Experiment 1 (RQ1) and LaBraM rows

Source: `output/proposed-model/summary/experiment1/20261206-151620/` (summary.md; CSV files and the run list in config.yaml).

LOSO, 10 test subjects; subject scores averaged over decoder seeds, then mean / SD over subjects; `r_seed_sd`: SD over seeds of the aggregate. Paired tests: Wilcoxon signed-rank over subjects (two-sided), `n_pos` = subjects with a positive difference.

#### Configurations

| group    | setting   | branches   | encoder                 |   n_seeds |   r_mean |   r_sd |   r_seed_sd |   r2_mean |   nrmse_mean |   residual_r_matched_mean |   residual_r_matched_sd |   residual_r_specific_mean |   residual_r_specific_sd |   floor_r_mean |   headfloor_r_mean |
|:---------|:----------|:-----------|:------------------------|----------:|---------:|-------:|------------:|----------:|-------------:|--------------------------:|------------------------:|---------------------------:|-------------------------:|---------------:|-------------------:|
| in-domain | frozen    | hybrid     | lejepa_guided           |         3 |   0.8074 | 0.0696 |      0.0047 |    0.5141 |       0.2182 |                    0.0942 |                  0.0489 |                     0.1087 |                   0.0427 |         0.8027 |             0.8039 |
| in-domain | frozen    | hybrid     | lejepa_unguided         |         3 |   0.8099 | 0.0676 |      0.0015 |    0.5168 |       0.2178 |                    0.1005 |                  0.0458 |                     0.1153 |                   0.0389 |         0.8027 |             0.8039 |
| in-domain | frozen    | hybrid     | jepa_guided             |         3 |   0.8067 | 0.0696 |      0.002  |    0.5098 |       0.2191 |                    0.0996 |                  0.0545 |                     0.1099 |                   0.051  |         0.8027 |             0.8039 |
| in-domain | frozen    | hybrid     | jepa_unguided           |         3 |   0.8155 | 0.0699 |      0.0055 |    0.5248 |       0.2152 |                    0.1342 |                  0.0599 |                     0.1586 |                   0.0589 |         0.8027 |             0.8039 |
| in-domain | frozen    | hybrid     | mae                     |         3 |   0.8088 | 0.0668 |      0.0045 |    0.5124 |       0.2181 |                    0.11   |                  0.0557 |                     0.1301 |                   0.05   |         0.8027 |             0.8039 |
| in-domain | frozen    | hybrid     | random0                 |         3 |   0.8102 | 0.0713 |      0.001  |    0.5214 |       0.2168 |                    0.107  |                  0.0502 |                     0.1294 |                   0.044  |         0.8027 |             0.8039 |
| in-domain | frozen    | neural     | lejepa_guided           |         3 |   0.8051 | 0.0705 |      0.0011 |    0.5094 |       0.2193 |                    0.078  |                  0.039  |                     0.0843 |                   0.043  |         0.8027 |             0.8039 |
| in-domain | frozen    | neural     | lejepa_unguided         |         3 |   0.8074 | 0.0714 |      0.0041 |    0.5147 |       0.218  |                    0.0788 |                  0.0384 |                     0.0827 |                   0.0402 |         0.8027 |             0.8039 |
| in-domain | frozen    | neural     | jepa_guided             |         3 |   0.8029 | 0.0742 |      0.0031 |    0.5058 |       0.2205 |                    0.0514 |                  0.0427 |                     0.0508 |                   0.0564 |         0.8027 |             0.8039 |
| in-domain | frozen    | neural     | jepa_unguided           |         3 |   0.812  | 0.0677 |      0.0054 |    0.518  |       0.2169 |                    0.1195 |                  0.0527 |                     0.1396 |                   0.0528 |         0.8027 |             0.8039 |
| in-domain | frozen    | neural     | mae                     |         3 |   0.8078 | 0.0709 |      0.0068 |    0.5171 |       0.2172 |                    0.1029 |                  0.0502 |                     0.13   |                   0.0482 |         0.8027 |             0.8039 |
| in-domain | frozen    | neural     | random0                 |         3 |   0.808  | 0.0772 |      0.0025 |    0.5192 |       0.2175 |                    0.0752 |                  0.0404 |                     0.0898 |                   0.0504 |         0.8027 |             0.8039 |
| in-domain | frozen    | ocular     | noenc                   |         3 |   0.8045 | 0.0809 |      0.0067 |    0.5183 |       0.2182 |                    0.096  |                  0.0612 |                     0.1047 |                   0.0619 |         0.8027 |             0.8039 |
| in-domain | finetune  | hybrid     | lejepa_guided           |         3 |   0.815  | 0.0584 |      0.003  |    0.5195 |       0.2163 |                    0.1214 |                  0.0624 |                     0.1401 |                   0.0561 |         0.8027 |             0.8039 |
| in-domain | finetune  | hybrid     | lejepa_unguided         |         3 |   0.8148 | 0.063  |      0.002  |    0.5156 |       0.2167 |                    0.1243 |                  0.0578 |                     0.1427 |                   0.056  |         0.8027 |             0.8039 |
| in-domain | finetune  | hybrid     | jepa_unguided           |         3 |   0.82   | 0.0659 |      0.0052 |    0.5268 |       0.2137 |                    0.16   |                  0.0761 |                     0.1826 |                   0.0729 |         0.8027 |             0.8039 |
| in-domain | finetune  | hybrid     | mae                     |         3 |   0.819  | 0.0652 |      0.0045 |    0.5244 |       0.2144 |                    0.1472 |                  0.0657 |                     0.1754 |                   0.0643 |         0.8027 |             0.8039 |
| in-domain | finetune  | hybrid     | random0                 |         3 |   0.8171 | 0.0616 |      0.0052 |    0.5247 |       0.2148 |                    0.1308 |                  0.0547 |                     0.1494 |                   0.047  |         0.8027 |             0.8039 |
| in-domain | finetune  | neural     | lejepa_guided           |         3 |   0.8184 | 0.0613 |      0.0013 |    0.5267 |       0.2143 |                    0.1292 |                  0.0595 |                     0.1459 |                   0.061  |         0.8027 |             0.8039 |
| in-domain | finetune  | neural     | lejepa_unguided         |         3 |   0.8153 | 0.061  |      0.0007 |    0.5171 |       0.2166 |                    0.1275 |                  0.063  |                     0.1452 |                   0.0576 |         0.8027 |             0.8039 |
| in-domain | finetune  | neural     | jepa_unguided           |         3 |   0.8227 | 0.0632 |      0.0054 |    0.5329 |       0.212  |                    0.1623 |                  0.0759 |                     0.1893 |                   0.0769 |         0.8027 |             0.8039 |
| in-domain | finetune  | neural     | mae                     |         3 |   0.8161 | 0.0597 |      0.0068 |    0.5151 |       0.2167 |                    0.1439 |                  0.0741 |                     0.1642 |                   0.0676 |         0.8027 |             0.8039 |
| in-domain | finetune  | neural     | random0                 |         3 |   0.8203 | 0.0615 |      0.0046 |    0.5313 |       0.2131 |                    0.1377 |                  0.0581 |                     0.1644 |                   0.052  |         0.8027 |             0.8039 |
| external | frozen    | hybrid     | LaBraM         |         3 |   0.7688 | 0.0777 |      0.008  |    0.433  |       0.2372 |                    0.0627 |                  0.0474 |                     0.0827 |                   0.0472 |         0.8027 |             0.8039 |
| external | frozen    | hybrid     | LaBraM (random weights) |         3 |   0.8023 | 0.082  |      0.0037 |    0.5162 |       0.2182 |                    0.0982 |                  0.0542 |                     0.1127 |                   0.0496 |         0.8027 |             0.8039 |
| external | finetune  | hybrid     | LaBraM         |         1 |   0.8001 | 0.0811 |    nan      |    0.5013 |       0.2203 |                    0.1038 |                  0.0459 |                     0.1398 |                   0.0385 |         0.8027 |             0.8039 |

#### Paired comparisons (r, R2, NRMSE)

| comparison                        | a                                     | b                                     | metric   |   mean_diff |   sd_diff |   n_subjects |   n_pos |   p_wilcoxon |
|:----------------------------------|:--------------------------------------|:--------------------------------------|:---------|------------:|----------:|-------------:|--------:|-------------:|
| hybrid - ocular-only              | hybrid/finetune/external-labram       | ocular/frozen/noenc                   | r        |     -0.0044 |    0.0201 |           10 |       4 |       0.8457 |
| hybrid - ocular-only              | hybrid/finetune/external-labram       | ocular/frozen/noenc                   | r2       |     -0.017  |    0.0563 |           10 |       3 |       0.4316 |
| hybrid - ocular-only              | hybrid/finetune/external-labram       | ocular/frozen/noenc                   | nrmse    |      0.0021 |    0.0124 |           10 |       5 |       0.9219 |
| LaBraM - lejepa_guided            | hybrid/finetune/external-labram       | hybrid/finetune/lejepa_guided         | r        |     -0.015  |    0.0269 |           10 |       5 |       0.2754 |
| LaBraM - lejepa_guided            | hybrid/finetune/external-labram       | hybrid/finetune/lejepa_guided         | r2       |     -0.0182 |    0.0577 |           10 |       5 |       0.7695 |
| LaBraM - lejepa_guided            | hybrid/finetune/external-labram       | hybrid/finetune/lejepa_guided         | nrmse    |      0.004  |    0.0127 |           10 |       6 |       0.4922 |
| pretrained - scratch (fine-tune)  | hybrid/finetune/external-labram       | hybrid/finetune/random0               | r        |     -0.017  |    0.0322 |           10 |       5 |       0.2754 |
| pretrained - scratch (fine-tune)  | hybrid/finetune/external-labram       | hybrid/finetune/random0               | r2       |     -0.0234 |    0.0793 |           10 |       5 |       0.6953 |
| pretrained - scratch (fine-tune)  | hybrid/finetune/external-labram       | hybrid/finetune/random0               | nrmse    |      0.0055 |    0.0177 |           10 |       5 |       0.4922 |
| fine-tune - frozen                | hybrid/finetune/external-labram       | hybrid/frozen/external-labram         | r        |      0.0313 |    0.0589 |           10 |       8 |       0.1055 |
| fine-tune - frozen                | hybrid/finetune/external-labram       | hybrid/frozen/external-labram         | r2       |      0.0683 |    0.1608 |           10 |       7 |       0.3223 |
| fine-tune - frozen                | hybrid/finetune/external-labram       | hybrid/frozen/external-labram         | nrmse    |     -0.0169 |    0.035  |           10 |       3 |       0.1602 |
| hybrid - ocular-only              | hybrid/finetune/jepa_unguided         | ocular/frozen/noenc                   | r        |      0.0155 |    0.0235 |           10 |       7 |       0.1309 |
| hybrid - ocular-only              | hybrid/finetune/jepa_unguided         | ocular/frozen/noenc                   | r2       |      0.0085 |    0.0453 |           10 |       5 |       0.4922 |
| hybrid - ocular-only              | hybrid/finetune/jepa_unguided         | ocular/frozen/noenc                   | nrmse    |     -0.0044 |    0.0101 |           10 |       4 |       0.1934 |
| pretrained - scratch (fine-tune)  | hybrid/finetune/jepa_unguided         | hybrid/finetune/random0               | r        |      0.0029 |    0.0092 |           10 |       6 |       0.5566 |
| pretrained - scratch (fine-tune)  | hybrid/finetune/jepa_unguided         | hybrid/finetune/random0               | r2       |      0.0021 |    0.0247 |           10 |       4 |       0.9219 |
| pretrained - scratch (fine-tune)  | hybrid/finetune/jepa_unguided         | hybrid/finetune/random0               | nrmse    |     -0.001  |    0.0052 |           10 |       6 |       0.8457 |
| fine-tune - frozen                | hybrid/finetune/jepa_unguided         | hybrid/frozen/jepa_unguided           | r        |      0.0044 |    0.0098 |           10 |       6 |       0.1934 |
| fine-tune - frozen                | hybrid/finetune/jepa_unguided         | hybrid/frozen/jepa_unguided           | r2       |      0.002  |    0.0219 |           10 |       6 |       0.9219 |
| fine-tune - frozen                | hybrid/finetune/jepa_unguided         | hybrid/frozen/jepa_unguided           | nrmse    |     -0.0014 |    0.0049 |           10 |       4 |       0.375  |
| hybrid - ocular-only              | hybrid/finetune/lejepa_guided         | ocular/frozen/noenc                   | r        |      0.0105 |    0.0284 |           10 |       5 |       0.5566 |
| hybrid - ocular-only              | hybrid/finetune/lejepa_guided         | ocular/frozen/noenc                   | r2       |      0.0012 |    0.0477 |           10 |       5 |       0.7695 |
| hybrid - ocular-only              | hybrid/finetune/lejepa_guided         | ocular/frozen/noenc                   | nrmse    |     -0.0018 |    0.0096 |           10 |       5 |       1      |
| pretrained - scratch (fine-tune)  | hybrid/finetune/lejepa_guided         | hybrid/finetune/random0               | r        |     -0.0021 |    0.0136 |           10 |       4 |       0.625  |
| pretrained - scratch (fine-tune)  | hybrid/finetune/lejepa_guided         | hybrid/finetune/random0               | r2       |     -0.0052 |    0.0286 |           10 |       5 |       0.6953 |
| pretrained - scratch (fine-tune)  | hybrid/finetune/lejepa_guided         | hybrid/finetune/random0               | nrmse    |      0.0016 |    0.0064 |           10 |       6 |       0.375  |
| fine-tune - frozen                | hybrid/finetune/lejepa_guided         | hybrid/frozen/lejepa_guided           | r        |      0.0076 |    0.0157 |           10 |       7 |       0.2324 |
| fine-tune - frozen                | hybrid/finetune/lejepa_guided         | hybrid/frozen/lejepa_guided           | r2       |      0.0053 |    0.0227 |           10 |       6 |       0.5566 |
| fine-tune - frozen                | hybrid/finetune/lejepa_guided         | hybrid/frozen/lejepa_guided           | nrmse    |     -0.0019 |    0.005  |           10 |       4 |       0.2754 |
| hybrid - ocular-only              | hybrid/finetune/lejepa_unguided       | ocular/frozen/noenc                   | r        |      0.0104 |    0.0234 |           10 |       6 |       0.2754 |
| hybrid - ocular-only              | hybrid/finetune/lejepa_unguided       | ocular/frozen/noenc                   | r2       |     -0.0027 |    0.039  |           10 |       6 |       0.9219 |
| hybrid - ocular-only              | hybrid/finetune/lejepa_unguided       | ocular/frozen/noenc                   | nrmse    |     -0.0015 |    0.0086 |           10 |       4 |       0.7695 |
| pretrained - scratch (fine-tune)  | hybrid/finetune/lejepa_unguided       | hybrid/finetune/random0               | r        |     -0.0022 |    0.0077 |           10 |       2 |       0.1309 |
| pretrained - scratch (fine-tune)  | hybrid/finetune/lejepa_unguided       | hybrid/finetune/random0               | r2       |     -0.0091 |    0.0226 |           10 |       3 |       0.1309 |
| pretrained - scratch (fine-tune)  | hybrid/finetune/lejepa_unguided       | hybrid/finetune/random0               | nrmse    |      0.0019 |    0.0049 |           10 |       8 |       0.1309 |
| fine-tune - frozen                | hybrid/finetune/lejepa_unguided       | hybrid/frozen/lejepa_unguided         | r        |      0.0049 |    0.012  |           10 |       7 |       0.2754 |
| fine-tune - frozen                | hybrid/finetune/lejepa_unguided       | hybrid/frozen/lejepa_unguided         | r2       |     -0.0012 |    0.0272 |           10 |       6 |       0.8457 |
| fine-tune - frozen                | hybrid/finetune/lejepa_unguided       | hybrid/frozen/lejepa_unguided         | nrmse    |     -0.0011 |    0.0061 |           10 |       4 |       0.9219 |
| hybrid - ocular-only              | hybrid/finetune/mae                   | ocular/frozen/noenc                   | r        |      0.0145 |    0.026  |           10 |       5 |       0.2324 |
| hybrid - ocular-only              | hybrid/finetune/mae                   | ocular/frozen/noenc                   | r2       |      0.0061 |    0.0535 |           10 |       5 |       0.8457 |
| hybrid - ocular-only              | hybrid/finetune/mae                   | ocular/frozen/noenc                   | nrmse    |     -0.0037 |    0.0119 |           10 |       5 |       0.2324 |
| pretrained - scratch (fine-tune)  | hybrid/finetune/mae                   | hybrid/finetune/random0               | r        |      0.0019 |    0.0063 |           10 |       6 |       0.625  |
| pretrained - scratch (fine-tune)  | hybrid/finetune/mae                   | hybrid/finetune/random0               | r2       |     -0.0003 |    0.0168 |           10 |       5 |       1      |
| pretrained - scratch (fine-tune)  | hybrid/finetune/mae                   | hybrid/finetune/random0               | nrmse    |     -0.0004 |    0.0038 |           10 |       5 |       0.7695 |
| fine-tune - frozen                | hybrid/finetune/mae                   | hybrid/frozen/mae                     | r        |      0.0102 |    0.0209 |           10 |       6 |       0.2754 |
| fine-tune - frozen                | hybrid/finetune/mae                   | hybrid/frozen/mae                     | r2       |      0.012  |    0.0572 |           10 |       5 |       1      |
| fine-tune - frozen                | hybrid/finetune/mae                   | hybrid/frozen/mae                     | nrmse    |     -0.0037 |    0.013  |           10 |       4 |       0.5566 |
| hybrid - ocular-only              | hybrid/finetune/random0               | ocular/frozen/noenc                   | r        |      0.0126 |    0.0264 |           10 |       5 |       0.2324 |
| hybrid - ocular-only              | hybrid/finetune/random0               | ocular/frozen/noenc                   | r2       |      0.0064 |    0.0519 |           10 |       5 |       1      |
| hybrid - ocular-only              | hybrid/finetune/random0               | ocular/frozen/noenc                   | nrmse    |     -0.0034 |    0.0109 |           10 |       5 |       0.3223 |
| fine-tune - frozen                | hybrid/finetune/random0               | hybrid/frozen/random0                 | r        |      0.0069 |    0.0151 |           10 |       6 |       0.1602 |
| fine-tune - frozen                | hybrid/finetune/random0               | hybrid/frozen/random0                 | r2       |      0.0034 |    0.0342 |           10 |       3 |       0.9219 |
| fine-tune - frozen                | hybrid/finetune/random0               | hybrid/frozen/random0                 | nrmse    |     -0.002  |    0.0073 |           10 |       4 |       0.625  |
| hybrid - ocular-only              | hybrid/frozen/external-labram         | ocular/frozen/noenc                   | r        |     -0.0357 |    0.0516 |           10 |       2 |       0.0371 |
| hybrid - ocular-only              | hybrid/frozen/external-labram         | ocular/frozen/noenc                   | r2       |     -0.0853 |    0.1373 |           10 |       3 |       0.0488 |
| hybrid - ocular-only              | hybrid/frozen/external-labram         | ocular/frozen/noenc                   | nrmse    |      0.0191 |    0.0291 |           10 |       7 |       0.0488 |
| pretrained - random-init (frozen) | hybrid/frozen/external-labram         | hybrid/frozen/LaBraM (random weights) | r        |     -0.0335 |    0.0539 |           10 |       3 |       0.0488 |
| pretrained - random-init (frozen) | hybrid/frozen/external-labram         | hybrid/frozen/LaBraM (random weights) | r2       |     -0.0832 |    0.1428 |           10 |       1 |       0.0195 |
| pretrained - random-init (frozen) | hybrid/frozen/external-labram         | hybrid/frozen/LaBraM (random weights) | nrmse    |      0.019  |    0.0308 |           10 |       9 |       0.0195 |
| LaBraM - lejepa_guided            | hybrid/frozen/external-labram         | hybrid/frozen/lejepa_guided           | r        |     -0.0387 |    0.0507 |           10 |       3 |       0.0371 |
| LaBraM - lejepa_guided            | hybrid/frozen/external-labram         | hybrid/frozen/lejepa_guided           | r2       |     -0.0811 |    0.1317 |           10 |       2 |       0.0371 |
| LaBraM - lejepa_guided            | hybrid/frozen/external-labram         | hybrid/frozen/lejepa_guided           | nrmse    |      0.019  |    0.028  |           10 |       8 |       0.0137 |
| hybrid - ocular-only              | hybrid/frozen/LaBraM (random weights) | ocular/frozen/noenc                   | r        |     -0.0022 |    0.0117 |           10 |       4 |       0.625  |
| hybrid - ocular-only              | hybrid/frozen/LaBraM (random weights) | ocular/frozen/noenc                   | r2       |     -0.0021 |    0.026  |           10 |       4 |       0.9219 |
| hybrid - ocular-only              | hybrid/frozen/LaBraM (random weights) | ocular/frozen/noenc                   | nrmse    |      0.0001 |    0.006  |           10 |       6 |       0.9219 |
| hybrid - ocular-only              | hybrid/frozen/jepa_guided             | ocular/frozen/noenc                   | r        |      0.0022 |    0.0174 |           10 |       5 |       0.8457 |
| hybrid - ocular-only              | hybrid/frozen/jepa_guided             | ocular/frozen/noenc                   | r2       |     -0.0085 |    0.0288 |           10 |       3 |       0.3223 |
| hybrid - ocular-only              | hybrid/frozen/jepa_guided             | ocular/frozen/noenc                   | nrmse    |      0.001  |    0.0065 |           10 |       6 |       0.625  |
| pretrained - random-init (frozen) | hybrid/frozen/jepa_guided             | hybrid/frozen/random0                 | r        |     -0.0034 |    0.0064 |           10 |       3 |       0.1934 |
| pretrained - random-init (frozen) | hybrid/frozen/jepa_guided             | hybrid/frozen/random0                 | r2       |     -0.0116 |    0.0155 |           10 |       2 |       0.0488 |
| pretrained - random-init (frozen) | hybrid/frozen/jepa_guided             | hybrid/frozen/random0                 | nrmse    |      0.0024 |    0.0037 |           10 |       8 |       0.084  |
| hybrid - ocular-only              | hybrid/frozen/jepa_unguided           | ocular/frozen/noenc                   | r        |      0.0111 |    0.0155 |           10 |       6 |       0.084  |
| hybrid - ocular-only              | hybrid/frozen/jepa_unguided           | ocular/frozen/noenc                   | r2       |      0.0065 |    0.0336 |           10 |       5 |       0.625  |
| hybrid - ocular-only              | hybrid/frozen/jepa_unguided           | ocular/frozen/noenc                   | nrmse    |     -0.003  |    0.0071 |           10 |       4 |       0.3223 |
| pretrained - random-init (frozen) | hybrid/frozen/jepa_unguided           | hybrid/frozen/random0                 | r        |      0.0054 |    0.0121 |           10 |       7 |       0.2324 |
| pretrained - random-init (frozen) | hybrid/frozen/jepa_unguided           | hybrid/frozen/random0                 | r2       |      0.0034 |    0.0266 |           10 |       5 |       0.7695 |
| pretrained - random-init (frozen) | hybrid/frozen/jepa_unguided           | hybrid/frozen/random0                 | nrmse    |     -0.0016 |    0.0061 |           10 |       5 |       0.625  |
| hybrid - ocular-only              | hybrid/frozen/lejepa_guided           | ocular/frozen/noenc                   | r        |      0.003  |    0.0179 |           10 |       5 |       0.8457 |
| hybrid - ocular-only              | hybrid/frozen/lejepa_guided           | ocular/frozen/noenc                   | r2       |     -0.0042 |    0.0354 |           10 |       4 |       0.5566 |
| hybrid - ocular-only              | hybrid/frozen/lejepa_guided           | ocular/frozen/noenc                   | nrmse    |      0.0001 |    0.0076 |           10 |       5 |       0.8457 |
| pretrained - random-init (frozen) | hybrid/frozen/lejepa_guided           | hybrid/frozen/random0                 | r        |     -0.0027 |    0.0066 |           10 |       2 |       0.1934 |
| pretrained - random-init (frozen) | hybrid/frozen/lejepa_guided           | hybrid/frozen/random0                 | r2       |     -0.0072 |    0.017  |           10 |       3 |       0.2754 |
| pretrained - random-init (frozen) | hybrid/frozen/lejepa_guided           | hybrid/frozen/random0                 | nrmse    |      0.0014 |    0.0037 |           10 |       7 |       0.2754 |
| hybrid - ocular-only              | hybrid/frozen/lejepa_unguided         | ocular/frozen/noenc                   | r        |      0.0054 |    0.0207 |           10 |       5 |       0.7695 |
| hybrid - ocular-only              | hybrid/frozen/lejepa_unguided         | ocular/frozen/noenc                   | r2       |     -0.0015 |    0.0467 |           10 |       4 |       0.7695 |
| hybrid - ocular-only              | hybrid/frozen/lejepa_unguided         | ocular/frozen/noenc                   | nrmse    |     -0.0004 |    0.0099 |           10 |       5 |       1      |
| pretrained - random-init (frozen) | hybrid/frozen/lejepa_unguided         | hybrid/frozen/random0                 | r        |     -0.0003 |    0.0079 |           10 |       5 |       0.9219 |
| pretrained - random-init (frozen) | hybrid/frozen/lejepa_unguided         | hybrid/frozen/random0                 | r2       |     -0.0046 |    0.0225 |           10 |       4 |       0.375  |
| pretrained - random-init (frozen) | hybrid/frozen/lejepa_unguided         | hybrid/frozen/random0                 | nrmse    |      0.001  |    0.0045 |           10 |       7 |       0.3223 |
| hybrid - ocular-only              | hybrid/frozen/mae                     | ocular/frozen/noenc                   | r        |      0.0043 |    0.0239 |           10 |       5 |       0.625  |
| hybrid - ocular-only              | hybrid/frozen/mae                     | ocular/frozen/noenc                   | r2       |     -0.0059 |    0.0546 |           10 |       5 |       0.6953 |
| hybrid - ocular-only              | hybrid/frozen/mae                     | ocular/frozen/noenc                   | nrmse    |     -0      |    0.0115 |           10 |       5 |       1      |
| pretrained - random-init (frozen) | hybrid/frozen/mae                     | hybrid/frozen/random0                 | r        |     -0.0014 |    0.0155 |           10 |       4 |       0.6953 |
| pretrained - random-init (frozen) | hybrid/frozen/mae                     | hybrid/frozen/random0                 | r2       |     -0.009  |    0.0354 |           10 |       5 |       0.8457 |
| pretrained - random-init (frozen) | hybrid/frozen/mae                     | hybrid/frozen/random0                 | nrmse    |      0.0014 |    0.0073 |           10 |       5 |       0.9219 |
| hybrid - ocular-only              | hybrid/frozen/random0                 | ocular/frozen/noenc                   | r        |      0.0057 |    0.0172 |           10 |       5 |       0.375  |
| hybrid - ocular-only              | hybrid/frozen/random0                 | ocular/frozen/noenc                   | r2       |      0.0031 |    0.0297 |           10 |       5 |       0.6953 |
| hybrid - ocular-only              | hybrid/frozen/random0                 | ocular/frozen/noenc                   | nrmse    |     -0.0014 |    0.007  |           10 |       5 |       0.4922 |
| pretrained - scratch (fine-tune)  | neural/finetune/jepa_unguided         | neural/finetune/random0               | r        |      0.0024 |    0.0135 |           10 |       5 |       0.9219 |
| pretrained - scratch (fine-tune)  | neural/finetune/jepa_unguided         | neural/finetune/random0               | r2       |      0.0017 |    0.0339 |           10 |       5 |       1      |
| pretrained - scratch (fine-tune)  | neural/finetune/jepa_unguided         | neural/finetune/random0               | nrmse    |     -0.0011 |    0.0075 |           10 |       5 |       0.7695 |
| fine-tune - frozen                | neural/finetune/jepa_unguided         | neural/frozen/jepa_unguided           | r        |      0.0106 |    0.0198 |           10 |       7 |       0.1602 |
| fine-tune - frozen                | neural/finetune/jepa_unguided         | neural/frozen/jepa_unguided           | r2       |      0.0149 |    0.0438 |           10 |       8 |       0.2324 |
| fine-tune - frozen                | neural/finetune/jepa_unguided         | neural/frozen/jepa_unguided           | nrmse    |     -0.005  |    0.0106 |           10 |       2 |       0.1934 |
| pretrained - scratch (fine-tune)  | neural/finetune/lejepa_guided         | neural/finetune/random0               | r        |     -0.0019 |    0.0097 |           10 |       2 |       0.1934 |
| pretrained - scratch (fine-tune)  | neural/finetune/lejepa_guided         | neural/finetune/random0               | r2       |     -0.0045 |    0.0183 |           10 |       3 |       0.2754 |
| pretrained - scratch (fine-tune)  | neural/finetune/lejepa_guided         | neural/finetune/random0               | nrmse    |      0.0012 |    0.0047 |           10 |       7 |       0.2324 |
| fine-tune - frozen                | neural/finetune/lejepa_guided         | neural/frozen/lejepa_guided           | r        |      0.0134 |    0.017  |           10 |       7 |       0.0273 |
| fine-tune - frozen                | neural/finetune/lejepa_guided         | neural/frozen/lejepa_guided           | r2       |      0.0173 |    0.0401 |           10 |       7 |       0.2754 |
| fine-tune - frozen                | neural/finetune/lejepa_guided         | neural/frozen/lejepa_guided           | nrmse    |     -0.005  |    0.009  |           10 |       3 |       0.084  |
| pretrained - scratch (fine-tune)  | neural/finetune/lejepa_unguided       | neural/finetune/random0               | r        |     -0.005  |    0.0103 |           10 |       4 |       0.1602 |
| pretrained - scratch (fine-tune)  | neural/finetune/lejepa_unguided       | neural/finetune/random0               | r2       |     -0.0141 |    0.0271 |           10 |       4 |       0.375  |
| pretrained - scratch (fine-tune)  | neural/finetune/lejepa_unguided       | neural/finetune/random0               | nrmse    |      0.0035 |    0.0063 |           10 |       7 |       0.375  |
| fine-tune - frozen                | neural/finetune/lejepa_unguided       | neural/frozen/lejepa_unguided         | r        |      0.0079 |    0.0186 |           10 |       7 |       0.2754 |
| fine-tune - frozen                | neural/finetune/lejepa_unguided       | neural/frozen/lejepa_unguided         | r2       |      0.0024 |    0.0355 |           10 |       7 |       0.6953 |
| fine-tune - frozen                | neural/finetune/lejepa_unguided       | neural/frozen/lejepa_unguided         | nrmse    |     -0.0014 |    0.008  |           10 |       3 |       0.5566 |
| pretrained - scratch (fine-tune)  | neural/finetune/mae                   | neural/finetune/random0               | r        |     -0.0041 |    0.0063 |           10 |       2 |       0.0371 |
| pretrained - scratch (fine-tune)  | neural/finetune/mae                   | neural/finetune/random0               | r2       |     -0.0162 |    0.0201 |           10 |       1 |       0.0195 |
| pretrained - scratch (fine-tune)  | neural/finetune/mae                   | neural/finetune/random0               | nrmse    |      0.0036 |    0.0045 |           10 |       9 |       0.0273 |
| fine-tune - frozen                | neural/finetune/mae                   | neural/frozen/mae                     | r        |      0.0084 |    0.0183 |           10 |       6 |       0.2324 |
| fine-tune - frozen                | neural/finetune/mae                   | neural/frozen/mae                     | r2       |     -0.002  |    0.0359 |           10 |       4 |       0.7695 |
| fine-tune - frozen                | neural/finetune/mae                   | neural/frozen/mae                     | nrmse    |     -0.0005 |    0.0082 |           10 |       6 |       1      |
| fine-tune - frozen                | neural/finetune/random0               | neural/frozen/random0                 | r        |      0.0122 |    0.0194 |           10 |       7 |       0.1055 |
| fine-tune - frozen                | neural/finetune/random0               | neural/frozen/random0                 | r2       |      0.0121 |    0.0384 |           10 |       5 |       0.6953 |
| fine-tune - frozen                | neural/finetune/random0               | neural/frozen/random0                 | nrmse    |     -0.0044 |    0.0081 |           10 |       4 |       0.1934 |
| pretrained - random-init (frozen) | neural/frozen/jepa_guided             | neural/frozen/random0                 | r        |     -0.0052 |    0.0082 |           10 |       3 |       0.084  |
| pretrained - random-init (frozen) | neural/frozen/jepa_guided             | neural/frozen/random0                 | r2       |     -0.0134 |    0.021  |           10 |       3 |       0.0645 |
| pretrained - random-init (frozen) | neural/frozen/jepa_guided             | neural/frozen/random0                 | nrmse    |      0.0031 |    0.0045 |           10 |       7 |       0.084  |
| pretrained - random-init (frozen) | neural/frozen/jepa_unguided           | neural/frozen/random0                 | r        |      0.004  |    0.0171 |           10 |       7 |       0.5566 |
| pretrained - random-init (frozen) | neural/frozen/jepa_unguided           | neural/frozen/random0                 | r2       |     -0.0011 |    0.0322 |           10 |       5 |       1      |
| pretrained - random-init (frozen) | neural/frozen/jepa_unguided           | neural/frozen/random0                 | nrmse    |     -0.0005 |    0.0069 |           10 |       5 |       0.9219 |
| pretrained - random-init (frozen) | neural/frozen/lejepa_guided           | neural/frozen/random0                 | r        |     -0.003  |    0.0119 |           10 |       3 |       0.2754 |
| pretrained - random-init (frozen) | neural/frozen/lejepa_guided           | neural/frozen/random0                 | r2       |     -0.0097 |    0.0265 |           10 |       2 |       0.1309 |
| pretrained - random-init (frozen) | neural/frozen/lejepa_guided           | neural/frozen/random0                 | nrmse    |      0.0018 |    0.0053 |           10 |       8 |       0.1934 |
| pretrained - random-init (frozen) | neural/frozen/lejepa_unguided         | neural/frozen/random0                 | r        |     -0.0007 |    0.0113 |           10 |       4 |       0.8457 |
| pretrained - random-init (frozen) | neural/frozen/lejepa_unguided         | neural/frozen/random0                 | r2       |     -0.0045 |    0.0298 |           10 |       4 |       0.4922 |
| pretrained - random-init (frozen) | neural/frozen/lejepa_unguided         | neural/frozen/random0                 | nrmse    |      0.0005 |    0.0058 |           10 |       6 |       0.5566 |
| pretrained - random-init (frozen) | neural/frozen/mae                     | neural/frozen/random0                 | r        |     -0.0003 |    0.0126 |           10 |       6 |       0.8457 |
| pretrained - random-init (frozen) | neural/frozen/mae                     | neural/frozen/random0                 | r2       |     -0.0021 |    0.0247 |           10 |       4 |       0.625  |
| pretrained - random-init (frozen) | neural/frozen/mae                     | neural/frozen/random0                 | nrmse    |     -0.0002 |    0.0057 |           10 |       4 |       0.9219 |

#### Paired comparisons, trial-specific (SSL-27)

A trial-specific difference is a finding only if p < 0.05 on residual_r_matched (Wilcoxon, uncorrected); significant on residual_r_specific only reads 'not shown'. Matched values for older runs from output/proposed-model/rescoring/matched/20261126-083428.

| comparison                        | a                                     |   mean_diff_matched |   mean_diff_rrs |   n_pos_matched |   n_pos_rrs |   p_wilcoxon_matched |   p_wilcoxon_rrs | reading_rrs   | reading_matched   | changed   |
|:----------------------------------|:--------------------------------------|--------------------:|----------------:|----------------:|------------:|---------------------:|-----------------:|:--------------|:------------------|:----------|
| LaBraM - lejepa_guided            | hybrid/finetune/external-labram       |             -0.0175 |         -0.0003 |               3 |           5 |               0.3223 |           0.9219 | not shown     | not shown         | False     |
| LaBraM - lejepa_guided            | hybrid/frozen/external-labram         |             -0.0315 |         -0.026  |               0 |           1 |               0.002  |           0.0059 | finding (-)   | finding (-)       | False     |
| fine-tune - frozen                | hybrid/finetune/external-labram       |              0.0411 |          0.0572 |               9 |           9 |               0.0098 |           0.0098 | finding (+)   | finding (+)       | False     |
| fine-tune - frozen                | hybrid/finetune/jepa_unguided         |              0.0258 |          0.024  |               8 |           7 |               0.0195 |           0.0371 | finding (+)   | finding (+)       | False     |
| fine-tune - frozen                | hybrid/finetune/lejepa_guided         |              0.0271 |          0.0315 |              10 |           8 |               0.002  |           0.0098 | finding (+)   | finding (+)       | False     |
| fine-tune - frozen                | hybrid/finetune/lejepa_unguided       |              0.0238 |          0.0274 |               9 |           9 |               0.0098 |           0.0098 | finding (+)   | finding (+)       | False     |
| fine-tune - frozen                | hybrid/finetune/mae                   |              0.0373 |          0.0453 |               9 |           9 |               0.0059 |           0.0137 | finding (+)   | finding (+)       | False     |
| fine-tune - frozen                | hybrid/finetune/random0               |              0.0237 |          0.02   |               7 |           7 |               0.0645 |           0.1934 | not shown     | not shown         | False     |
| fine-tune - frozen                | neural/finetune/jepa_unguided         |              0.0428 |          0.0497 |               9 |           9 |               0.0039 |           0.0059 | finding (+)   | finding (+)       | False     |
| fine-tune - frozen                | neural/finetune/lejepa_guided         |              0.0512 |          0.0616 |              10 |          10 |               0.002  |           0.002  | finding (+)   | finding (+)       | False     |
| fine-tune - frozen                | neural/finetune/lejepa_unguided       |              0.0487 |          0.0626 |              10 |          10 |               0.002  |           0.002  | finding (+)   | finding (+)       | False     |
| fine-tune - frozen                | neural/finetune/mae                   |              0.041  |          0.0343 |               9 |           9 |               0.0039 |           0.0371 | finding (+)   | finding (+)       | False     |
| fine-tune - frozen                | neural/finetune/random0               |              0.0625 |          0.0746 |              10 |          10 |               0.002  |           0.002  | finding (+)   | finding (+)       | False     |
| hybrid - ocular-only              | hybrid/finetune/external-labram       |              0.0078 |          0.0351 |               4 |           6 |               0.9219 |           0.2324 | not shown     | not shown         | False     |
| hybrid - ocular-only              | hybrid/finetune/jepa_unguided         |              0.064  |          0.0779 |               9 |           9 |               0.0039 |           0.0059 | finding (+)   | finding (+)       | False     |
| hybrid - ocular-only              | hybrid/finetune/lejepa_guided         |              0.0253 |          0.0354 |               6 |           9 |               0.1934 |           0.0371 | finding (+)   | not shown         | True      |
| hybrid - ocular-only              | hybrid/finetune/lejepa_unguided       |              0.0283 |          0.0379 |               7 |           8 |               0.0488 |           0.0645 | not shown     | finding (+)       | True      |
| hybrid - ocular-only              | hybrid/finetune/mae                   |              0.0512 |          0.0707 |               8 |           9 |               0.0137 |           0.0059 | finding (+)   | finding (+)       | False     |
| hybrid - ocular-only              | hybrid/finetune/random0               |              0.0347 |          0.0447 |               8 |           8 |               0.0098 |           0.0371 | finding (+)   | finding (+)       | False     |
| hybrid - ocular-only              | hybrid/frozen/external-labram         |             -0.0334 |         -0.022  |               2 |           3 |               0.0098 |           0.375  | not shown     | finding (-)       | True      |
| hybrid - ocular-only              | hybrid/frozen/LaBraM (random weights) |              0.0022 |          0.008  |               4 |           5 |               0.9219 |           0.6953 | not shown     | not shown         | False     |
| hybrid - ocular-only              | hybrid/frozen/jepa_guided             |              0.0035 |          0.0051 |               5 |           5 |               0.7695 |           0.625  | not shown     | not shown         | False     |
| hybrid - ocular-only              | hybrid/frozen/jepa_unguided           |              0.0382 |          0.0538 |               8 |           9 |               0.0098 |           0.0137 | finding (+)   | finding (+)       | False     |
| hybrid - ocular-only              | hybrid/frozen/lejepa_guided           |             -0.0018 |          0.0039 |               4 |           4 |               0.8457 |           1      | not shown     | not shown         | False     |
| hybrid - ocular-only              | hybrid/frozen/lejepa_unguided         |              0.0045 |          0.0106 |               5 |           5 |               0.8457 |           0.6953 | not shown     | not shown         | False     |
| hybrid - ocular-only              | hybrid/frozen/mae                     |              0.0139 |          0.0254 |               5 |           6 |               0.375  |           0.1934 | not shown     | not shown         | False     |
| hybrid - ocular-only              | hybrid/frozen/random0                 |              0.011  |          0.0247 |               7 |           7 |               0.375  |           0.1934 | not shown     | not shown         | False     |
| pretrained - random-init (frozen) | hybrid/frozen/external-labram         |             -0.0355 |         -0.03   |               0 |           2 |               0.002  |           0.0371 | finding (-)   | finding (-)       | False     |
| pretrained - random-init (frozen) | hybrid/frozen/jepa_guided             |             -0.0075 |         -0.0195 |               3 |           3 |               0.1602 |           0.084  | not shown     | not shown         | False     |
| pretrained - random-init (frozen) | hybrid/frozen/jepa_unguided           |              0.0272 |          0.0292 |               9 |           9 |               0.0195 |           0.0137 | finding (+)   | finding (+)       | False     |
| pretrained - random-init (frozen) | hybrid/frozen/lejepa_guided           |             -0.0128 |         -0.0207 |               2 |           3 |               0.0488 |           0.0273 | finding (-)   | finding (-)       | False     |
| pretrained - random-init (frozen) | hybrid/frozen/lejepa_unguided         |             -0.0065 |         -0.0141 |               3 |           2 |               0.4316 |           0.1309 | not shown     | not shown         | False     |
| pretrained - random-init (frozen) | hybrid/frozen/mae                     |              0.0029 |          0.0007 |               4 |           3 |               0.7695 |           0.625  | not shown     | not shown         | False     |
| pretrained - random-init (frozen) | neural/frozen/jepa_guided             |             -0.0239 |         -0.039  |               1 |           2 |               0.0645 |           0.0273 | finding (-)   | not shown         | True      |
| pretrained - random-init (frozen) | neural/frozen/jepa_unguided           |              0.0442 |          0.0498 |               9 |          10 |               0.0039 |           0.002  | finding (+)   | finding (+)       | False     |
| pretrained - random-init (frozen) | neural/frozen/lejepa_guided           |              0.0028 |         -0.0055 |               6 |           5 |               0.5566 |           0.6953 | not shown     | not shown         | False     |
| pretrained - random-init (frozen) | neural/frozen/lejepa_unguided         |              0.0036 |         -0.0071 |               5 |           4 |               0.9219 |           0.4922 | not shown     | not shown         | False     |
| pretrained - random-init (frozen) | neural/frozen/mae                     |              0.0277 |          0.0402 |               8 |          10 |               0.0098 |           0.002  | finding (+)   | finding (+)       | False     |
| pretrained - scratch (fine-tune)  | hybrid/finetune/external-labram       |             -0.027  |         -0.0096 |               3 |           4 |               0.084  |           0.4922 | not shown     | not shown         | False     |
| pretrained - scratch (fine-tune)  | hybrid/finetune/jepa_unguided         |              0.0292 |          0.0332 |               9 |           8 |               0.0039 |           0.0098 | finding (+)   | finding (+)       | False     |
| pretrained - scratch (fine-tune)  | hybrid/finetune/lejepa_guided         |             -0.0094 |         -0.0093 |               3 |           4 |               0.1934 |           0.3223 | not shown     | not shown         | False     |
| pretrained - scratch (fine-tune)  | hybrid/finetune/lejepa_unguided       |             -0.0065 |         -0.0067 |               4 |           4 |               0.2324 |           0.4922 | not shown     | not shown         | False     |
| pretrained - scratch (fine-tune)  | hybrid/finetune/mae                   |              0.0165 |          0.026  |               8 |           9 |               0.0645 |           0.0273 | finding (+)   | not shown         | True      |
| pretrained - scratch (fine-tune)  | neural/finetune/jepa_unguided         |              0.0246 |          0.0248 |               7 |           7 |               0.0273 |           0.1055 | not shown     | finding (+)       | True      |
| pretrained - scratch (fine-tune)  | neural/finetune/lejepa_guided         |             -0.0085 |         -0.0185 |               2 |           4 |               0.1934 |           0.1055 | not shown     | not shown         | False     |
| pretrained - scratch (fine-tune)  | neural/finetune/lejepa_unguided       |             -0.0102 |         -0.0192 |               3 |           2 |               0.1602 |           0.0645 | not shown     | not shown         | False     |
| pretrained - scratch (fine-tune)  | neural/finetune/mae                   |              0.0062 |         -0.0002 |               6 |           4 |               0.6953 |           1      | not shown     | not shown         | False     |

##### Readings that change (6 of 47)

| comparison                        | a                               |   mean_diff_matched |   mean_diff_rrs |   n_pos_matched |   n_pos_rrs |   p_wilcoxon_matched |   p_wilcoxon_rrs | reading_rrs   | reading_matched   | changed   |
|:----------------------------------|:--------------------------------|--------------------:|----------------:|----------------:|------------:|---------------------:|-----------------:|:--------------|:------------------|:----------|
| hybrid - ocular-only              | hybrid/finetune/lejepa_guided   |              0.0253 |          0.0354 |               6 |           9 |               0.1934 |           0.0371 | finding (+)   | not shown         | True      |
| hybrid - ocular-only              | hybrid/finetune/lejepa_unguided |              0.0283 |          0.0379 |               7 |           8 |               0.0488 |           0.0645 | not shown     | finding (+)       | True      |
| hybrid - ocular-only              | hybrid/frozen/external-labram   |             -0.0334 |         -0.022  |               2 |           3 |               0.0098 |           0.375  | not shown     | finding (-)       | True      |
| pretrained - random-init (frozen) | neural/frozen/jepa_guided       |             -0.0239 |         -0.039  |               1 |           2 |               0.0645 |           0.0273 | finding (-)   | not shown         | True      |
| pretrained - scratch (fine-tune)  | hybrid/finetune/mae             |              0.0165 |          0.026  |               8 |           9 |               0.0645 |           0.0273 | finding (+)   | not shown         | True      |
| pretrained - scratch (fine-tune)  | neural/finetune/jepa_unguided   |              0.0246 |          0.0248 |               7 |           7 |               0.0273 |           0.1055 | not shown     | finding (+)       | True      |

#### Versus the head floor on residual_r_matched

The head floor's matched score is 0, so this tests matched > 0. residual_r_specific is not compared with the floors (window effect, note below).

| comparison          | a                                     | b          | metric             |   mean_diff |   sd_diff |   n_subjects |   n_pos |   p_wilcoxon |
|:--------------------|:--------------------------------------|:-----------|:-------------------|------------:|----------:|-------------:|--------:|-------------:|
| config - head floor | hybrid/finetune/external-labram       | head floor | residual_r_matched |      0.1038 |    0.0459 |           10 |      10 |        0.002 |
| config - head floor | hybrid/finetune/jepa_unguided         | head floor | residual_r_matched |      0.16   |    0.0761 |           10 |      10 |        0.002 |
| config - head floor | hybrid/finetune/lejepa_guided         | head floor | residual_r_matched |      0.1214 |    0.0624 |           10 |      10 |        0.002 |
| config - head floor | hybrid/finetune/lejepa_unguided       | head floor | residual_r_matched |      0.1243 |    0.0578 |           10 |      10 |        0.002 |
| config - head floor | hybrid/finetune/mae                   | head floor | residual_r_matched |      0.1472 |    0.0657 |           10 |      10 |        0.002 |
| config - head floor | hybrid/finetune/random0               | head floor | residual_r_matched |      0.1308 |    0.0547 |           10 |      10 |        0.002 |
| config - head floor | hybrid/frozen/external-labram         | head floor | residual_r_matched |      0.0627 |    0.0474 |           10 |      10 |        0.002 |
| config - head floor | hybrid/frozen/LaBraM (random weights) | head floor | residual_r_matched |      0.0982 |    0.0542 |           10 |      10 |        0.002 |
| config - head floor | hybrid/frozen/jepa_guided             | head floor | residual_r_matched |      0.0996 |    0.0545 |           10 |      10 |        0.002 |
| config - head floor | hybrid/frozen/jepa_unguided           | head floor | residual_r_matched |      0.1342 |    0.0599 |           10 |      10 |        0.002 |
| config - head floor | hybrid/frozen/lejepa_guided           | head floor | residual_r_matched |      0.0942 |    0.0489 |           10 |      10 |        0.002 |
| config - head floor | hybrid/frozen/lejepa_unguided         | head floor | residual_r_matched |      0.1005 |    0.0458 |           10 |      10 |        0.002 |
| config - head floor | hybrid/frozen/mae                     | head floor | residual_r_matched |      0.11   |    0.0557 |           10 |      10 |        0.002 |
| config - head floor | hybrid/frozen/random0                 | head floor | residual_r_matched |      0.107  |    0.0502 |           10 |      10 |        0.002 |
| config - head floor | neural/finetune/jepa_unguided         | head floor | residual_r_matched |      0.1623 |    0.0759 |           10 |      10 |        0.002 |
| config - head floor | neural/finetune/lejepa_guided         | head floor | residual_r_matched |      0.1292 |    0.0595 |           10 |      10 |        0.002 |
| config - head floor | neural/finetune/lejepa_unguided       | head floor | residual_r_matched |      0.1275 |    0.063  |           10 |      10 |        0.002 |
| config - head floor | neural/finetune/mae                   | head floor | residual_r_matched |      0.1439 |    0.0741 |           10 |      10 |        0.002 |
| config - head floor | neural/finetune/random0               | head floor | residual_r_matched |      0.1377 |    0.0581 |           10 |      10 |        0.002 |
| config - head floor | neural/frozen/jepa_guided             | head floor | residual_r_matched |      0.0514 |    0.0427 |           10 |      10 |        0.002 |
| config - head floor | neural/frozen/jepa_unguided           | head floor | residual_r_matched |      0.1195 |    0.0527 |           10 |      10 |        0.002 |
| config - head floor | neural/frozen/lejepa_guided           | head floor | residual_r_matched |      0.078  |    0.039  |           10 |      10 |        0.002 |
| config - head floor | neural/frozen/lejepa_unguided         | head floor | residual_r_matched |      0.0788 |    0.0384 |           10 |      10 |        0.002 |
| config - head floor | neural/frozen/mae                     | head floor | residual_r_matched |      0.1029 |    0.0502 |           10 |      10 |        0.002 |
| config - head floor | neural/frozen/random0                 | head floor | residual_r_matched |      0.0752 |    0.0404 |           10 |      10 |        0.002 |
| config - head floor | ocular/frozen/noenc                   | head floor | residual_r_matched |      0.096  |    0.0612 |           10 |      10 |        0.002 |

#### Versus template_cue and the head floor (r)

| comparison            | a                                     | b            | metric   |   mean_diff |   sd_diff |   n_subjects |   n_pos |   p_wilcoxon |
|:----------------------|:--------------------------------------|:-------------|:---------|------------:|----------:|-------------:|--------:|-------------:|
| config - template_cue | hybrid/finetune/external-labram       | template_cue | r        |     -0.0026 |    0.0399 |           10 |       3 |       0.375  |
| config - head floor   | hybrid/finetune/external-labram       | head floor   | r        |     -0.0039 |    0.0377 |           10 |       2 |       0.3223 |
| config - template_cue | hybrid/finetune/jepa_unguided         | template_cue | r        |      0.0173 |    0.0499 |           10 |       5 |       0.5566 |
| config - head floor   | hybrid/finetune/jepa_unguided         | head floor   | r        |      0.016  |    0.0462 |           10 |       6 |       0.5566 |
| config - template_cue | hybrid/finetune/lejepa_guided         | template_cue | r        |      0.0123 |    0.0516 |           10 |       3 |       0.8457 |
| config - head floor   | hybrid/finetune/lejepa_guided         | head floor   | r        |      0.0111 |    0.0484 |           10 |       3 |       0.9219 |
| config - template_cue | hybrid/finetune/lejepa_unguided       | template_cue | r        |      0.0121 |    0.0493 |           10 |       4 |       0.7695 |
| config - head floor   | hybrid/finetune/lejepa_unguided       | head floor   | r        |      0.0109 |    0.0456 |           10 |       4 |       0.7695 |
| config - template_cue | hybrid/finetune/mae                   | template_cue | r        |      0.0163 |    0.0507 |           10 |       5 |       0.625  |
| config - head floor   | hybrid/finetune/mae                   | head floor   | r        |      0.015  |    0.0472 |           10 |       5 |       0.5566 |
| config - template_cue | hybrid/finetune/random0               | template_cue | r        |      0.0144 |    0.0527 |           10 |       4 |       0.6953 |
| config - head floor   | hybrid/finetune/random0               | head floor   | r        |      0.0131 |    0.0492 |           10 |       4 |       0.6953 |
| config - template_cue | hybrid/frozen/external-labram         | template_cue | r        |     -0.0339 |    0.0726 |           10 |       4 |       0.2754 |
| config - head floor   | hybrid/frozen/external-labram         | head floor   | r        |     -0.0351 |    0.0692 |           10 |       3 |       0.1602 |
| config - template_cue | hybrid/frozen/LaBraM (random weights) | template_cue | r        |     -0.0004 |    0.0324 |           10 |       5 |       0.625  |
| config - head floor   | hybrid/frozen/LaBraM (random weights) | head floor   | r        |     -0.0016 |    0.0288 |           10 |       4 |       0.5566 |
| config - template_cue | hybrid/frozen/jepa_guided             | template_cue | r        |      0.004  |    0.0432 |           10 |       4 |       0.6953 |
| config - head floor   | hybrid/frozen/jepa_guided             | head floor   | r        |      0.0028 |    0.0398 |           10 |       4 |       0.625  |
| config - template_cue | hybrid/frozen/jepa_unguided           | template_cue | r        |      0.0128 |    0.0418 |           10 |       6 |       0.5566 |
| config - head floor   | hybrid/frozen/jepa_unguided           | head floor   | r        |      0.0116 |    0.038  |           10 |       5 |       0.625  |
| config - template_cue | hybrid/frozen/lejepa_guided           | template_cue | r        |      0.0048 |    0.04   |           10 |       4 |       0.6953 |
| config - head floor   | hybrid/frozen/lejepa_guided           | head floor   | r        |      0.0035 |    0.0365 |           10 |       3 |       0.5566 |
| config - template_cue | hybrid/frozen/lejepa_unguided         | template_cue | r        |      0.0072 |    0.0432 |           10 |       3 |       0.7695 |
| config - head floor   | hybrid/frozen/lejepa_unguided         | head floor   | r        |      0.006  |    0.0399 |           10 |       4 |       0.8457 |
| config - template_cue | hybrid/frozen/mae                     | template_cue | r        |      0.0061 |    0.0503 |           10 |       3 |       0.6953 |
| config - head floor   | hybrid/frozen/mae                     | head floor   | r        |      0.0048 |    0.047  |           10 |       3 |       0.5566 |
| config - template_cue | hybrid/frozen/random0                 | template_cue | r        |      0.0075 |    0.0404 |           10 |       4 |       1      |
| config - head floor   | hybrid/frozen/random0                 | head floor   | r        |      0.0062 |    0.0372 |           10 |       4 |       0.9219 |
| config - template_cue | neural/finetune/jepa_unguided         | template_cue | r        |      0.02   |    0.0582 |           10 |       4 |       0.625  |
| config - head floor   | neural/finetune/jepa_unguided         | head floor   | r        |      0.0187 |    0.0545 |           10 |       4 |       0.6953 |
| config - template_cue | neural/finetune/lejepa_guided         | template_cue | r        |      0.0157 |    0.047  |           10 |       5 |       0.4922 |
| config - head floor   | neural/finetune/lejepa_guided         | head floor   | r        |      0.0145 |    0.043  |           10 |       5 |       0.5566 |
| config - template_cue | neural/finetune/lejepa_unguided       | template_cue | r        |      0.0126 |    0.0534 |           10 |       5 |       0.9219 |
| config - head floor   | neural/finetune/lejepa_unguided       | head floor   | r        |      0.0114 |    0.0501 |           10 |       5 |       0.9219 |
| config - template_cue | neural/finetune/mae                   | template_cue | r        |      0.0134 |    0.0542 |           10 |       4 |       1      |
| config - head floor   | neural/finetune/mae                   | head floor   | r        |      0.0122 |    0.0509 |           10 |       4 |       1      |
| config - template_cue | neural/finetune/random0               | template_cue | r        |      0.0176 |    0.0497 |           10 |       4 |       0.6953 |
| config - head floor   | neural/finetune/random0               | head floor   | r        |      0.0164 |    0.0462 |           10 |       4 |       0.6953 |
| config - template_cue | neural/frozen/jepa_guided             | template_cue | r        |      0.0002 |    0.0379 |           10 |       4 |       0.4922 |
| config - head floor   | neural/frozen/jepa_guided             | head floor   | r        |     -0.001  |    0.0345 |           10 |       3 |       0.4922 |
| config - template_cue | neural/frozen/jepa_unguided           | template_cue | r        |      0.0093 |    0.0477 |           10 |       5 |       0.9219 |
| config - head floor   | neural/frozen/jepa_unguided           | head floor   | r        |      0.0081 |    0.044  |           10 |       5 |       0.9219 |
| config - template_cue | neural/frozen/lejepa_guided           | template_cue | r        |      0.0024 |    0.0385 |           10 |       3 |       0.5566 |
| config - head floor   | neural/frozen/lejepa_guided           | head floor   | r        |      0.0011 |    0.0355 |           10 |       4 |       0.625  |
| config - template_cue | neural/frozen/lejepa_unguided         | template_cue | r        |      0.0047 |    0.0371 |           10 |       4 |       0.625  |
| config - head floor   | neural/frozen/lejepa_unguided         | head floor   | r        |      0.0034 |    0.0339 |           10 |       4 |       0.625  |
| config - template_cue | neural/frozen/mae                     | template_cue | r        |      0.0051 |    0.0441 |           10 |       4 |       0.625  |
| config - head floor   | neural/frozen/mae                     | head floor   | r        |      0.0038 |    0.0403 |           10 |       3 |       0.4922 |
| config - template_cue | neural/frozen/random0                 | template_cue | r        |      0.0053 |    0.0356 |           10 |       5 |       0.7695 |
| config - head floor   | neural/frozen/random0                 | head floor   | r        |      0.0041 |    0.0325 |           10 |       4 |       0.625  |
| config - template_cue | ocular/frozen/noenc                   | template_cue | r        |      0.0018 |    0.0332 |           10 |       3 |       0.6953 |
| config - head floor   | ocular/frozen/noenc                   | head floor   | r        |      0.0006 |    0.0301 |           10 |       5 |       0.625  |

#### External encoder (LaBraM-Base)

Label (SSL-26): pretraining includes WAY-EEG-GAL (unlabeled), as for our encoders. SSL-33: frozen pretrained and frozen random weights with 3 seeds, fine-tune pretrained with 1 seed, fine-tune random weights not run (the fine-tune row is compared with our scratch fine-tune instead).

| group    | setting   | branches   | encoder                 |   n_seeds |   r_mean |   r_sd |   r_seed_sd |   r2_mean |   nrmse_mean |   residual_r_matched_mean |   residual_r_matched_sd |   residual_r_specific_mean |   residual_r_specific_sd |   floor_r_mean |   headfloor_r_mean |
|:---------|:----------|:-----------|:------------------------|----------:|---------:|-------:|------------:|----------:|-------------:|--------------------------:|------------------------:|---------------------------:|-------------------------:|---------------:|-------------------:|
| external | frozen    | hybrid     | LaBraM         |         3 |   0.7688 | 0.0777 |      0.008  |    0.433  |       0.2372 |                    0.0627 |                  0.0474 |                     0.0827 |                   0.0472 |         0.8027 |             0.8039 |
| external | frozen    | hybrid     | LaBraM (random weights) |         3 |   0.8023 | 0.082  |      0.0037 |    0.5162 |       0.2182 |                    0.0982 |                  0.0542 |                     0.1127 |                   0.0496 |         0.8027 |             0.8039 |
| external | finetune  | hybrid     | LaBraM         |         1 |   0.8001 | 0.0811 |    nan      |    0.5013 |       0.2203 |                    0.1038 |                  0.0459 |                     0.1398 |                   0.0385 |         0.8027 |             0.8039 |

| comparison                        | a                                     | b                                     | metric              |   mean_diff |   sd_diff |   n_subjects |   n_pos |   p_wilcoxon |
|:----------------------------------|:--------------------------------------|:--------------------------------------|:--------------------|------------:|----------:|-------------:|--------:|-------------:|
| hybrid - ocular-only              | hybrid/finetune/external-labram       | ocular/frozen/noenc                   | r                   |     -0.0044 |    0.0201 |           10 |       4 |       0.8457 |
| hybrid - ocular-only              | hybrid/finetune/external-labram       | ocular/frozen/noenc                   | r2                  |     -0.017  |    0.0563 |           10 |       3 |       0.4316 |
| hybrid - ocular-only              | hybrid/finetune/external-labram       | ocular/frozen/noenc                   | nrmse               |      0.0021 |    0.0124 |           10 |       5 |       0.9219 |
| hybrid - ocular-only              | hybrid/finetune/external-labram       | ocular/frozen/noenc                   | residual_r_specific |      0.0351 |    0.0755 |           10 |       6 |       0.2324 |
| hybrid - ocular-only              | hybrid/finetune/external-labram       | ocular/frozen/noenc                   | residual_r_matched  |      0.0078 |    0.0443 |           10 |       4 |       0.9219 |
| LaBraM - lejepa_guided            | hybrid/finetune/external-labram       | hybrid/finetune/lejepa_guided         | r                   |     -0.015  |    0.0269 |           10 |       5 |       0.2754 |
| LaBraM - lejepa_guided            | hybrid/finetune/external-labram       | hybrid/finetune/lejepa_guided         | r2                  |     -0.0182 |    0.0577 |           10 |       5 |       0.7695 |
| LaBraM - lejepa_guided            | hybrid/finetune/external-labram       | hybrid/finetune/lejepa_guided         | nrmse               |      0.004  |    0.0127 |           10 |       6 |       0.4922 |
| LaBraM - lejepa_guided            | hybrid/finetune/external-labram       | hybrid/finetune/lejepa_guided         | residual_r_specific |     -0.0003 |    0.0546 |           10 |       5 |       0.9219 |
| LaBraM - lejepa_guided            | hybrid/finetune/external-labram       | hybrid/finetune/lejepa_guided         | residual_r_matched  |     -0.0175 |    0.0494 |           10 |       3 |       0.3223 |
| pretrained - scratch (fine-tune)  | hybrid/finetune/external-labram       | hybrid/finetune/random0               | r                   |     -0.017  |    0.0322 |           10 |       5 |       0.2754 |
| pretrained - scratch (fine-tune)  | hybrid/finetune/external-labram       | hybrid/finetune/random0               | r2                  |     -0.0234 |    0.0793 |           10 |       5 |       0.6953 |
| pretrained - scratch (fine-tune)  | hybrid/finetune/external-labram       | hybrid/finetune/random0               | nrmse               |      0.0055 |    0.0177 |           10 |       5 |       0.4922 |
| pretrained - scratch (fine-tune)  | hybrid/finetune/external-labram       | hybrid/finetune/random0               | residual_r_specific |     -0.0096 |    0.0379 |           10 |       4 |       0.4922 |
| pretrained - scratch (fine-tune)  | hybrid/finetune/external-labram       | hybrid/finetune/random0               | residual_r_matched  |     -0.027  |    0.0392 |           10 |       3 |       0.084  |
| fine-tune - frozen                | hybrid/finetune/external-labram       | hybrid/frozen/external-labram         | r                   |      0.0313 |    0.0589 |           10 |       8 |       0.1055 |
| fine-tune - frozen                | hybrid/finetune/external-labram       | hybrid/frozen/external-labram         | r2                  |      0.0683 |    0.1608 |           10 |       7 |       0.3223 |
| fine-tune - frozen                | hybrid/finetune/external-labram       | hybrid/frozen/external-labram         | nrmse               |     -0.0169 |    0.035  |           10 |       3 |       0.1602 |
| fine-tune - frozen                | hybrid/finetune/external-labram       | hybrid/frozen/external-labram         | residual_r_specific |      0.0572 |    0.0481 |           10 |       9 |       0.0098 |
| fine-tune - frozen                | hybrid/finetune/external-labram       | hybrid/frozen/external-labram         | residual_r_matched  |      0.0411 |    0.0413 |           10 |       9 |       0.0098 |
| hybrid - ocular-only              | hybrid/frozen/external-labram         | ocular/frozen/noenc                   | r                   |     -0.0357 |    0.0516 |           10 |       2 |       0.0371 |
| hybrid - ocular-only              | hybrid/frozen/external-labram         | ocular/frozen/noenc                   | r2                  |     -0.0853 |    0.1373 |           10 |       3 |       0.0488 |
| hybrid - ocular-only              | hybrid/frozen/external-labram         | ocular/frozen/noenc                   | nrmse               |      0.0191 |    0.0291 |           10 |       7 |       0.0488 |
| hybrid - ocular-only              | hybrid/frozen/external-labram         | ocular/frozen/noenc                   | residual_r_specific |     -0.022  |    0.0603 |           10 |       3 |       0.375  |
| hybrid - ocular-only              | hybrid/frozen/external-labram         | ocular/frozen/noenc                   | residual_r_matched  |     -0.0334 |    0.0335 |           10 |       2 |       0.0098 |
| pretrained - random-init (frozen) | hybrid/frozen/external-labram         | hybrid/frozen/LaBraM (random weights) | r                   |     -0.0335 |    0.0539 |           10 |       3 |       0.0488 |
| pretrained - random-init (frozen) | hybrid/frozen/external-labram         | hybrid/frozen/LaBraM (random weights) | r2                  |     -0.0832 |    0.1428 |           10 |       1 |       0.0195 |
| pretrained - random-init (frozen) | hybrid/frozen/external-labram         | hybrid/frozen/LaBraM (random weights) | nrmse               |      0.019  |    0.0308 |           10 |       9 |       0.0195 |
| pretrained - random-init (frozen) | hybrid/frozen/external-labram         | hybrid/frozen/LaBraM (random weights) | residual_r_specific |     -0.03   |    0.04   |           10 |       2 |       0.0371 |
| pretrained - random-init (frozen) | hybrid/frozen/external-labram         | hybrid/frozen/LaBraM (random weights) | residual_r_matched  |     -0.0355 |    0.0266 |           10 |       0 |       0.002  |
| LaBraM - lejepa_guided            | hybrid/frozen/external-labram         | hybrid/frozen/lejepa_guided           | r                   |     -0.0387 |    0.0507 |           10 |       3 |       0.0371 |
| LaBraM - lejepa_guided            | hybrid/frozen/external-labram         | hybrid/frozen/lejepa_guided           | r2                  |     -0.0811 |    0.1317 |           10 |       2 |       0.0371 |
| LaBraM - lejepa_guided            | hybrid/frozen/external-labram         | hybrid/frozen/lejepa_guided           | nrmse               |      0.019  |    0.028  |           10 |       8 |       0.0137 |
| LaBraM - lejepa_guided            | hybrid/frozen/external-labram         | hybrid/frozen/lejepa_guided           | residual_r_specific |     -0.026  |    0.0237 |           10 |       1 |       0.0059 |
| LaBraM - lejepa_guided            | hybrid/frozen/external-labram         | hybrid/frozen/lejepa_guided           | residual_r_matched  |     -0.0315 |    0.0152 |           10 |       0 |       0.002  |
| hybrid - ocular-only              | hybrid/frozen/LaBraM (random weights) | ocular/frozen/noenc                   | r                   |     -0.0022 |    0.0117 |           10 |       4 |       0.625  |
| hybrid - ocular-only              | hybrid/frozen/LaBraM (random weights) | ocular/frozen/noenc                   | r2                  |     -0.0021 |    0.026  |           10 |       4 |       0.9219 |
| hybrid - ocular-only              | hybrid/frozen/LaBraM (random weights) | ocular/frozen/noenc                   | nrmse               |      0.0001 |    0.006  |           10 |       6 |       0.9219 |
| hybrid - ocular-only              | hybrid/frozen/LaBraM (random weights) | ocular/frozen/noenc                   | residual_r_specific |      0.008  |    0.0438 |           10 |       5 |       0.6953 |
| hybrid - ocular-only              | hybrid/frozen/LaBraM (random weights) | ocular/frozen/noenc                   | residual_r_matched  |      0.0022 |    0.0252 |           10 |       4 |       0.9219 |

#### Prefrontal occlusion drop (full - occluded)

Subject drops averaged over seeds; Wilcoxon against 0. Our runs from output/proposed-model/summary/occlusion/20261127-095056. In the LaBraM fine-tune run the fold P2 encoder collapsed (constant features), so all P2 drops are exactly 0.

| config                                |   n_seeds | metric                  |   mean_diff |   sd_diff |   n_subjects |   n_pos |   p_wilcoxon |
|:--------------------------------------|----------:|:------------------------|------------:|----------:|-------------:|--------:|-------------:|
| hybrid_finetune_external-labram       |         1 | drop_r                  |      0.002  |    0.0073 |           10 |       5 |       0.9219 |
| hybrid_finetune_external-labram       |         1 | drop_residual_r_matched |      0.0143 |    0.0293 |           10 |       7 |       0.0488 |
| hybrid_finetune_lejepa_guided         |         1 | drop_r                  |      0.0013 |    0.0057 |           10 |       6 |       0.4922 |
| hybrid_finetune_lejepa_guided         |         1 | drop_residual_r_matched |      0.0065 |    0.0072 |           10 |       9 |       0.0098 |
| hybrid_finetune_random0               |         1 | drop_r                  |     -0.0005 |    0.0037 |           10 |       5 |       1      |
| hybrid_finetune_random0               |         1 | drop_residual_r_matched |      0.0071 |    0.0063 |           10 |       9 |       0.0039 |
| hybrid_frozen_external-labram         |         3 | drop_r                  |     -0.0068 |    0.0091 |           10 |       3 |       0.0488 |
| hybrid_frozen_external-labram         |         3 | drop_residual_r_matched |     -0.0029 |    0.009  |           10 |       2 |       0.1055 |
| hybrid_frozen_LaBraM (random weights) |         3 | drop_r                  |     -0.0006 |    0.001  |           10 |       3 |       0.2324 |
| hybrid_frozen_LaBraM (random weights) |         3 | drop_residual_r_matched |     -0.002  |    0.0027 |           10 |       2 |       0.0195 |
| hybrid_frozen_lejepa_guided           |         1 | drop_r                  |      0.0009 |    0.0064 |           10 |       6 |       0.8457 |
| hybrid_frozen_lejepa_guided           |         1 | drop_residual_r_matched |      0.0033 |    0.0037 |           10 |       8 |       0.0273 |
| hybrid_frozen_random0                 |         1 | drop_r                  |      0.0004 |    0.0021 |           10 |       5 |       0.9219 |
| hybrid_frozen_random0                 |         1 | drop_residual_r_matched |      0.0023 |    0.0034 |           10 |       8 |       0.0645 |

| comparison                               | a                               | b                             | metric                  |   mean_diff |   sd_diff |   n_subjects |   n_pos |   p_wilcoxon |
|:-----------------------------------------|:--------------------------------|:------------------------------|:------------------------|------------:|----------:|-------------:|--------:|-------------:|
| LaBraM - lejepa_guided (prefrontal drop) | hybrid_frozen_external-labram   | hybrid_frozen_lejepa_guided   | drop_r                  |     -0.0077 |    0.014  |           10 |       3 |       0.1309 |
| LaBraM - lejepa_guided (prefrontal drop) | hybrid_frozen_external-labram   | hybrid_frozen_lejepa_guided   | drop_residual_r_matched |     -0.0062 |    0.0112 |           10 |       1 |       0.0645 |
| LaBraM - lejepa_guided (prefrontal drop) | hybrid_finetune_external-labram | hybrid_finetune_lejepa_guided | drop_r                  |      0.0006 |    0.0088 |           10 |       6 |       0.7695 |
| LaBraM - lejepa_guided (prefrontal drop) | hybrid_finetune_external-labram | hybrid_finetune_lejepa_guided | drop_residual_r_matched |      0.0078 |    0.03   |           10 |       6 |       0.625  |

#### Note on residual_r_specific

Source: output/proposed-model/diagnostics/head-floor-rrs/20261126-010952. `residual_r` uses the whole scored window, the other-trial control only the bins two trials share. A predictor that is one function of time since LED-on therefore has rrs different from 0 on the scored windows, and 0 on one fixed window. Cause: the variable window end (tHandStop), see `fixed_end`. rrs above 0 alone is no evidence of trial-specific information.

| group              |   fixed |   fixed_end |   fixed_start |   scored |
|:-------------------|--------:|------------:|--------------:|---------:|
| constant_0         |      -0 |      0.0013 |        0.0096 |   0.0133 |
| cue_shift_+0.2s    |      -0 |      0.0003 |       -0.0275 |  -0.0288 |
| cue_shift_-0.2s    |       0 |      0.0039 |        0.0348 |   0.0413 |
| head_floor         |       0 |     -0.0022 |        0.0338 |   0.0333 |
| random_smooth (20) |      -0 |      0.0002 |       -0.0044 |  -0.0043 |
| unconditional_mean |      -0 |      0.0006 |        0.1721 |   0.1718 |

Experiment 1 configurations: window effect -0.002 to 0.029; matched-bin score (0 for every rigid predictor) 0.051 to 0.162.

### A2. Experiment 1 neural-branch occlusion

Source: `output/proposed-model/summary/occlusion/20261127-095056/` (summary.md; CSV files and the run list in config.yaml).

Drop = full - occluded score per test subject (seed mean), mean over subjects; channel group zeroed in the neural input only, ocular proxies intact. `p_*`: Wilcoxon of the drop against 0; `rel_drop_*`: mean drop / mean full score. Matched drops from output/proposed-model/rescoring/occlusion/20261127-015811.

| group         | config                          |   n_subjects |   drop_r |   n_pos_r |    p_r |   drop_residual_r_matched |   n_pos_residual_r_matched |   p_residual_r_matched |   drop_residual_r_specific |   drop_residual_r_specific_sd |   n_pos_residual_r_specific |   p_residual_r_specific |   rel_drop_residual_r_specific |
|:--------------|:--------------------------------|-------------:|---------:|----------:|-------:|--------------------------:|---------------------------:|-----------------------:|---------------------------:|------------------------------:|----------------------------:|------------------------:|-------------------------------:|
| contralateral | hybrid_finetune_jepa_unguided   |           10 |   0.0096 |         7 | 0.0371 |                    0.0244 |                         10 |                 0.002  |                     0.0388 |                        0.017  |                          10 |                  0.002  |                         0.2122 |
| contralateral | hybrid_finetune_lejepa_guided   |           10 |   0.0184 |        10 | 0.002  |                    0.0275 |                          8 |                 0.0137 |                     0.0523 |                        0.0295 |                          10 |                  0.002  |                         0.3452 |
| contralateral | hybrid_finetune_lejepa_unguided |           10 |   0.017  |        10 | 0.002  |                    0.0304 |                         10 |                 0.002  |                     0.0565 |                        0.0158 |                          10 |                  0.002  |                         0.3957 |
| contralateral | hybrid_finetune_mae             |           10 |   0.015  |         9 | 0.0039 |                    0.028  |                         10 |                 0.002  |                     0.0497 |                        0.025  |                          10 |                  0.002  |                         0.2832 |
| contralateral | hybrid_finetune_random0         |           10 |   0.0228 |        10 | 0.002  |                    0.0316 |                          9 |                 0.0039 |                     0.0572 |                        0.0273 |                          10 |                  0.002  |                         0.3699 |
| contralateral | hybrid_frozen_jepa_guided       |           10 |   0.0064 |         5 | 0.3223 |                    0.0092 |                          7 |                 0.2324 |                     0.0284 |                        0.0243 |                           9 |                  0.0098 |                         0.2543 |
| contralateral | hybrid_frozen_jepa_unguided     |           10 |   0.0047 |         7 | 0.1934 |                    0.0098 |                          8 |                 0.0371 |                     0.0264 |                        0.0189 |                           9 |                  0.0039 |                         0.1852 |
| contralateral | hybrid_frozen_lejepa_guided     |           10 |   0.0078 |         7 | 0.084  |                    0.0177 |                          8 |                 0.1055 |                     0.0429 |                        0.0358 |                           8 |                  0.0137 |                         0.3832 |
| contralateral | hybrid_frozen_lejepa_unguided   |           10 |   0.0142 |        10 | 0.002  |                    0.0301 |                          9 |                 0.0059 |                     0.0524 |                        0.0278 |                          10 |                  0.002  |                         0.4301 |
| contralateral | hybrid_frozen_mae               |           10 |   0.0042 |         6 | 0.375  |                    0.016  |                          9 |                 0.0273 |                     0.0417 |                        0.0265 |                          10 |                  0.002  |                         0.3011 |
| contralateral | hybrid_frozen_random0           |           10 |   0.0047 |         6 | 0.1309 |                    0.0125 |                          8 |                 0.1309 |                     0.034  |                        0.0368 |                           9 |                  0.0137 |                         0.2591 |
| contralateral | neural_finetune_jepa_unguided   |           10 |   0.0121 |         9 | 0.0039 |                    0.0234 |                         10 |                 0.002  |                     0.0389 |                        0.0177 |                          10 |                  0.002  |                         0.2055 |
| contralateral | neural_finetune_lejepa_guided   |           10 |   0.0161 |         9 | 0.0195 |                    0.0328 |                         10 |                 0.002  |                     0.0555 |                        0.0316 |                          10 |                  0.002  |                         0.3794 |
| contralateral | neural_finetune_lejepa_unguided |           10 |   0.015  |         9 | 0.0098 |                    0.0311 |                         10 |                 0.002  |                     0.0589 |                        0.0183 |                          10 |                  0.002  |                         0.4056 |
| contralateral | neural_finetune_mae             |           10 |   0.0184 |         9 | 0.0059 |                    0.032  |                         10 |                 0.002  |                     0.0527 |                        0.0269 |                          10 |                  0.002  |                         0.3208 |
| frontal       | hybrid_finetune_jepa_unguided   |           10 |   0.0103 |         8 | 0.1055 |                    0.0347 |                         10 |                 0.002  |                     0.0464 |                        0.0336 |                          10 |                  0.002  |                         0.2543 |
| frontal       | hybrid_finetune_lejepa_guided   |           10 |   0.0072 |         4 | 1      |                    0.0045 |                          7 |                 0.4922 |                     0.0094 |                        0.0161 |                           7 |                  0.1602 |                         0.0619 |
| frontal       | hybrid_finetune_lejepa_unguided |           10 |   0.0056 |         6 | 0.9219 |                    0.0045 |                          7 |                 0.3223 |                     0.0088 |                        0.0129 |                           6 |                  0.084  |                         0.0619 |
| frontal       | hybrid_finetune_mae             |           10 |   0.0066 |         7 | 0.2324 |                    0.01   |                          9 |                 0.0098 |                     0.0152 |                        0.0126 |                          10 |                  0.002  |                         0.0864 |
| frontal       | hybrid_finetune_random0         |           10 |   0.007  |         7 | 0.1934 |                    0.0159 |                          8 |                 0.0098 |                     0.0197 |                        0.0075 |                          10 |                  0.002  |                         0.1271 |
| frontal       | hybrid_frozen_jepa_guided       |           10 |   0.0025 |         6 | 0.375  |                    0.0139 |                          8 |                 0.0371 |                     0.0132 |                        0.0173 |                           8 |                  0.084  |                         0.1185 |
| frontal       | hybrid_frozen_jepa_unguided     |           10 |   0.011  |         8 | 0.1055 |                    0.031  |                          9 |                 0.0059 |                     0.0239 |                        0.0381 |                           7 |                  0.1602 |                         0.1679 |
| frontal       | hybrid_frozen_lejepa_guided     |           10 |   0.005  |         6 | 0.3223 |                    0.0167 |                          8 |                 0.0098 |                     0.0173 |                        0.0156 |                           9 |                  0.0098 |                         0.1542 |
| frontal       | hybrid_frozen_lejepa_unguided   |           10 |   0.0054 |         7 | 0.1055 |                    0.0113 |                          8 |                 0.0098 |                     0.0093 |                        0.0137 |                           6 |                  0.1055 |                         0.0762 |
| frontal       | hybrid_frozen_mae               |           10 |  -0.001  |         4 | 0.6953 |                    0.0086 |                          8 |                 0.0645 |                     0.0119 |                        0.0141 |                           9 |                  0.0488 |                         0.0855 |
| frontal       | hybrid_frozen_random0           |           10 |   0.0027 |         7 | 0.3223 |                    0.0117 |                          9 |                 0.0273 |                     0.0091 |                        0.0156 |                           7 |                  0.1309 |                         0.0698 |
| frontal       | neural_finetune_jepa_unguided   |           10 |   0.0111 |         8 | 0.2754 |                    0.0374 |                         10 |                 0.002  |                     0.0464 |                        0.0325 |                          10 |                  0.002  |                         0.2452 |
| frontal       | neural_finetune_lejepa_guided   |           10 |   0.0087 |         5 | 0.9219 |                    0.0001 |                          4 |                 1      |                     0.0034 |                        0.0176 |                           4 |                  0.8457 |                         0.023  |
| frontal       | neural_finetune_lejepa_unguided |           10 |   0.0053 |         5 | 1      |                    0.0082 |                          7 |                 0.1602 |                     0.0123 |                        0.0158 |                           8 |                  0.0371 |                         0.0849 |
| frontal       | neural_finetune_mae             |           10 |   0.0042 |         6 | 0.5566 |                    0.0103 |                          9 |                 0.0137 |                     0.0152 |                        0.016  |                           9 |                  0.0137 |                         0.0925 |
| ipsilateral   | hybrid_finetune_jepa_unguided   |           10 |   0.0025 |         6 | 0.375  |                    0.0083 |                          7 |                 0.0488 |                     0.0133 |                        0.0175 |                           8 |                  0.0273 |                         0.0726 |
| ipsilateral   | hybrid_finetune_lejepa_guided   |           10 |   0.0034 |         6 | 0.2324 |                    0.0071 |                          8 |                 0.2324 |                     0.0146 |                        0.0162 |                           8 |                  0.0195 |                         0.0963 |
| ipsilateral   | hybrid_finetune_lejepa_unguided |           10 |   0.0035 |         7 | 0.2754 |                    0.0103 |                          9 |                 0.0195 |                     0.0166 |                        0.0143 |                           9 |                  0.0098 |                         0.1162 |
| ipsilateral   | hybrid_finetune_mae             |           10 |   0.0036 |         7 | 0.2754 |                    0.0068 |                          8 |                 0.084  |                     0.0094 |                        0.0171 |                           6 |                  0.1934 |                         0.0534 |
| ipsilateral   | hybrid_finetune_random0         |           10 |   0.0023 |         6 | 0.5566 |                    0.0091 |                          9 |                 0.0195 |                     0.0096 |                        0.0155 |                           7 |                  0.0645 |                         0.0624 |
| ipsilateral   | hybrid_frozen_jepa_guided       |           10 |  -0.0008 |         4 | 0.7695 |                    0.0031 |                          7 |                 0.4316 |                     0.01   |                        0.0164 |                           7 |                  0.1055 |                         0.0893 |
| ipsilateral   | hybrid_frozen_jepa_unguided     |           10 |   0.0021 |         8 | 0.1602 |                    0.0053 |                          7 |                 0.1602 |                     0.0132 |                        0.0174 |                           9 |                  0.0371 |                         0.0925 |
| ipsilateral   | hybrid_frozen_lejepa_guided     |           10 |   0.0007 |         6 | 0.6953 |                    0.0006 |                          5 |                 1      |                     0.0125 |                        0.0154 |                           7 |                  0.0488 |                         0.1117 |
| ipsilateral   | hybrid_frozen_lejepa_unguided   |           10 |   0.0014 |         6 | 0.375  |                    0.0105 |                          7 |                 0.1055 |                     0.0255 |                        0.027  |                           8 |                  0.0098 |                         0.2093 |
| ipsilateral   | hybrid_frozen_mae               |           10 |   0.0009 |         7 | 0.2754 |                    0.0063 |                          6 |                 0.375  |                     0.0122 |                        0.0223 |                           7 |                  0.1309 |                         0.0878 |
| ipsilateral   | hybrid_frozen_random0           |           10 |   0.0008 |         5 | 0.6953 |                    0.0003 |                          5 |                 0.4922 |                     0.0079 |                        0.0097 |                           8 |                  0.0273 |                         0.0605 |
| ipsilateral   | neural_finetune_jepa_unguided   |           10 |   0.004  |         6 | 0.1055 |                    0.0119 |                          7 |                 0.0273 |                     0.017  |                        0.0198 |                           8 |                  0.0137 |                         0.09   |
| ipsilateral   | neural_finetune_lejepa_guided   |           10 |   0.0042 |         6 | 0.3223 |                    0.0101 |                          6 |                 0.2324 |                     0.0171 |                        0.0261 |                           8 |                  0.1055 |                         0.1169 |
| ipsilateral   | neural_finetune_lejepa_unguided |           10 |   0.006  |         7 | 0.1055 |                    0.0132 |                          8 |                 0.0195 |                     0.0185 |                        0.0196 |                           8 |                  0.0195 |                         0.1272 |
| ipsilateral   | neural_finetune_mae             |           10 |   0.0038 |         6 | 0.4922 |                    0.0071 |                          7 |                 0.1309 |                     0.0071 |                        0.0199 |                           5 |                  0.375  |                         0.0435 |
| occipital     | hybrid_finetune_jepa_unguided   |           10 |   0.0094 |         9 | 0.0137 |                    0.0336 |                         10 |                 0.002  |                     0.0383 |                        0.0184 |                           9 |                  0.0039 |                         0.2098 |
| occipital     | hybrid_finetune_lejepa_guided   |           10 |   0.0115 |         9 | 0.0137 |                    0.035  |                         10 |                 0.002  |                     0.0514 |                        0.0303 |                          10 |                  0.002  |                         0.3397 |
| occipital     | hybrid_finetune_lejepa_unguided |           10 |   0.0132 |        10 | 0.002  |                    0.0435 |                         10 |                 0.002  |                     0.0579 |                        0.0319 |                          10 |                  0.002  |                         0.4055 |
| occipital     | hybrid_finetune_mae             |           10 |   0.0146 |         9 | 0.0098 |                    0.0423 |                         10 |                 0.002  |                     0.0581 |                        0.0334 |                          10 |                  0.002  |                         0.3311 |
| occipital     | hybrid_finetune_random0         |           10 |   0.0142 |        10 | 0.002  |                    0.0324 |                         10 |                 0.002  |                     0.0475 |                        0.0291 |                          10 |                  0.002  |                         0.3068 |
| occipital     | hybrid_frozen_jepa_guided       |           10 |   0.0048 |         8 | 0.0371 |                    0.0042 |                          7 |                 0.375  |                     0.0083 |                        0.0186 |                           7 |                  0.375  |                         0.0739 |
| occipital     | hybrid_frozen_jepa_unguided     |           10 |   0.0049 |         7 | 0.084  |                    0.0103 |                          7 |                 0.0273 |                     0.0123 |                        0.0176 |                           8 |                  0.0488 |                         0.0866 |
| occipital     | hybrid_frozen_lejepa_guided     |           10 |   0.0091 |         7 | 0.0273 |                    0.0114 |                          8 |                 0.0488 |                     0.0117 |                        0.0194 |                           7 |                  0.1055 |                         0.1043 |
| occipital     | hybrid_frozen_lejepa_unguided   |           10 |   0.007  |         8 | 0.0098 |                    0.0189 |                          9 |                 0.0195 |                     0.019  |                        0.0287 |                           8 |                  0.084  |                         0.1564 |
| occipital     | hybrid_frozen_mae               |           10 |   0.0036 |         9 | 0.0195 |                    0.0101 |                          8 |                 0.0645 |                     0.0148 |                        0.019  |                           8 |                  0.0273 |                         0.1069 |
| occipital     | hybrid_frozen_random0           |           10 |   0.002  |         7 | 0.2754 |                    0.0033 |                          6 |                 0.2324 |                     0.0083 |                        0.0088 |                           9 |                  0.0137 |                         0.0632 |
| occipital     | neural_finetune_jepa_unguided   |           10 |   0.0125 |        10 | 0.002  |                    0.0331 |                         10 |                 0.002  |                     0.0412 |                        0.0267 |                          10 |                  0.002  |                         0.2179 |
| occipital     | neural_finetune_lejepa_guided   |           10 |   0.0161 |        10 | 0.002  |                    0.0448 |                         10 |                 0.002  |                     0.0633 |                        0.0386 |                          10 |                  0.002  |                         0.4331 |
| occipital     | neural_finetune_lejepa_unguided |           10 |   0.0139 |        10 | 0.002  |                    0.048  |                         10 |                 0.002  |                     0.0649 |                        0.0344 |                          10 |                  0.002  |                         0.447  |
| occipital     | neural_finetune_mae             |           10 |   0.0128 |         9 | 0.0059 |                    0.0406 |                         10 |                 0.002  |                     0.0581 |                        0.0367 |                          10 |                  0.002  |                         0.3539 |
| prefrontal    | hybrid_finetune_jepa_unguided   |           10 |   0.0088 |         7 | 0.0645 |                    0.048  |                         10 |                 0.002  |                     0.0649 |                        0.0386 |                          10 |                  0.002  |                         0.3555 |
| prefrontal    | hybrid_finetune_lejepa_guided   |           10 |   0.0013 |         6 | 0.4922 |                    0.0065 |                          9 |                 0.0098 |                     0.0077 |                        0.0078 |                           9 |                  0.0059 |                         0.051  |
| prefrontal    | hybrid_finetune_lejepa_unguided |           10 |   0.0016 |         5 | 0.4922 |                    0.0034 |                          9 |                 0.0137 |                     0.0036 |                        0.0035 |                           9 |                  0.0195 |                         0.0251 |
| prefrontal    | hybrid_finetune_mae             |           10 |   0.0023 |         5 | 0.4316 |                    0.0142 |                          9 |                 0.0039 |                     0.0181 |                        0.0139 |                           9 |                  0.0039 |                         0.1033 |
| prefrontal    | hybrid_finetune_random0         |           10 |  -0.0005 |         5 | 1      |                    0.0071 |                          9 |                 0.0039 |                     0.011  |                        0.0061 |                          10 |                  0.002  |                         0.0708 |
| prefrontal    | hybrid_frozen_jepa_guided       |           10 |  -0.0005 |         3 | 0.4316 |                   -0.0021 |                          4 |                 0.084  |                    -0.0037 |                        0.0054 |                           3 |                  0.0645 |                        -0.0335 |
| prefrontal    | hybrid_frozen_jepa_unguided     |           10 |   0.0092 |         8 | 0.1602 |                    0.0367 |                          9 |                 0.0039 |                     0.0328 |                        0.0373 |                           8 |                  0.0137 |                         0.2302 |
| prefrontal    | hybrid_frozen_lejepa_guided     |           10 |   0.0009 |         6 | 0.8457 |                    0.0033 |                          8 |                 0.0273 |                     0.0007 |                        0.003  |                           6 |                  0.4316 |                         0.0064 |
| prefrontal    | hybrid_frozen_lejepa_unguided   |           10 |  -0.0001 |         4 | 0.9219 |                    0.0006 |                          7 |                 0.3223 |                    -0.0004 |                        0.0016 |                           4 |                  0.625  |                        -0.0029 |
| prefrontal    | hybrid_frozen_mae               |           10 |  -0.0006 |         5 | 0.8457 |                    0.0052 |                          8 |                 0.084  |                     0.0103 |                        0.0135 |                           8 |                  0.0488 |                         0.074  |
| prefrontal    | hybrid_frozen_random0           |           10 |   0.0004 |         5 | 0.9219 |                    0.0023 |                          8 |                 0.0645 |                     0.0015 |                        0.0039 |                           7 |                  0.2754 |                         0.0113 |
| prefrontal    | neural_finetune_jepa_unguided   |           10 |   0.0114 |         9 | 0.0137 |                    0.0492 |                         10 |                 0.002  |                     0.0659 |                        0.0352 |                          10 |                  0.002  |                         0.3483 |
| prefrontal    | neural_finetune_lejepa_guided   |           10 |   0.0023 |         8 | 0.1309 |                    0.0073 |                          9 |                 0.0039 |                     0.011  |                        0.0084 |                           9 |                  0.0059 |                         0.0754 |
| prefrontal    | neural_finetune_lejepa_unguided |           10 |   0.0018 |         6 | 0.4922 |                    0.0056 |                          9 |                 0.0059 |                     0.0068 |                        0.0058 |                           9 |                  0.0137 |                         0.0465 |
| prefrontal    | neural_finetune_mae             |           10 |   0.0042 |         6 | 0.375  |                    0.0159 |                          9 |                 0.0059 |                     0.0221 |                        0.0179 |                           9 |                  0.0098 |                         0.1344 |

#### Readings: residual_r_specific vs residual_r_matched (SSL-27)

| config                          | group         |   mean_diff_matched |   mean_diff_rrs |   n_pos_matched |   n_pos_rrs |   p_wilcoxon_matched |   p_wilcoxon_rrs | reading_rrs   | reading_matched   | changed   |
|:--------------------------------|:--------------|--------------------:|----------------:|----------------:|------------:|---------------------:|-----------------:|:--------------|:------------------|:----------|
| hybrid_finetune_jepa_unguided   | contralateral |              0.0244 |          0.0388 |              10 |          10 |               0.002  |           0.002  | finding (+)   | finding (+)       | False     |
| hybrid_finetune_jepa_unguided   | frontal       |              0.0347 |          0.0464 |              10 |          10 |               0.002  |           0.002  | finding (+)   | finding (+)       | False     |
| hybrid_finetune_jepa_unguided   | ipsilateral   |              0.0083 |          0.0133 |               7 |           8 |               0.0488 |           0.0273 | finding (+)   | finding (+)       | False     |
| hybrid_finetune_jepa_unguided   | occipital     |              0.0336 |          0.0383 |              10 |           9 |               0.002  |           0.0039 | finding (+)   | finding (+)       | False     |
| hybrid_finetune_jepa_unguided   | prefrontal    |              0.048  |          0.0649 |              10 |          10 |               0.002  |           0.002  | finding (+)   | finding (+)       | False     |
| hybrid_finetune_lejepa_guided   | contralateral |              0.0275 |          0.0523 |               8 |          10 |               0.0137 |           0.002  | finding (+)   | finding (+)       | False     |
| hybrid_finetune_lejepa_guided   | frontal       |              0.0045 |          0.0094 |               7 |           7 |               0.4922 |           0.1602 | not shown     | not shown         | False     |
| hybrid_finetune_lejepa_guided   | ipsilateral   |              0.0071 |          0.0146 |               8 |           8 |               0.2324 |           0.0195 | finding (+)   | not shown         | True      |
| hybrid_finetune_lejepa_guided   | occipital     |              0.035  |          0.0514 |              10 |          10 |               0.002  |           0.002  | finding (+)   | finding (+)       | False     |
| hybrid_finetune_lejepa_guided   | prefrontal    |              0.0065 |          0.0077 |               9 |           9 |               0.0098 |           0.0059 | finding (+)   | finding (+)       | False     |
| hybrid_finetune_lejepa_unguided | contralateral |              0.0304 |          0.0565 |              10 |          10 |               0.002  |           0.002  | finding (+)   | finding (+)       | False     |
| hybrid_finetune_lejepa_unguided | frontal       |              0.0045 |          0.0088 |               7 |           6 |               0.3223 |           0.084  | not shown     | not shown         | False     |
| hybrid_finetune_lejepa_unguided | ipsilateral   |              0.0103 |          0.0166 |               9 |           9 |               0.0195 |           0.0098 | finding (+)   | finding (+)       | False     |
| hybrid_finetune_lejepa_unguided | occipital     |              0.0435 |          0.0579 |              10 |          10 |               0.002  |           0.002  | finding (+)   | finding (+)       | False     |
| hybrid_finetune_lejepa_unguided | prefrontal    |              0.0034 |          0.0036 |               9 |           9 |               0.0137 |           0.0195 | finding (+)   | finding (+)       | False     |
| hybrid_finetune_mae             | contralateral |              0.028  |          0.0497 |              10 |          10 |               0.002  |           0.002  | finding (+)   | finding (+)       | False     |
| hybrid_finetune_mae             | frontal       |              0.01   |          0.0152 |               9 |          10 |               0.0098 |           0.002  | finding (+)   | finding (+)       | False     |
| hybrid_finetune_mae             | ipsilateral   |              0.0068 |          0.0094 |               8 |           6 |               0.084  |           0.1934 | not shown     | not shown         | False     |
| hybrid_finetune_mae             | occipital     |              0.0423 |          0.0581 |              10 |          10 |               0.002  |           0.002  | finding (+)   | finding (+)       | False     |
| hybrid_finetune_mae             | prefrontal    |              0.0142 |          0.0181 |               9 |           9 |               0.0039 |           0.0039 | finding (+)   | finding (+)       | False     |
| hybrid_finetune_random0         | contralateral |              0.0316 |          0.0572 |               9 |          10 |               0.0039 |           0.002  | finding (+)   | finding (+)       | False     |
| hybrid_finetune_random0         | frontal       |              0.0159 |          0.0197 |               8 |          10 |               0.0098 |           0.002  | finding (+)   | finding (+)       | False     |
| hybrid_finetune_random0         | ipsilateral   |              0.0091 |          0.0096 |               9 |           7 |               0.0195 |           0.0645 | not shown     | finding (+)       | True      |
| hybrid_finetune_random0         | occipital     |              0.0324 |          0.0475 |              10 |          10 |               0.002  |           0.002  | finding (+)   | finding (+)       | False     |
| hybrid_finetune_random0         | prefrontal    |              0.0071 |          0.011  |               9 |          10 |               0.0039 |           0.002  | finding (+)   | finding (+)       | False     |
| hybrid_frozen_jepa_guided       | contralateral |              0.0092 |          0.0284 |               7 |           9 |               0.2324 |           0.0098 | finding (+)   | not shown         | True      |
| hybrid_frozen_jepa_guided       | frontal       |              0.0139 |          0.0132 |               8 |           8 |               0.0371 |           0.084  | not shown     | finding (+)       | True      |
| hybrid_frozen_jepa_guided       | ipsilateral   |              0.0031 |          0.01   |               7 |           7 |               0.4316 |           0.1055 | not shown     | not shown         | False     |
| hybrid_frozen_jepa_guided       | occipital     |              0.0042 |          0.0083 |               7 |           7 |               0.375  |           0.375  | not shown     | not shown         | False     |
| hybrid_frozen_jepa_guided       | prefrontal    |             -0.0021 |         -0.0037 |               4 |           3 |               0.084  |           0.0645 | not shown     | not shown         | False     |
| hybrid_frozen_jepa_unguided     | contralateral |              0.0098 |          0.0264 |               8 |           9 |               0.0371 |           0.0039 | finding (+)   | finding (+)       | False     |
| hybrid_frozen_jepa_unguided     | frontal       |              0.031  |          0.0239 |               9 |           7 |               0.0059 |           0.1602 | not shown     | finding (+)       | True      |
| hybrid_frozen_jepa_unguided     | ipsilateral   |              0.0053 |          0.0132 |               7 |           9 |               0.1602 |           0.0371 | finding (+)   | not shown         | True      |
| hybrid_frozen_jepa_unguided     | occipital     |              0.0103 |          0.0123 |               7 |           8 |               0.0273 |           0.0488 | finding (+)   | finding (+)       | False     |
| hybrid_frozen_jepa_unguided     | prefrontal    |              0.0367 |          0.0328 |               9 |           8 |               0.0039 |           0.0137 | finding (+)   | finding (+)       | False     |
| hybrid_frozen_lejepa_guided     | contralateral |              0.0177 |          0.0429 |               8 |           8 |               0.1055 |           0.0137 | finding (+)   | not shown         | True      |
| hybrid_frozen_lejepa_guided     | frontal       |              0.0167 |          0.0173 |               8 |           9 |               0.0098 |           0.0098 | finding (+)   | finding (+)       | False     |
| hybrid_frozen_lejepa_guided     | ipsilateral   |              0.0006 |          0.0125 |               5 |           7 |               1      |           0.0488 | finding (+)   | not shown         | True      |
| hybrid_frozen_lejepa_guided     | occipital     |              0.0114 |          0.0117 |               8 |           7 |               0.0488 |           0.1055 | not shown     | finding (+)       | True      |
| hybrid_frozen_lejepa_guided     | prefrontal    |              0.0033 |          0.0007 |               8 |           6 |               0.0273 |           0.4316 | not shown     | finding (+)       | True      |
| hybrid_frozen_lejepa_unguided   | contralateral |              0.0301 |          0.0524 |               9 |          10 |               0.0059 |           0.002  | finding (+)   | finding (+)       | False     |
| hybrid_frozen_lejepa_unguided   | frontal       |              0.0113 |          0.0093 |               8 |           6 |               0.0098 |           0.1055 | not shown     | finding (+)       | True      |
| hybrid_frozen_lejepa_unguided   | ipsilateral   |              0.0105 |          0.0255 |               7 |           8 |               0.1055 |           0.0098 | finding (+)   | not shown         | True      |
| hybrid_frozen_lejepa_unguided   | occipital     |              0.0189 |          0.019  |               9 |           8 |               0.0195 |           0.084  | not shown     | finding (+)       | True      |
| hybrid_frozen_lejepa_unguided   | prefrontal    |              0.0006 |         -0.0004 |               7 |           4 |               0.3223 |           0.625  | not shown     | not shown         | False     |
| hybrid_frozen_mae               | contralateral |              0.016  |          0.0417 |               9 |          10 |               0.0273 |           0.002  | finding (+)   | finding (+)       | False     |
| hybrid_frozen_mae               | frontal       |              0.0086 |          0.0119 |               8 |           9 |               0.0645 |           0.0488 | finding (+)   | not shown         | True      |
| hybrid_frozen_mae               | ipsilateral   |              0.0063 |          0.0122 |               6 |           7 |               0.375  |           0.1309 | not shown     | not shown         | False     |
| hybrid_frozen_mae               | occipital     |              0.0101 |          0.0148 |               8 |           8 |               0.0645 |           0.0273 | finding (+)   | not shown         | True      |
| hybrid_frozen_mae               | prefrontal    |              0.0052 |          0.0103 |               8 |           8 |               0.084  |           0.0488 | finding (+)   | not shown         | True      |
| hybrid_frozen_random0           | contralateral |              0.0125 |          0.034  |               8 |           9 |               0.1309 |           0.0137 | finding (+)   | not shown         | True      |
| hybrid_frozen_random0           | frontal       |              0.0117 |          0.0091 |               9 |           7 |               0.0273 |           0.1309 | not shown     | finding (+)       | True      |
| hybrid_frozen_random0           | ipsilateral   |              0.0003 |          0.0079 |               5 |           8 |               0.4922 |           0.0273 | finding (+)   | not shown         | True      |
| hybrid_frozen_random0           | occipital     |              0.0033 |          0.0083 |               6 |           9 |               0.2324 |           0.0137 | finding (+)   | not shown         | True      |
| hybrid_frozen_random0           | prefrontal    |              0.0023 |          0.0015 |               8 |           7 |               0.0645 |           0.2754 | not shown     | not shown         | False     |
| neural_finetune_jepa_unguided   | contralateral |              0.0234 |          0.0389 |              10 |          10 |               0.002  |           0.002  | finding (+)   | finding (+)       | False     |
| neural_finetune_jepa_unguided   | frontal       |              0.0374 |          0.0464 |              10 |          10 |               0.002  |           0.002  | finding (+)   | finding (+)       | False     |
| neural_finetune_jepa_unguided   | ipsilateral   |              0.0119 |          0.017  |               7 |           8 |               0.0273 |           0.0137 | finding (+)   | finding (+)       | False     |
| neural_finetune_jepa_unguided   | occipital     |              0.0331 |          0.0412 |              10 |          10 |               0.002  |           0.002  | finding (+)   | finding (+)       | False     |
| neural_finetune_jepa_unguided   | prefrontal    |              0.0492 |          0.0659 |              10 |          10 |               0.002  |           0.002  | finding (+)   | finding (+)       | False     |
| neural_finetune_lejepa_guided   | contralateral |              0.0328 |          0.0555 |              10 |          10 |               0.002  |           0.002  | finding (+)   | finding (+)       | False     |
| neural_finetune_lejepa_guided   | frontal       |              0.0001 |          0.0034 |               4 |           4 |               1      |           0.8457 | not shown     | not shown         | False     |
| neural_finetune_lejepa_guided   | ipsilateral   |              0.0101 |          0.0171 |               6 |           8 |               0.2324 |           0.1055 | not shown     | not shown         | False     |
| neural_finetune_lejepa_guided   | occipital     |              0.0448 |          0.0633 |              10 |          10 |               0.002  |           0.002  | finding (+)   | finding (+)       | False     |
| neural_finetune_lejepa_guided   | prefrontal    |              0.0073 |          0.011  |               9 |           9 |               0.0039 |           0.0059 | finding (+)   | finding (+)       | False     |
| neural_finetune_lejepa_unguided | contralateral |              0.0311 |          0.0589 |              10 |          10 |               0.002  |           0.002  | finding (+)   | finding (+)       | False     |
| neural_finetune_lejepa_unguided | frontal       |              0.0082 |          0.0123 |               7 |           8 |               0.1602 |           0.0371 | finding (+)   | not shown         | True      |
| neural_finetune_lejepa_unguided | ipsilateral   |              0.0132 |          0.0185 |               8 |           8 |               0.0195 |           0.0195 | finding (+)   | finding (+)       | False     |
| neural_finetune_lejepa_unguided | occipital     |              0.048  |          0.0649 |              10 |          10 |               0.002  |           0.002  | finding (+)   | finding (+)       | False     |
| neural_finetune_lejepa_unguided | prefrontal    |              0.0056 |          0.0068 |               9 |           9 |               0.0059 |           0.0137 | finding (+)   | finding (+)       | False     |
| neural_finetune_mae             | contralateral |              0.032  |          0.0527 |              10 |          10 |               0.002  |           0.002  | finding (+)   | finding (+)       | False     |
| neural_finetune_mae             | frontal       |              0.0103 |          0.0152 |               9 |           9 |               0.0137 |           0.0137 | finding (+)   | finding (+)       | False     |
| neural_finetune_mae             | ipsilateral   |              0.0071 |          0.0071 |               7 |           5 |               0.1309 |           0.375  | not shown     | not shown         | False     |
| neural_finetune_mae             | occipital     |              0.0406 |          0.0581 |              10 |          10 |               0.002  |           0.002  | finding (+)   | finding (+)       | False     |
| neural_finetune_mae             | prefrontal    |              0.0159 |          0.0221 |               9 |           9 |               0.0059 |           0.0098 | finding (+)   | finding (+)       | False     |

#### Guided - unguided (difference of drops)

| a                             | b                               | group         | metric              |   mean_diff_of_drop |   n_pos |   n_subjects |   p_wilcoxon |
|:------------------------------|:--------------------------------|:--------------|:--------------------|--------------------:|--------:|-------------:|-------------:|
| hybrid_finetune_lejepa_guided | hybrid_finetune_lejepa_unguided | contralateral | r                   |              0.0013 |       4 |           10 |       0.8457 |
| hybrid_finetune_lejepa_guided | hybrid_finetune_lejepa_unguided | contralateral | residual_r_specific |             -0.0042 |       5 |           10 |       0.5566 |
| hybrid_finetune_lejepa_guided | hybrid_finetune_lejepa_unguided | contralateral | residual_r_matched  |             -0.0029 |       6 |           10 |       0.8457 |
| hybrid_finetune_lejepa_guided | hybrid_finetune_lejepa_unguided | frontal       | r                   |              0.0017 |       7 |           10 |       0.375  |
| hybrid_finetune_lejepa_guided | hybrid_finetune_lejepa_unguided | frontal       | residual_r_specific |              0.0005 |       5 |           10 |       0.9219 |
| hybrid_finetune_lejepa_guided | hybrid_finetune_lejepa_unguided | frontal       | residual_r_matched  |             -0      |       5 |           10 |       1      |
| hybrid_finetune_lejepa_guided | hybrid_finetune_lejepa_unguided | ipsilateral   | r                   |             -0.0002 |       7 |           10 |       0.7695 |
| hybrid_finetune_lejepa_guided | hybrid_finetune_lejepa_unguided | ipsilateral   | residual_r_specific |             -0.002  |       4 |           10 |       0.4922 |
| hybrid_finetune_lejepa_guided | hybrid_finetune_lejepa_unguided | ipsilateral   | residual_r_matched  |             -0.0032 |       4 |           10 |       0.625  |
| hybrid_finetune_lejepa_guided | hybrid_finetune_lejepa_unguided | occipital     | r                   |             -0.0017 |       4 |           10 |       0.4922 |
| hybrid_finetune_lejepa_guided | hybrid_finetune_lejepa_unguided | occipital     | residual_r_specific |             -0.0064 |       6 |           10 |       1      |
| hybrid_finetune_lejepa_guided | hybrid_finetune_lejepa_unguided | occipital     | residual_r_matched  |             -0.0086 |       4 |           10 |       0.1934 |
| hybrid_finetune_lejepa_guided | hybrid_finetune_lejepa_unguided | prefrontal    | r                   |             -0.0003 |       6 |           10 |       1      |
| hybrid_finetune_lejepa_guided | hybrid_finetune_lejepa_unguided | prefrontal    | residual_r_specific |              0.0041 |       7 |           10 |       0.084  |
| hybrid_finetune_lejepa_guided | hybrid_finetune_lejepa_unguided | prefrontal    | residual_r_matched  |              0.0031 |       8 |           10 |       0.084  |
| hybrid_frozen_jepa_guided     | hybrid_frozen_jepa_unguided     | contralateral | r                   |              0.0017 |       6 |           10 |       0.5566 |
| hybrid_frozen_jepa_guided     | hybrid_frozen_jepa_unguided     | contralateral | residual_r_specific |              0.002  |       7 |           10 |       0.4316 |
| hybrid_frozen_jepa_guided     | hybrid_frozen_jepa_unguided     | contralateral | residual_r_matched  |             -0.0007 |       5 |           10 |       1      |
| hybrid_frozen_jepa_guided     | hybrid_frozen_jepa_unguided     | frontal       | r                   |             -0.0085 |       4 |           10 |       0.2324 |
| hybrid_frozen_jepa_guided     | hybrid_frozen_jepa_unguided     | frontal       | residual_r_specific |             -0.0107 |       5 |           10 |       0.625  |
| hybrid_frozen_jepa_guided     | hybrid_frozen_jepa_unguided     | frontal       | residual_r_matched  |             -0.0172 |       3 |           10 |       0.084  |
| hybrid_frozen_jepa_guided     | hybrid_frozen_jepa_unguided     | ipsilateral   | r                   |             -0.0029 |       5 |           10 |       0.4922 |
| hybrid_frozen_jepa_guided     | hybrid_frozen_jepa_unguided     | ipsilateral   | residual_r_specific |             -0.0032 |       3 |           10 |       0.5566 |
| hybrid_frozen_jepa_guided     | hybrid_frozen_jepa_unguided     | ipsilateral   | residual_r_matched  |             -0.0022 |       6 |           10 |       0.8457 |
| hybrid_frozen_jepa_guided     | hybrid_frozen_jepa_unguided     | occipital     | r                   |             -0.0001 |       6 |           10 |       0.6953 |
| hybrid_frozen_jepa_guided     | hybrid_frozen_jepa_unguided     | occipital     | residual_r_specific |             -0.0041 |       5 |           10 |       0.375  |
| hybrid_frozen_jepa_guided     | hybrid_frozen_jepa_unguided     | occipital     | residual_r_matched  |             -0.0061 |       3 |           10 |       0.1309 |
| hybrid_frozen_jepa_guided     | hybrid_frozen_jepa_unguided     | prefrontal    | r                   |             -0.0097 |       3 |           10 |       0.1934 |
| hybrid_frozen_jepa_guided     | hybrid_frozen_jepa_unguided     | prefrontal    | residual_r_specific |             -0.0365 |       2 |           10 |       0.0098 |
| hybrid_frozen_jepa_guided     | hybrid_frozen_jepa_unguided     | prefrontal    | residual_r_matched  |             -0.0388 |       1 |           10 |       0.0039 |
| hybrid_frozen_lejepa_guided   | hybrid_frozen_lejepa_unguided   | contralateral | r                   |             -0.0064 |       1 |           10 |       0.0371 |
| hybrid_frozen_lejepa_guided   | hybrid_frozen_lejepa_unguided   | contralateral | residual_r_specific |             -0.0095 |       3 |           10 |       0.1602 |
| hybrid_frozen_lejepa_guided   | hybrid_frozen_lejepa_unguided   | contralateral | residual_r_matched  |             -0.0124 |       2 |           10 |       0.0645 |
| hybrid_frozen_lejepa_guided   | hybrid_frozen_lejepa_unguided   | frontal       | r                   |             -0.0004 |       5 |           10 |       0.6953 |
| hybrid_frozen_lejepa_guided   | hybrid_frozen_lejepa_unguided   | frontal       | residual_r_specific |              0.008  |       6 |           10 |       0.1934 |
| hybrid_frozen_lejepa_guided   | hybrid_frozen_lejepa_unguided   | frontal       | residual_r_matched  |              0.0055 |       8 |           10 |       0.1934 |
| hybrid_frozen_lejepa_guided   | hybrid_frozen_lejepa_unguided   | ipsilateral   | r                   |             -0.0007 |       5 |           10 |       1      |
| hybrid_frozen_lejepa_guided   | hybrid_frozen_lejepa_unguided   | ipsilateral   | residual_r_specific |             -0.013  |       3 |           10 |       0.0645 |
| hybrid_frozen_lejepa_guided   | hybrid_frozen_lejepa_unguided   | ipsilateral   | residual_r_matched  |             -0.0099 |       4 |           10 |       0.2324 |
| hybrid_frozen_lejepa_guided   | hybrid_frozen_lejepa_unguided   | occipital     | r                   |              0.0021 |       5 |           10 |       0.625  |
| hybrid_frozen_lejepa_guided   | hybrid_frozen_lejepa_unguided   | occipital     | residual_r_specific |             -0.0074 |       4 |           10 |       0.5566 |
| hybrid_frozen_lejepa_guided   | hybrid_frozen_lejepa_unguided   | occipital     | residual_r_matched  |             -0.0075 |       3 |           10 |       0.0645 |
| hybrid_frozen_lejepa_guided   | hybrid_frozen_lejepa_unguided   | prefrontal    | r                   |              0.001  |       6 |           10 |       0.7695 |
| hybrid_frozen_lejepa_guided   | hybrid_frozen_lejepa_unguided   | prefrontal    | residual_r_specific |              0.0011 |       7 |           10 |       0.2324 |
| hybrid_frozen_lejepa_guided   | hybrid_frozen_lejepa_unguided   | prefrontal    | residual_r_matched  |              0.0027 |       8 |           10 |       0.0273 |
| neural_finetune_lejepa_guided | neural_finetune_lejepa_unguided | contralateral | r                   |              0.001  |       6 |           10 |       0.5566 |
| neural_finetune_lejepa_guided | neural_finetune_lejepa_unguided | contralateral | residual_r_specific |             -0.0035 |       4 |           10 |       0.5566 |
| neural_finetune_lejepa_guided | neural_finetune_lejepa_unguided | contralateral | residual_r_matched  |              0.0017 |       5 |           10 |       0.7695 |
| neural_finetune_lejepa_guided | neural_finetune_lejepa_unguided | frontal       | r                   |              0.0034 |       4 |           10 |       0.8457 |
| neural_finetune_lejepa_guided | neural_finetune_lejepa_unguided | frontal       | residual_r_specific |             -0.009  |       3 |           10 |       0.1055 |
| neural_finetune_lejepa_guided | neural_finetune_lejepa_unguided | frontal       | residual_r_matched  |             -0.0082 |       4 |           10 |       0.375  |
| neural_finetune_lejepa_guided | neural_finetune_lejepa_unguided | ipsilateral   | r                   |             -0.0018 |       4 |           10 |       0.4922 |
| neural_finetune_lejepa_guided | neural_finetune_lejepa_unguided | ipsilateral   | residual_r_specific |             -0.0014 |       5 |           10 |       0.7695 |
| neural_finetune_lejepa_guided | neural_finetune_lejepa_unguided | ipsilateral   | residual_r_matched  |             -0.0031 |       4 |           10 |       0.5566 |
| neural_finetune_lejepa_guided | neural_finetune_lejepa_unguided | occipital     | r                   |              0.0022 |       6 |           10 |       0.2754 |
| neural_finetune_lejepa_guided | neural_finetune_lejepa_unguided | occipital     | residual_r_specific |             -0.0016 |       6 |           10 |       0.6953 |
| neural_finetune_lejepa_guided | neural_finetune_lejepa_unguided | occipital     | residual_r_matched  |             -0.0032 |       4 |           10 |       1      |
| neural_finetune_lejepa_guided | neural_finetune_lejepa_unguided | prefrontal    | r                   |              0.0005 |       5 |           10 |       0.7695 |
| neural_finetune_lejepa_guided | neural_finetune_lejepa_unguided | prefrontal    | residual_r_specific |              0.0043 |       9 |           10 |       0.0039 |
| neural_finetune_lejepa_guided | neural_finetune_lejepa_unguided | prefrontal    | residual_r_matched  |              0.0017 |       6 |           10 |       0.1602 |

| a                             | group         |   mean_diff_matched |   mean_diff_rrs |   n_pos_matched |   n_pos_rrs |   p_wilcoxon_matched |   p_wilcoxon_rrs | reading_rrs   | reading_matched   | changed   |
|:------------------------------|:--------------|--------------------:|----------------:|----------------:|------------:|---------------------:|-----------------:|:--------------|:------------------|:----------|
| hybrid_finetune_lejepa_guided | contralateral |             -0.0029 |         -0.0042 |               6 |           5 |               0.8457 |           0.5566 | not shown     | not shown         | False     |
| hybrid_finetune_lejepa_guided | frontal       |             -0      |          0.0005 |               5 |           5 |               1      |           0.9219 | not shown     | not shown         | False     |
| hybrid_finetune_lejepa_guided | ipsilateral   |             -0.0032 |         -0.002  |               4 |           4 |               0.625  |           0.4922 | not shown     | not shown         | False     |
| hybrid_finetune_lejepa_guided | occipital     |             -0.0086 |         -0.0064 |               4 |           6 |               0.1934 |           1      | not shown     | not shown         | False     |
| hybrid_finetune_lejepa_guided | prefrontal    |              0.0031 |          0.0041 |               8 |           7 |               0.084  |           0.084  | not shown     | not shown         | False     |
| hybrid_frozen_jepa_guided     | contralateral |             -0.0007 |          0.002  |               5 |           7 |               1      |           0.4316 | not shown     | not shown         | False     |
| hybrid_frozen_jepa_guided     | frontal       |             -0.0172 |         -0.0107 |               3 |           5 |               0.084  |           0.625  | not shown     | not shown         | False     |
| hybrid_frozen_jepa_guided     | ipsilateral   |             -0.0022 |         -0.0032 |               6 |           3 |               0.8457 |           0.5566 | not shown     | not shown         | False     |
| hybrid_frozen_jepa_guided     | occipital     |             -0.0061 |         -0.0041 |               3 |           5 |               0.1309 |           0.375  | not shown     | not shown         | False     |
| hybrid_frozen_jepa_guided     | prefrontal    |             -0.0388 |         -0.0365 |               1 |           2 |               0.0039 |           0.0098 | finding (-)   | finding (-)       | False     |
| hybrid_frozen_lejepa_guided   | contralateral |             -0.0124 |         -0.0095 |               2 |           3 |               0.0645 |           0.1602 | not shown     | not shown         | False     |
| hybrid_frozen_lejepa_guided   | frontal       |              0.0055 |          0.008  |               8 |           6 |               0.1934 |           0.1934 | not shown     | not shown         | False     |
| hybrid_frozen_lejepa_guided   | ipsilateral   |             -0.0099 |         -0.013  |               4 |           3 |               0.2324 |           0.0645 | not shown     | not shown         | False     |
| hybrid_frozen_lejepa_guided   | occipital     |             -0.0075 |         -0.0074 |               3 |           4 |               0.0645 |           0.5566 | not shown     | not shown         | False     |
| hybrid_frozen_lejepa_guided   | prefrontal    |              0.0027 |          0.0011 |               8 |           7 |               0.0273 |           0.2324 | not shown     | finding (+)       | True      |
| neural_finetune_lejepa_guided | contralateral |              0.0017 |         -0.0035 |               5 |           4 |               0.7695 |           0.5566 | not shown     | not shown         | False     |
| neural_finetune_lejepa_guided | frontal       |             -0.0082 |         -0.009  |               4 |           3 |               0.375  |           0.1055 | not shown     | not shown         | False     |
| neural_finetune_lejepa_guided | ipsilateral   |             -0.0031 |         -0.0014 |               4 |           5 |               0.5566 |           0.7695 | not shown     | not shown         | False     |
| neural_finetune_lejepa_guided | occipital     |             -0.0032 |         -0.0016 |               4 |           6 |               1      |           0.6953 | not shown     | not shown         | False     |
| neural_finetune_lejepa_guided | prefrontal    |              0.0017 |          0.0043 |               6 |           9 |               0.1602 |           0.0039 | finding (+)   | not shown         | True      |

#### Reproducibility vs stage 1

| config                        |   seed |   r_this |   r_stage1 |   rrs_this |   rrs_stage1 |
|:------------------------------|-------:|---------:|-----------:|-----------:|-------------:|
| hybrid_finetune_lejepa_guided |      1 |   0.8142 |     0.8116 |     0.1514 |       0.1439 |
| hybrid_finetune_random0       |      1 |   0.8161 |     0.8117 |     0.1546 |       0.1424 |
| hybrid_frozen_jepa_guided     |      1 |   0.8045 |     0.8045 |     0.1117 |       0.1119 |
| hybrid_frozen_jepa_unguided   |      1 |   0.8093 |     0.8097 |     0.1424 |       0.1463 |
| hybrid_frozen_lejepa_guided   |      1 |   0.8055 |     0.8056 |     0.1119 |       0.1119 |
| hybrid_frozen_lejepa_unguided |      1 |   0.8116 |     0.8116 |     0.1217 |       0.1218 |
| hybrid_frozen_mae             |      1 |   0.8033 |     0.8035 |     0.1386 |       0.1342 |
| hybrid_frozen_random0         |      1 |   0.8102 |     0.8105 |     0.1311 |       0.1322 |
| neural_finetune_lejepa_guided |      1 |   0.8194 |     0.8194 |     0.1462 |       0.1434 |

### A3. Experiment 2 (RQ2)

Source: `output/proposed-model/summary/experiment2/20261127-095122/` (summary.md; CSV files and the run list in config.yaml).

Setting fine-tune, phase-warp head, phase-warp encoder (lejepa_guided); ocular-only has no encoder. Test scores per LOSO subject, mean over 3 decoder seeds, then mean over 10 subjects. `head_floor`: the warp head at initialization (cue phase prior); `template_cue` is scored on the same samples. `*_seed_sd`: SD over seeds of the subject-mean score.

| branch       |      r |     r2 |   nrmse |   residual_r_specific |   residual_r_matched |   r_seed_sd |   residual_r_matched_seed_sd |   residual_r_specific_seed_sd |
|:-------------|-------:|-------:|--------:|----------------------:|---------------------:|------------:|-----------------------------:|------------------------------:|
| neural       | 0.8184 | 0.5267 |  0.2143 |                0.1459 |               0.1292 |      0.0013 |                       0.0019 |                        0.0035 |
| hybrid       | 0.815  | 0.5195 |  0.2163 |                0.1401 |               0.1214 |      0.003  |                       0.003  |                        0.0045 |
| ocular       | 0.8045 | 0.5183 |  0.2182 |                0.1047 |               0.096  |      0.0067 |                       0.0028 |                        0.015  |
| head_floor   | 0.8039 | 0.5284 |  0.2162 |                0.0333 |               0      |    nan      |                     nan      |                      nan      |
| template_cue | 0.8027 | 0.5244 |  0.2164 |              nan      |               0      |    nan      |                     nan      |                      nan      |

#### Paired comparisons (Wilcoxon over subjects)

residual_r_specific is not compared with the rigid floors (window effect, SSL-27); their residual_r_matched is 0.

| a      | b            | metric              |   mean_diff |   n_pos |   n_subjects |   p_wilcoxon |
|:-------|:-------------|:--------------------|------------:|--------:|-------------:|-------------:|
| hybrid | neural       | r                   |     -0.0034 |       6 |           10 |       0.8457 |
| hybrid | neural       | r2                  |     -0.0072 |       5 |           10 |       0.7695 |
| hybrid | neural       | nrmse               |      0.002  |       7 |           10 |       0.4316 |
| hybrid | neural       | residual_r_specific |     -0.0058 |       5 |           10 |       0.6953 |
| hybrid | neural       | residual_r_matched  |     -0.0078 |       3 |           10 |       0.3223 |
| hybrid | ocular       | r                   |      0.0105 |       5 |           10 |       0.5566 |
| hybrid | ocular       | r2                  |      0.0012 |       5 |           10 |       0.7695 |
| hybrid | ocular       | nrmse               |     -0.0018 |       5 |           10 |       1      |
| hybrid | ocular       | residual_r_specific |      0.0354 |       9 |           10 |       0.0371 |
| hybrid | ocular       | residual_r_matched  |      0.0253 |       6 |           10 |       0.1934 |
| neural | ocular       | r                   |      0.0139 |       7 |           10 |       0.084  |
| neural | ocular       | r2                  |      0.0084 |       7 |           10 |       0.6953 |
| neural | ocular       | nrmse               |     -0.0039 |       3 |           10 |       0.2754 |
| neural | ocular       | residual_r_specific |      0.0412 |       8 |           10 |       0.0371 |
| neural | ocular       | residual_r_matched  |      0.0331 |       7 |           10 |       0.0488 |
| neural | template_cue | r                   |      0.0157 |       5 |           10 |       0.4922 |
| neural | template_cue | r2                  |      0.0023 |       4 |           10 |       0.625  |
| neural | template_cue | nrmse               |     -0.0022 |       5 |           10 |       1      |
| neural | template_cue | residual_r_matched  |      0.1292 |      10 |           10 |       0.002  |
| hybrid | template_cue | r                   |      0.0123 |       3 |           10 |       0.8457 |
| hybrid | template_cue | r2                  |     -0.0049 |       3 |           10 |       0.4922 |
| hybrid | template_cue | nrmse               |     -0.0001 |       7 |           10 |       0.6953 |
| hybrid | template_cue | residual_r_matched  |      0.1214 |      10 |           10 |       0.002  |
| ocular | template_cue | r                   |      0.0018 |       3 |           10 |       0.6953 |
| ocular | template_cue | r2                  |     -0.0061 |       4 |           10 |       0.4316 |
| ocular | template_cue | nrmse               |      0.0017 |       6 |           10 |       0.4316 |
| ocular | template_cue | residual_r_matched  |      0.096  |      10 |           10 |       0.002  |
| neural | head_floor   | r                   |      0.0145 |       5 |           10 |       0.5566 |
| neural | head_floor   | r2                  |     -0.0016 |       4 |           10 |       0.625  |
| neural | head_floor   | nrmse               |     -0.0019 |       5 |           10 |       1      |
| neural | head_floor   | residual_r_matched  |      0.1292 |      10 |           10 |       0.002  |
| hybrid | head_floor   | r                   |      0.0111 |       3 |           10 |       0.9219 |
| hybrid | head_floor   | r2                  |     -0.0089 |       3 |           10 |       0.4316 |
| hybrid | head_floor   | nrmse               |      0.0002 |       7 |           10 |       0.625  |
| hybrid | head_floor   | residual_r_matched  |      0.1214 |      10 |           10 |       0.002  |
| ocular | head_floor   | r                   |      0.0006 |       5 |           10 |       0.625  |
| ocular | head_floor   | r2                  |     -0.0101 |       4 |           10 |       0.3223 |
| ocular | head_floor   | nrmse               |      0.002  |       6 |           10 |       0.375  |
| ocular | head_floor   | residual_r_matched  |      0.096  |      10 |           10 |       0.002  |

#### Trial-specific readings: residual_r_specific vs residual_r_matched (SSL-27)

Finding only if p < 0.05 on residual_r_matched (uncorrected). Matched from output/proposed-model/rescoring/matched/20261126-083428.

| a      | b      |   mean_diff_matched |   mean_diff_rrs |   n_pos_matched |   n_pos_rrs |   p_wilcoxon_matched |   p_wilcoxon_rrs | reading_rrs   | reading_matched   | changed   |
|:-------|:-------|--------------------:|----------------:|----------------:|------------:|---------------------:|-----------------:|:--------------|:------------------|:----------|
| hybrid | neural |             -0.0078 |         -0.0058 |               3 |           5 |               0.3223 |           0.6953 | not shown     | not shown         | False     |
| hybrid | ocular |              0.0253 |          0.0354 |               6 |           9 |               0.1934 |           0.0371 | finding (+)   | not shown         | True      |
| neural | ocular |              0.0331 |          0.0412 |               7 |           8 |               0.0488 |           0.0371 | finding (+)   | finding (+)       | False     |

#### Neural-branch group occlusion (seed 1, `exp1-occl`)

Drop = full - occluded per test subject; the group is zeroed in the neural input only, ocular proxies intact. `p_*`: Wilcoxon of the drop against 0; `rel_drop_*`: mean drop / mean full score. Matched drops from output/proposed-model/rescoring/occlusion/20261127-015811.

| group         | branch   |   n_subjects |   drop_residual_r_matched |   n_pos_residual_r_matched |   p_residual_r_matched |   drop_residual_r_specific |   n_pos_residual_r_specific |   p_residual_r_specific |   rel_drop_residual_r_specific |   drop_r |   n_pos_r |    p_r |
|:--------------|:---------|-------------:|--------------------------:|---------------------------:|-----------------------:|---------------------------:|----------------------------:|------------------------:|-------------------------------:|---------:|----------:|-------:|
| prefrontal    | hybrid   |           10 |                    0.0065 |                          9 |                 0.0098 |                     0.0077 |                           9 |                  0.0059 |                         0.051  |   0.0013 |         6 | 0.4922 |
| prefrontal    | neural   |           10 |                    0.0073 |                          9 |                 0.0039 |                     0.011  |                           9 |                  0.0059 |                         0.0754 |   0.0023 |         8 | 0.1309 |
| frontal       | hybrid   |           10 |                    0.0045 |                          7 |                 0.4922 |                     0.0094 |                           7 |                  0.1602 |                         0.0619 |   0.0072 |         4 | 1      |
| frontal       | neural   |           10 |                    0.0001 |                          4 |                 1      |                     0.0034 |                           4 |                  0.8457 |                         0.023  |   0.0087 |         5 | 0.9219 |
| occipital     | hybrid   |           10 |                    0.035  |                         10 |                 0.002  |                     0.0514 |                          10 |                  0.002  |                         0.3397 |   0.0115 |         9 | 0.0137 |
| occipital     | neural   |           10 |                    0.0448 |                         10 |                 0.002  |                     0.0633 |                          10 |                  0.002  |                         0.4331 |   0.0161 |        10 | 0.002  |
| contralateral | hybrid   |           10 |                    0.0275 |                          8 |                 0.0137 |                     0.0523 |                          10 |                  0.002  |                         0.3452 |   0.0184 |        10 | 0.002  |
| contralateral | neural   |           10 |                    0.0328 |                         10 |                 0.002  |                     0.0555 |                          10 |                  0.002  |                         0.3794 |   0.0161 |         9 | 0.0195 |
| ipsilateral   | hybrid   |           10 |                    0.0071 |                          8 |                 0.2324 |                     0.0146 |                           8 |                  0.0195 |                         0.0963 |   0.0034 |         6 | 0.2324 |
| ipsilateral   | neural   |           10 |                    0.0101 |                          6 |                 0.2324 |                     0.0171 |                           8 |                  0.1055 |                         0.1169 |   0.0042 |         6 | 0.3223 |

##### Occlusion readings: residual_r_specific vs residual_r_matched

| branch   | group         |   mean_diff_matched |   mean_diff_rrs |   n_pos_matched |   n_pos_rrs |   p_wilcoxon_matched |   p_wilcoxon_rrs | reading_rrs   | reading_matched   | changed   |
|:---------|:--------------|--------------------:|----------------:|----------------:|------------:|---------------------:|-----------------:|:--------------|:------------------|:----------|
| hybrid   | contralateral |              0.0275 |          0.0523 |               8 |          10 |               0.0137 |           0.002  | finding (+)   | finding (+)       | False     |
| hybrid   | frontal       |              0.0045 |          0.0094 |               7 |           7 |               0.4922 |           0.1602 | not shown     | not shown         | False     |
| hybrid   | ipsilateral   |              0.0071 |          0.0146 |               8 |           8 |               0.2324 |           0.0195 | finding (+)   | not shown         | True      |
| hybrid   | occipital     |              0.035  |          0.0514 |              10 |          10 |               0.002  |           0.002  | finding (+)   | finding (+)       | False     |
| hybrid   | prefrontal    |              0.0065 |          0.0077 |               9 |           9 |               0.0098 |           0.0059 | finding (+)   | finding (+)       | False     |
| neural   | contralateral |              0.0328 |          0.0555 |              10 |          10 |               0.002  |           0.002  | finding (+)   | finding (+)       | False     |
| neural   | frontal       |              0.0001 |          0.0034 |               4 |           4 |               1      |           0.8457 | not shown     | not shown         | False     |
| neural   | ipsilateral   |              0.0101 |          0.0171 |               6 |           8 |               0.2324 |           0.1055 | not shown     | not shown         | False     |
| neural   | occipital     |              0.0448 |          0.0633 |              10 |          10 |               0.002  |           0.002  | finding (+)   | finding (+)       | False     |
| neural   | prefrontal    |              0.0073 |          0.011  |               9 |           9 |               0.0039 |           0.0059 | finding (+)   | finding (+)       | False     |

##### Hybrid - neural (difference of drops)

| group         | metric              |   mean_diff |   n_pos |   n_subjects |   p_wilcoxon |
|:--------------|:--------------------|------------:|--------:|-------------:|-------------:|
| prefrontal    | residual_r_specific |     -0.0033 |       2 |           10 |       0.084  |
| prefrontal    | residual_r_matched  |     -0.0009 |       5 |           10 |       0.5566 |
| frontal       | residual_r_specific |      0.006  |       7 |           10 |       0.2324 |
| frontal       | residual_r_matched  |      0.0044 |       6 |           10 |       0.625  |
| occipital     | residual_r_specific |     -0.0119 |       6 |           10 |       1      |
| occipital     | residual_r_matched  |     -0.0099 |       3 |           10 |       0.3223 |
| contralateral | residual_r_specific |     -0.0032 |       4 |           10 |       0.5566 |
| contralateral | residual_r_matched  |     -0.0053 |       4 |           10 |       0.375  |
| ipsilateral   | residual_r_specific |     -0.0025 |       5 |           10 |       0.7695 |
| ipsilateral   | residual_r_matched  |     -0.003  |       5 |           10 |       0.625  |

| group         |   mean_diff_matched |   mean_diff_rrs |   n_pos_matched |   n_pos_rrs |   p_wilcoxon_matched |   p_wilcoxon_rrs | reading_rrs   | reading_matched   | changed   |
|:--------------|--------------------:|----------------:|----------------:|------------:|---------------------:|-----------------:|:--------------|:------------------|:----------|
| contralateral |             -0.0053 |         -0.0032 |               4 |           4 |               0.375  |           0.5566 | not shown     | not shown         | False     |
| frontal       |              0.0044 |          0.006  |               6 |           7 |               0.625  |           0.2324 | not shown     | not shown         | False     |
| ipsilateral   |             -0.003  |         -0.0025 |               5 |           5 |               0.625  |           0.7695 | not shown     | not shown         | False     |
| occipital     |             -0.0099 |         -0.0119 |               3 |           6 |               0.3223 |           1      | not shown     | not shown         | False     |
| prefrontal    |             -0.0009 |         -0.0033 |               5 |           2 |               0.5566 |           0.084  | not shown     | not shown         | False     |

#### Reference: diagnostics stage (CNN-LSTM direct, uncleaned, test)

Prefrontal-only control (input Fp1/Fp2 only) and all-channel model:

| model                            |      r |   residual_r_specific |
|:---------------------------------|-------:|----------------------:|
| CNN-LSTM direct, all 32 channels | 0.5877 |                0.1344 |
| CNN-LSTM direct, Fp1/Fp2 only    | 0.3624 |                0.0624 |

Group-occlusion drops of the all-channel model:

| occluded      |   drop_r |   drop_residual_r_specific |
|:--------------|---------:|---------------------------:|
| contralateral |   0.1297 |                     0.05   |
| ipsilateral   |   0.0752 |                     0.0279 |
| occipital     |   0.088  |                     0.0645 |
| prefrontal    |   0.061  |                     0.0439 |

Figure: `experiment2.png`.

### A4. Experiment 3 (RQ3)

Source: `output/proposed-model/summary/experiment3/20261206-152309/` (summary.md; CSV files and the run list in config.yaml).

Fine-tune, hybrid input, lejepa_guided encoder, LOSO over the 10 main subjects. Per-subject values are averaged over decoder seeds first; mean ± SD over subjects. `residual_r_matched` is the main trial-specific metric (SSL-27); `residual_r_specific` is shown next to it and is not compared with the rigid floors.

#### Main table

| model | seeds | r | R² | NRMSE | residual_r_matched | residual_r_specific |
|---|---|---|---|---|---|---|
| template_cue | - | 0.803 ± 0.100 | 0.524 ± 0.162 | 0.216 ± 0.033 | 0.000 ± 0.000 | – |
| head floor (cue_phi) | - | 0.804 ± 0.096 | 0.528 ± 0.157 | 0.216 ± 0.032 | 0.000 ± 0.000 | – |
| direct | 1 2 3 | 0.538 ± 0.153 | 0.123 ± 0.192 | 0.300 ± 0.033 | 0.086 ± 0.073 | 0.117 ± 0.063 |
| residual | 1 2 3 | 0.810 ± 0.086 | 0.519 ± 0.145 | 0.216 ± 0.031 | 0.119 ± 0.049 | 0.144 ± 0.038 |
| global_warp | 1 2 3 | 0.813 ± 0.063 | 0.506 ± 0.124 | 0.219 ± 0.026 | 0.144 ± 0.068 | 0.162 ± 0.061 |
| phase-warp | 1 2 3 | 0.815 ± 0.059 | 0.520 ± 0.118 | 0.216 ± 0.026 | 0.129 ± 0.065 | 0.149 ± 0.060 |

#### Paired comparisons (Wilcoxon over subjects)

| comparison | metric | mean diff | n+ / n | p |
|---|---|---|---|---|
| direct - template_cue | r | -0.2651 | 1 / 10 | 0.0039 |
| direct - template_cue | r2 | -0.4016 | 1 / 10 | 0.0039 |
| direct - template_cue | nrmse | +0.0833 | 10 / 10 | 0.0020 |
| direct - template_cue | residual_r_matched | +0.0862 | 10 / 10 | 0.0020 |
| direct - head floor | r | -0.2663 | 1 / 10 | 0.0039 |
| direct - head floor | r2 | -0.4056 | 1 / 10 | 0.0039 |
| direct - head floor | nrmse | +0.0835 | 10 / 10 | 0.0020 |
| direct - head floor | residual_r_matched | +0.0862 | 10 / 10 | 0.0020 |
| direct - phase-warp | r | -0.2778 | 1 / 10 | 0.0039 |
| direct - phase-warp | r2 | -0.3972 | 0 / 10 | 0.0020 |
| direct - phase-warp | nrmse | +0.0835 | 10 / 10 | 0.0020 |
| direct - phase-warp | residual_r_matched | -0.0427 | 2 / 10 | 0.0137 |
| direct - phase-warp | residual_r_specific | -0.0318 | 2 / 10 | 0.0645 |
| residual - template_cue | r | +0.0077 | 6 / 10 | 0.3750 |
| residual - template_cue | r2 | -0.0054 | 5 / 10 | 0.7695 |
| residual - template_cue | nrmse | -0.0001 | 4 / 10 | 1.0000 |
| residual - template_cue | residual_r_matched | +0.1194 | 10 / 10 | 0.0020 |
| residual - head floor | r | +0.0064 | 7 / 10 | 0.1602 |
| residual - head floor | r2 | -0.0094 | 4 / 10 | 0.6250 |
| residual - head floor | nrmse | +0.0002 | 6 / 10 | 0.8457 |
| residual - head floor | residual_r_matched | +0.1194 | 10 / 10 | 0.0020 |
| residual - phase-warp | r | -0.0050 | 5 / 10 | 0.8457 |
| residual - phase-warp | r2 | -0.0010 | 6 / 10 | 0.7695 |
| residual - phase-warp | nrmse | +0.0001 | 5 / 10 | 0.6250 |
| residual - phase-warp | residual_r_matched | -0.0095 | 6 / 10 | 0.8457 |
| residual - phase-warp | residual_r_specific | -0.0052 | 5 / 10 | 0.8457 |
| global_warp - template_cue | r | +0.0105 | 5 / 10 | 0.8457 |
| global_warp - template_cue | r2 | -0.0184 | 4 / 10 | 0.4922 |
| global_warp - template_cue | nrmse | +0.0026 | 6 / 10 | 0.4316 |
| global_warp - template_cue | residual_r_matched | +0.1438 | 10 / 10 | 0.0020 |
| global_warp - head floor | r | +0.0093 | 5 / 10 | 0.9219 |
| global_warp - head floor | r2 | -0.0224 | 4 / 10 | 0.3223 |
| global_warp - head floor | nrmse | +0.0029 | 6 / 10 | 0.5566 |
| global_warp - head floor | residual_r_matched | +0.1438 | 10 / 10 | 0.0020 |
| global_warp - phase-warp | r | -0.0022 | 5 / 10 | 0.7695 |
| global_warp - phase-warp | r2 | -0.0140 | 3 / 10 | 0.1309 |
| global_warp - phase-warp | nrmse | +0.0028 | 7 / 10 | 0.1934 |
| global_warp - phase-warp | residual_r_matched | +0.0149 | 7 / 10 | 0.1602 |
| global_warp - phase-warp | residual_r_specific | +0.0136 | 5 / 10 | 0.3750 |
| phase-warp - template_cue | r | +0.0127 | 3 / 10 | 0.9219 |
| phase-warp - template_cue | r2 | -0.0044 | 3 / 10 | 0.4316 |
| phase-warp - template_cue | nrmse | -0.0002 | 7 / 10 | 0.6953 |
| phase-warp - template_cue | residual_r_matched | +0.1289 | 10 / 10 | 0.0020 |
| phase-warp - head floor | r | +0.0114 | 3 / 10 | 0.9219 |
| phase-warp - head floor | r2 | -0.0084 | 3 / 10 | 0.4316 |
| phase-warp - head floor | nrmse | +0.0001 | 7 / 10 | 0.6250 |
| phase-warp - head floor | residual_r_matched | +0.1289 | 10 / 10 | 0.0020 |

#### Ablation (seed 1, paired with the full phase-warp head seed 1; SSL-33)

| ablation | metric | ablation | full | diff | n+ / n | p |
|---|---|---|---|---|---|---|
| no phase uncertainty | r | 0.754 | 0.812 | -0.0575 | 0 / 10 | 0.0020 |
| no phase uncertainty | r2 | 0.326 | 0.515 | -0.1887 | 0 / 10 | 0.0020 |
| no phase uncertainty | nrmse | 0.252 | 0.217 | +0.0352 | 10 / 10 | 0.0020 |
| no phase uncertainty | residual_r_matched | 0.048 | 0.130 | -0.0816 | 0 / 10 | 0.0020 |
| no phase uncertainty | residual_r_specific | 0.053 | 0.146 | -0.0937 | 0 / 10 | 0.0020 |
| no auxiliary head | r | 0.813 | 0.812 | +0.0018 | 6 / 10 | 0.6250 |
| no auxiliary head | r2 | 0.515 | 0.515 | +0.0001 | 4 / 10 | 0.6250 |
| no auxiliary head | nrmse | 0.217 | 0.217 | -0.0000 | 5 / 10 | 0.9219 |
| no auxiliary head | residual_r_matched | 0.122 | 0.130 | -0.0073 | 4 / 10 | 0.4316 |
| no auxiliary head | residual_r_specific | 0.139 | 0.146 | -0.0074 | 5 / 10 | 0.8457 |
| single template | r | 0.815 | 0.812 | +0.0035 | 7 / 10 | 0.1309 |
| single template | r2 | 0.520 | 0.515 | +0.0054 | 6 / 10 | 0.4922 |
| single template | nrmse | 0.216 | 0.217 | -0.0014 | 4 / 10 | 0.4922 |
| single template | residual_r_matched | 0.129 | 0.130 | -0.0010 | 6 / 10 | 0.9219 |
| single template | residual_r_specific | 0.146 | 0.146 | +0.0001 | 5 / 10 | 0.9219 |

#### Flexibility (subject means; prediction features on the whole stream)

Spread ratio: 0 rigid, 1 as variable as the targets. template_cue and the head floor are rigid (spread 0). DTW on every 5th sample.

| model                |   spread_ratio |   feature_r_peak_height |   feature_r_reach_distance |   feature_r_duration |   feature_r_peak_speed |   feature_r_onset_time |   dtw_rmse |   rmse |   timing_share |   residual_share |
|:---------------------|---------------:|------------------------:|---------------------------:|---------------------:|-----------------------:|-----------------------:|-----------:|-------:|---------------:|-----------------:|
| direct               |          2.892 |                  -0.023 |                     -0.035 |               -0.055 |                 -0.01  |                 -0.056 |      5.815 |  8.354 |          0.301 |          nan     |
| residual             |          0.706 |                   0.003 |                     -0.08  |                0.044 |                 -0.108 |                 -0.026 |      4.128 |  5.689 |          0.267 |            0.037 |
| global_warp          |          0.67  |                  -0.01  |                     -0.056 |                0.026 |                  0.041 |                  0.018 |      3.895 |  5.718 |          0.315 |            0.002 |
| phase-warp             |          0.655 |                   0.015 |                     -0.043 |               -0.004 |                  0.06  |                  0.018 |      3.925 |  5.68  |          0.306 |            0.004 |
| no phase uncertainty |          0.733 |                  -0.001 |                     -0.009 |                0.08  |                 -0.037 |                  0.092 |      3.918 |  6.728 |          0.407 |            0.02  |
| no auxiliary head    |          0.643 |                   0.014 |                     -0.06  |                0.02  |                  0.035 |                  0.01  |      3.948 |  5.691 |          0.304 |            0.003 |
| single template      |          0.622 |                  -0.003 |                     -0.04  |                0.018 |                  0.063 |                  0.012 |      3.9   |  5.636 |          0.304 |            0.004 |

Condition sensitivity: share of subjects whose heaviest − lightest difference has the target's sign.

| model                |   cond_same_sign_duration |   cond_same_sign_peak_height |
|:---------------------|--------------------------:|-----------------------------:|
| direct               |                      0.2  |                         0.7  |
| residual             |                      0.63 |                         0.57 |
| global_warp          |                      0.63 |                         0.77 |
| phase-warp             |                      0.53 |                         0.7  |
| no phase uncertainty |                      0.8  |                         0.5  |
| no auxiliary head    |                      0.7  |                         0.5  |
| single template      |                      0.6  |                         0.6  |

#### Efficiency

| model                |   parameters |   trainable |   epoch_s_median |   wall_min_mean |   patches_in_lift |   latency_ms_per_step_gpu |   latency_ms_per_step_cpu |   train_step_peak_gpu_mb | gpu                                |
|:---------------------|-------------:|------------:|-----------------:|----------------:|------------------:|--------------------------:|--------------------------:|-------------------------:|:-----------------------------------|
| direct               |       583963 |      583963 |            12.8  |          58.437 |                38 |                     0.071 |                     0.2   |                  662.167 | NVIDIA GeForce RTX 4050 Laptop GPU |
| residual             |       583963 |      583963 |            12.9  |          51.513 |                38 |                     0.178 |                     0.208 |                  662.346 | NVIDIA GeForce RTX 4050 Laptop GPU |
| global_warp          |       585124 |      585124 |            14.7  |          58.037 |                38 |                     0.157 |                     0.327 |                  662.941 | NVIDIA GeForce RTX 4050 Laptop GPU |
| phase-warp             |       584995 |      584995 |            14.4  |          57.69  |                38 |                     0.209 |                     0.351 |                  662.952 | NVIDIA GeForce RTX 4050 Laptop GPU |
| no phase uncertainty |       584866 |      584866 |            14.45 |          65.045 |               nan |                   nan     |                   nan     |                  nan     | nan                                |
| no auxiliary head    |       584995 |      584995 |            14.55 |          55.348 |               nan |                   nan     |                   nan     |                  nan     | nan                                |
| single template      |       584737 |      584737 |            14.2  |          53.033 |               nan |                   nan     |                   nan     |                  nan     | nan                                |


#### Reference rows (not paired; other decoders, EEG-only input)

| model           |   history_s | input       | seeds   | training                                        |   r_mean |   r_sd |   r2_mean |   nrmse_mean | source                                        |
|:----------------|------------:|:------------|:--------|:------------------------------------------------|---------:|-------:|----------:|-------------:|:----------------------------------------------|
| ridge (25 lags) |         0.5 | EEG (32 ch) | 1       | data-baselines protocol (lr grid / closed form) |    0.331 |  0.068 |    -0.002 |        0.33  | output/data-baselines/summary/models.md       |
| EEGNet          |         0.5 | EEG (32 ch) | 3       | data-baselines protocol (lr grid / closed form) |    0.449 |  0.075 |     0.021 |        0.323 | output/data-baselines/summary/models.md       |
| ShallowConvNet  |         0.5 | EEG (32 ch) | 3       | data-baselines protocol (lr grid / closed form) |    0.454 |  0.062 |     0.002 |        0.327 | output/data-baselines/summary/models.md       |
| CNN-LSTM        |         0.5 | EEG (32 ch) | 3       | data-baselines protocol (lr grid / closed form) |    0.499 |  0.091 |     0.039 |        0.317 | output/data-baselines/summary/models.md       |
| EEGNet          |         2   | EEG (32 ch) | 1 2 3   | history ablation, fixed lr 1e-3, wd 0.01        |    0.576 |  0.102 |     0.004 |        0.319 | output/diagnostics/history/summary/summary.md |
| CNN-LSTM        |         2   | EEG (32 ch) | 1 2 3   | history ablation, fixed lr 1e-3, wd 0.01        |    0.588 |  0.153 |     0.075 |        0.3   | output/diagnostics/history/summary/summary.md |

### A5. Experiment 4 (RQ4)

Source: `output/proposed-model/summary/experiment4/20261206-151435/` (summary.md; CSV files and the run list in config.yaml).

Fine-tune, hybrid input, phase-warp head, LOSO over the 10 main subjects. Fraction = share of each training subject's lifts (nested, stratified by weight condition, same subsets for both encoders, SSL-34); every label-derived part of a fold uses the subset, so template_cue and the head floor are given per fraction. 100 % = Experiment 1 runs. Per-subject values are averaged over decoder seeds first; mean ± SD over subjects. `residual_r_matched` is the main trial-specific metric (SSL-27).

Seeds per cell:

| encoder       |   5 |   10 |   25 |   50 |   100 |
|:--------------|----:|-----:|-----:|-----:|------:|
| lejepa_guided |   3 |    3 |    3 |    3 |     3 |
| scratch       |   3 |    3 |    3 |    3 |     3 |

Floor check: largest |floor difference| between encoders at the same fraction, seed and subject = 0.00e+00. 100 % residual_r_matched from `output/proposed-model/rescoring/matched/20261126-083428/scores.csv`.

#### Table per fraction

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

#### Primary readout: Δ(lejepa_guided − scratch) (Wilcoxon over subjects)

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

#### Encoder minus the floors of the same fraction (Wilcoxon over subjects)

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

### A6. Prior-work numbers (Job 4)

Source: `output/proposed-model/summary/prior-work/20261206-152251/` (summary.md; CSV files and the run list in config.yaml).

Prior-work numbers (contributor-jobs.md "Job 4", SSL-24 option A). No training, no data.

Every r below is copied from the paper (table or text location in ``source_location``). ``value_type``:
- ``reported``: the paper's own number (table cell or text);
- ``derived``: computed here from reported table cells (mean of the 12 per-subject columns of Jain & Kumar 2023
  Table 5, because its "Average" column equals the S12 column; selection of the best window per axis).
``r_mean`` is always derived here: the mean of the reported x, y, z values (no paper reports a mean over axes).

Comparability with this project: every paper scores from movement onset to the hand's return (this study: the scored lift
window of docs/protocol.md), uses zero-phase filters (non-causal; this study causal), normalizes the kinematics per axis to
[0, 1], and computes Pearson r over the concatenated test samples of a subject (this study: per trial, per axis, then
averaged). Within-subject rows are not comparable with our
LOSO setting at all. Experiment 3b reproduces the two inter-subject protocols on our data.

#### Inter-subject (closest to our setting)

| paper                                       | model                            | setting                                                              | subjects              | window                    | lag                                     |   r_x |   r_y |   r_z |   r_mean | value_type   | source_location                                            |
|:--------------------------------------------|:---------------------------------|:---------------------------------------------------------------------|:----------------------|:--------------------------|:----------------------------------------|------:|------:|------:|---------:|:-------------|:-----------------------------------------------------------|
| Jain & Kumar 2023, BSPC 86:105160           | CNN-LSTM                         | inter-subject, LOSO (train on the other 11)                          | 12 (S01-S12)          | 350 ms                    | 0 ms (window ends at the target sample) | 0.69  | 0.728 | 0.462 |    0.627 | reported     | Table 5 'Average' column, -350 to 0 ms; Sec. 4.2 text      |
| Jain & Kumar 2023, BSPC 86:105160           | MLP                              | inter-subject, LOSO (train on the other 11)                          | 12 (S01-S12)          | 350 ms                    | 0 ms (window ends at the target sample) | 0.631 | 0.673 | 0.495 |    0.6   | reported     | Table 5 'Average' column, -350 to 0 ms                     |
| Jain & Kumar 2023, BSPC 86:105160           | mLR                              | inter-subject, LOSO (train on the other 11)                          | 12 (S01-S12)          | 350 ms                    | 0 ms (window ends at the target sample) | 0.08  | 0.079 | 0.317 |    0.159 | reported     | Table 5 'Average' column, -350 to 0 ms                     |
| Jain & Kumar 2023, BSPC 86:105160           | mLR                              | inter-subject, LOSO (train on the other 11)                          | 12 (S01-S12)          | 350 ms                    | 0 ms                                    | 0.226 | 0.224 | 0.225 |    0.225 | derived      | Table 5, -350 to 0 ms, mean of S01-S12 columns             |
| Jain & Kumar 2023, BSPC 86:105160           | mLR                              | inter-subject, LOSO (train on the other 11); 10 main subjects scored | 10 (without S03, S06) | 350 ms                    | 0 ms                                    | 0.216 | 0.214 | 0.231 |    0.22  | derived      | Table 5, -350 to 0 ms, mean of the 10 main-subject columns |
| Jain & Kumar 2023, BSPC 86:105160           | MLP                              | inter-subject, LOSO (train on the other 11)                          | 12 (S01-S12)          | 350 ms                    | 0 ms                                    | 0.731 | 0.75  | 0.552 |    0.678 | derived      | Table 5, -350 to 0 ms, mean of S01-S12 columns             |
| Jain & Kumar 2023, BSPC 86:105160           | MLP                              | inter-subject, LOSO (train on the other 11); 10 main subjects scored | 10 (without S03, S06) | 350 ms                    | 0 ms                                    | 0.725 | 0.746 | 0.536 |    0.669 | derived      | Table 5, -350 to 0 ms, mean of the 10 main-subject columns |
| Jain & Kumar 2023, BSPC 86:105160           | CNN-LSTM                         | inter-subject, LOSO (train on the other 11)                          | 12 (S01-S12)          | 350 ms                    | 0 ms                                    | 0.76  | 0.778 | 0.481 |    0.673 | derived      | Table 5, -350 to 0 ms, mean of S01-S12 columns             |
| Jain & Kumar 2023, BSPC 86:105160           | CNN-LSTM                         | inter-subject, LOSO (train on the other 11); 10 main subjects scored | 10 (without S03, S06) | 350 ms                    | 0 ms                                    | 0.757 | 0.775 | 0.464 |    0.665 | derived      | Table 5, -350 to 0 ms, mean of the 10 main-subject columns |
| Jain & Kumar 2025 (ESI-GAL), CBM 186:109608 | rEEGNet (sensor domain)          | inter-subject, 4-fold (9 train + validation, 3 test)                 | 12                    | 400 ms (x, y), 450 ms (z) | 50 ms                                   | 0.753 | 0.756 | 0.49  |    0.666 | reported     | Table V; Sec. III-C-3 text                                 |
| Jain & Kumar 2025 (ESI-GAL), CBM 186:109608 | rEEGNet (source domain, sLORETA) | inter-subject, 4-fold (9 train + validation, 3 test)                 | 12                    | 350 ms                    | 50 ms                                   | 0.684 | 0.687 | 0.515 |    0.629 | reported     | Table V; Sec. III-C-3 text                                 |
| Jain & Kumar 2025 (ESI-GAL), CBM 186:109608 | mLR (sensor domain)              | inter-subject, 4-fold (9 train + validation, 3 test)                 | 12                    | 450 ms                    | 50 ms                                   | 0.203 | 0.203 | 0.047 |    0.151 | reported     | Table V, 450 ms column                                     |
| Jain & Kumar 2025 (ESI-GAL), CBM 186:109608 | mLR (source domain)              | inter-subject, 4-fold (9 train + validation, 3 test)                 | 12                    | 450 ms                    | 50 ms                                   | 0.201 | 0.204 | 0.149 |    0.185 | reported     | Table V, 450 ms column                                     |

#### Within-subject or unclear setting (not comparable)

| paper                                                       | model                                             | setting                                                            | subjects                                                   | window     | lag                        |    r_x |   r_y |    r_z |   r_mean | value_type   | source_location                            |
|:------------------------------------------------------------|:--------------------------------------------------|:-------------------------------------------------------------------|:-----------------------------------------------------------|:-----------|:---------------------------|-------:|------:|-------:|---------:|:-------------|:-------------------------------------------|
| Jain & Kumar 2023, BSPC 86:105160                           | CNN-LSTM                                          | within-subject (234 / 30 / 30 trials per subject)                  | 12                                                         | 250 ms     | 0 ms                       | 0.791  | 0.799 | 0.6    |    0.73  | reported     | Table 3 FB1, -250 to 0 ms; Sec. 4.1.1 text |
| Jain & Kumar 2023, BSPC 86:105160                           | mLR                                               | within-subject (234 / 30 / 30 trials per subject)                  | 12                                                         | 250 ms     | 0 ms                       | 0.501  | 0.512 | 0.383  |    0.465 | reported     | Table 3 FB1, -250 to 0 ms                  |
| Jain & Kumar 2023, BSPC 86:105160                           | MLP (pre-movement)                                | within-subject (234 / 30 / 30 trials per subject)                  | 12                                                         | 300 ms     | 50 ms                      | 0.764  | 0.771 | 0.623  |    0.719 | reported     | Table 4, -350 to -50 ms; Sec. 4.1.4 text   |
| Jain & Kumar 2022 (PreMovNet), IEEE Sens. Lett. 6(7)        | PreMovNet-II (CNN-LSTM)                           | within-subject (234 / 30 / 30 trials per subject)                  | 12                                                         | 250 ms     | 0 ms (window -250 to 0 ms) | 0.7908 | 0.799 | 0.6005 |    0.73  | reported     | Table 1, Average rows, 250 ms; Sec. 3 text |
| Jain & Kumar 2025 (ESI-GAL), CBM 186:109608                 | rEEGNet (sensor domain)                           | within-subject (234 / 30 / 30 trials per subject)                  | 12                                                         | 450 ms     | 100 ms                     | 0.79   | 0.795 | 0.637  |    0.741 | reported     | Table IV; Sec. III-C-3 text                |
| Jain & Kumar 2025 (ESI-GAL), CBM 186:109608                 | rEEGNet (source domain)                           | within-subject (234 / 30 / 30 trials per subject)                  | 12                                                         | 450 ms     | 100 ms                     | 0.769  | 0.777 | 0.647  |    0.731 | reported     | Table IV; Sec. III-C-3 text                |
| Jain & Kumar 2023, EMBC (cortical source residual CNN-LSTM) | residual CNN-LSTM (source, 62 Mindboggle regions) | within-subject (234 / 30 / 30 trials per subject)                  | 12 (P01-P12)                                               | 300 ms     | 50 ms before onset         | 0.59   | 0.61  | 0.56   |    0.587 | reported     | Table I, Mean row, 300 ms; Sec. III text   |
| Jain & Kumar 2023, EMBC (cortical source residual CNN-LSTM) | residual CNN-LSTM (sensor, 32 channels)           | within-subject (234 / 30 / 30 trials per subject)                  | 12 (P01-P12)                                               | 300 ms     | 50 ms before onset         | 0.62   | 0.65  | 0.59   |    0.62  | reported     | Table I, Mean row, 300 ms; Sec. III text   |
| Pancholi, Giri et al. (Source Aware DL Framework)           | CNN-LSTM (Hybrid Model I)                         | not stated (one 70/15/15 split of 65000 samples; per-subject rows) | 9 IDs in Table I (text: 3 excluded; also 'the 5 subjects') | not stated | lags 0-10 samples          | 0.86   | 0.9   | 0.8    |    0.853 | reported     | Table I Average, 0.5-12 Hz; Table II       |
| Pancholi, Giri et al. (Source Aware DL Framework)           | WPD CNN-LSTM (Hybrid Model II)                    | not stated (one 70/15/15 split of 65000 samples; per-subject rows) | 9 IDs in Table I (text: 3 excluded; also 'the 5 subjects') | not stated | lags 0-10 samples          | 0.86   | 0.89  | 0.82   |    0.857 | reported     | Table I Average; Table II                  |
| Pancholi, Giri et al. (Source Aware DL Framework)           | MLP (Model I)                                     | not stated (one 70/15/15 split of 65000 samples; per-subject rows) | 9 IDs in Table I (text: 3 excluded; also 'the 5 subjects') | not stated | lags 0-10 samples          | 0.79   | 0.8   | 0.64   |    0.743 | reported     | Table I Average, 0.5-12 Hz; Table II       |
| Pancholi, Giri et al. (Source Aware DL Framework)           | mLR                                               | not stated (one 70/15/15 split of 65000 samples; per-subject rows) | 9 IDs in Table I (text: 3 excluded; also 'the 5 subjects') | not stated | lags 0-10 samples          | 0.43   | 0.44  | 0.21   |    0.36  | reported     | Table I Average, 0.5-12 Hz                 |

#### Protocol columns

| paper                                                       | model                                             | channels                                                                                        | band         | scored_part                         | r_definition                                                                          | version                                                                 |
|:------------------------------------------------------------|:--------------------------------------------------|:------------------------------------------------------------------------------------------------|:-------------|:------------------------------------|:--------------------------------------------------------------------------------------|:------------------------------------------------------------------------|
| Jain & Kumar 2023, BSPC 86:105160                           | CNN-LSTM                                          | 21 (F3, Fz, F4, FC5, FC1, FC2, FC6, C3, Cz, C4, CP5, CP1, CP2, CP6, P7, P3, Pz, P4, O1, Oz, O2) | FB1 0.5-3 Hz | movement onset to hand back at rest | Pearson r over the concatenated test samples per subject and axis; mean over subjects | journal                                                                 |
| Jain & Kumar 2023, BSPC 86:105160                           | MLP                                               | 21 (F3, Fz, F4, FC5, FC1, FC2, FC6, C3, Cz, C4, CP5, CP1, CP2, CP6, P7, P3, Pz, P4, O1, Oz, O2) | FB1 0.5-3 Hz | movement onset to hand back at rest | Pearson r over the concatenated test samples per subject and axis; mean over subjects | journal                                                                 |
| Jain & Kumar 2023, BSPC 86:105160                           | mLR                                               | 21 (F3, Fz, F4, FC5, FC1, FC2, FC6, C3, Cz, C4, CP5, CP1, CP2, CP6, P7, P3, Pz, P4, O1, Oz, O2) | FB1 0.5-3 Hz | movement onset to hand back at rest | Pearson r over the concatenated test samples per subject and axis; mean over subjects | journal                                                                 |
| Jain & Kumar 2025 (ESI-GAL), CBM 186:109608                 | rEEGNet (sensor domain)                           | 18 motor-area sensors (names not stated)                                                        | 0.1-40 Hz    | movement onset to hand back at rest | Pearson r over the concatenated test samples per subject and axis; mean over subjects | journal                                                                 |
| Jain & Kumar 2025 (ESI-GAL), CBM 186:109608                 | rEEGNet (source domain, sLORETA)                  | 15 Mindboggle ROIs                                                                              | 0.1-40 Hz    | movement onset to hand back at rest | Pearson r over the concatenated test samples per subject and axis; mean over subjects | journal                                                                 |
| Jain & Kumar 2025 (ESI-GAL), CBM 186:109608                 | mLR (sensor domain)                               | 18 motor-area sensors (names not stated)                                                        | 0.1-40 Hz    | movement onset to hand back at rest | Pearson r over the concatenated test samples per subject and axis; mean over subjects | journal                                                                 |
| Jain & Kumar 2025 (ESI-GAL), CBM 186:109608                 | mLR (source domain)                               | 15 Mindboggle ROIs (source)                                                                     | 0.1-40 Hz    | movement onset to hand back at rest | Pearson r over the concatenated test samples per subject and axis; mean over subjects | journal                                                                 |
| Jain & Kumar 2023, BSPC 86:105160                           | MLP (pre-movement)                                | 21 (F3, Fz, F4, FC5, FC1, FC2, FC6, C3, Cz, C4, CP5, CP1, CP2, CP6, P7, P3, Pz, P4, O1, Oz, O2) | FB1 0.5-3 Hz | movement onset to hand back at rest | Pearson r over the concatenated test samples per subject and axis; mean over subjects | journal                                                                 |
| Jain & Kumar 2022 (PreMovNet), IEEE Sens. Lett. 6(7)        | PreMovNet-II (CNN-LSTM)                           | 21 (F3, Fz, F4, FC5, FC1, FC2, FC6, C3, Cz, C4, CP5, CP1, CP2, CP6, P7, P3, Pz, P4, O1, Oz, O2) | FB1 0.5-3 Hz | movement onset to hand back at rest | Pearson r over the concatenated test samples per subject and axis; mean over subjects | arXiv 2205.01050v2 (= letter)                                           |
| Jain & Kumar 2025 (ESI-GAL), CBM 186:109608                 | rEEGNet (source domain)                           | 15 Mindboggle ROIs                                                                              | 0.1-40 Hz    | movement onset to hand back at rest | Pearson r over the concatenated test samples per subject and axis; mean over subjects | journal                                                                 |
| Jain & Kumar 2023, EMBC (cortical source residual CNN-LSTM) | residual CNN-LSTM (source, 62 Mindboggle regions) | 62 regions (sLORETA)                                                                            | 0.1-40 Hz    | movement onset to hand back at rest | Pearson r over the concatenated test samples per subject and axis; mean over subjects | arXiv 2304.06321v1 (EMBC 2023)                                          |
| Jain & Kumar 2023, EMBC (cortical source residual CNN-LSTM) | residual CNN-LSTM (sensor, 32 channels)           | 32                                                                                              | 0.1-40 Hz    | movement onset to hand back at rest | Pearson r over the concatenated test samples per subject and axis; mean over subjects | arXiv 2304.06321v1 (EMBC 2023)                                          |
| Pancholi, Giri et al. (Source Aware DL Framework)           | CNN-LSTM (Hybrid Model I)                         | 18 (sLORETA-selected)                                                                           | 0.5-12 Hz    | not stated                          | Pearson r over T samples (Eq. 20) per axis; averaging not stated                      | arXiv 2103.13862v3 (related DOI 10.1109/TCYB.2022.3166604, not checked) |
| Pancholi, Giri et al. (Source Aware DL Framework)           | WPD CNN-LSTM (Hybrid Model II)                    | 18 (sLORETA-selected)                                                                           | 0.5-12 Hz    | not stated                          | Pearson r over T samples (Eq. 20) per axis; averaging not stated                      | arXiv 2103.13862v3 (related DOI 10.1109/TCYB.2022.3166604, not checked) |
| Pancholi, Giri et al. (Source Aware DL Framework)           | MLP (Model I)                                     | 18 (sLORETA-selected)                                                                           | 0.5-12 Hz    | not stated                          | Pearson r over T samples (Eq. 20) per axis; averaging not stated                      | arXiv 2103.13862v3 (related DOI 10.1109/TCYB.2022.3166604, not checked) |
| Pancholi, Giri et al. (Source Aware DL Framework)           | mLR                                               | 18 (sLORETA-selected)                                                                           | 0.5-12 Hz    | not stated                          | Pearson r over T samples (Eq. 20) per axis; averaging not stated                      | arXiv 2103.13862v3 (related DOI 10.1109/TCYB.2022.3166604, not checked) |

#### Notes per row

- Jain & Kumar 2023, BSPC 86:105160, CNN-LSTM (inter-subject, LOSO (train on the other 11)): Table 5 'Average' column equals the S12 column in every row (checked on all 15 rows); the text quotes these values as the mean.
- Jain & Kumar 2023, BSPC 86:105160, MLP (inter-subject, LOSO (train on the other 11)): Table 5 'Average' column equals the S12 column in every row (checked on all 15 rows); the text quotes these values as the mean.
- Jain & Kumar 2023, BSPC 86:105160, mLR (inter-subject, LOSO (train on the other 11)): Table 5 'Average' column equals the S12 column in every row (checked on all 15 rows); the text quotes these values as the mean.
- Jain & Kumar 2023, BSPC 86:105160, mLR (inter-subject, LOSO (train on the other 11)): Mean over the 12 test-subject columns (the paper's 'Average' column is S12).
- Jain & Kumar 2023, BSPC 86:105160, mLR (inter-subject, LOSO (train on the other 11); 10 main subjects scored): Same models as above (trained on 11 subjects); only the test columns of our 10 main subjects.
- Jain & Kumar 2023, BSPC 86:105160, MLP (inter-subject, LOSO (train on the other 11)): Mean over the 12 test-subject columns (the paper's 'Average' column is S12).
- Jain & Kumar 2023, BSPC 86:105160, MLP (inter-subject, LOSO (train on the other 11); 10 main subjects scored): Same models as above (trained on 11 subjects); only the test columns of our 10 main subjects.
- Jain & Kumar 2023, BSPC 86:105160, CNN-LSTM (inter-subject, LOSO (train on the other 11)): Mean over the 12 test-subject columns (the paper's 'Average' column is S12).
- Jain & Kumar 2023, BSPC 86:105160, CNN-LSTM (inter-subject, LOSO (train on the other 11); 10 main subjects scored): Same models as above (trained on 11 subjects); only the test columns of our 10 main subjects.
- Jain & Kumar 2025 (ESI-GAL), CBM 186:109608, rEEGNet (sensor domain) (inter-subject, 4-fold (9 train + validation, 3 test)): Best window per axis chosen on the test results (bold entries).
- Jain & Kumar 2025 (ESI-GAL), CBM 186:109608, rEEGNet (source domain, sLORETA) (inter-subject, 4-fold (9 train + validation, 3 test)): Window chosen on the test results.
- Jain & Kumar 2025 (ESI-GAL), CBM 186:109608, mLR (sensor domain) (inter-subject, 4-fold (9 train + validation, 3 test)): Largest window; mLR's best x, y window.
- Jain & Kumar 2025 (ESI-GAL), CBM 186:109608, mLR (source domain) (inter-subject, 4-fold (9 train + validation, 3 test)): Largest window; mLR's best x, y window.
- Jain & Kumar 2023, BSPC 86:105160, CNN-LSTM (within-subject (234 / 30 / 30 trials per subject)): Not comparable with LOSO.
- Jain & Kumar 2023, BSPC 86:105160, mLR (within-subject (234 / 30 / 30 trials per subject)): Not comparable with LOSO.
- Jain & Kumar 2023, BSPC 86:105160, MLP (pre-movement) (within-subject (234 / 30 / 30 trials per subject)): Not comparable with LOSO.
- Jain & Kumar 2022 (PreMovNet), IEEE Sens. Lett. 6(7), PreMovNet-II (CNN-LSTM) (within-subject (234 / 30 / 30 trials per subject)): Same numbers as Jain & Kumar 2023 Table 3 FB1 (same authors, same setting). Not comparable with LOSO.
- Jain & Kumar 2025 (ESI-GAL), CBM 186:109608, rEEGNet (sensor domain) (within-subject (234 / 30 / 30 trials per subject)): Not comparable with LOSO.
- Jain & Kumar 2025 (ESI-GAL), CBM 186:109608, rEEGNet (source domain) (within-subject (234 / 30 / 30 trials per subject)): Not comparable with LOSO.
- Jain & Kumar 2023, EMBC (cortical source residual CNN-LSTM), residual CNN-LSTM (source, 62 Mindboggle regions) (within-subject (234 / 30 / 30 trials per subject)): Metric called 'correlation value', Pearson not named. Not comparable with LOSO.
- Jain & Kumar 2023, EMBC (cortical source residual CNN-LSTM), residual CNN-LSTM (sensor, 32 channels) (within-subject (234 / 30 / 30 trials per subject)): Not comparable with LOSO.
- Pancholi, Giri et al. (Source Aware DL Framework), CNN-LSTM (Hybrid Model I) (not stated (one 70/15/15 split of 65000 samples; per-subject rows)): Setting, subject count and scored part unclear; EEG from LED-on. Not comparable with LOSO.
- Pancholi, Giri et al. (Source Aware DL Framework), WPD CNN-LSTM (Hybrid Model II) (not stated (one 70/15/15 split of 65000 samples; per-subject rows)): Setting, subject count and scored part unclear; EEG from LED-on. Not comparable with LOSO.
- Pancholi, Giri et al. (Source Aware DL Framework), MLP (Model I) (not stated (one 70/15/15 split of 65000 samples; per-subject rows)): Setting, subject count and scored part unclear; EEG from LED-on. Not comparable with LOSO.
- Pancholi, Giri et al. (Source Aware DL Framework), mLR (not stated (one 70/15/15 split of 65000 samples; per-subject rows)): Setting, subject count and scored part unclear; EEG from LED-on. Not comparable with LOSO.
