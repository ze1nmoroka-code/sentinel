# FINAL-test

Seeds 9001, 9002, 9003, 9004, 9005. 10 runs per tool.

1500 labels and 3000 designated negative lines.

Python 3.12.14 · git version 2.56.1 · Linux-6.18.57-x86_64-with-glibc2.41

Gitleaks 8.24.3 (version checked before runs).

## Whole split runtime

| Tool | Median seconds |
| --- | --- |
| Sentinel | 0.8620 |
| Gitleaks default | 1.0134 |
| Gitleaks extra | 1.0257 |

## Aggregate and per-seed totals

| scope | tool | matching | type | TP | FP | FN | Precision | P Wilson 95% | Recall | R Wilson 95% | F1 | FP per 1000 negative lines |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| all | Sentinel | strict | TOTAL | 1478 | 14 | 22 | 0.9906 | [0.9843, 0.9944] | 0.9853 | [0.9779, 0.9903] | 0.9880 | 0.00 |
| all | Sentinel | loose | TOTAL | 1492 | 0 | 8 | 1.0000 | [0.9974, 1.0000] | 0.9947 | [0.9895, 0.9973] | 0.9973 | 0.00 |
| all | Sentinel | shared-strict | TOTAL | 1324 | 14 | 22 | 0.9895 | [0.9825, 0.9938] | 0.9837 | [0.9754, 0.9892] | 0.9866 | 0.00 |
| 9001 | Sentinel | strict | TOTAL | 293 | 3 | 7 | 0.9899 | [0.9706, 0.9965] | 0.9767 | [0.9526, 0.9887] | 0.9832 | 0.00 |
| 9001 | Sentinel | loose | TOTAL | 296 | 0 | 4 | 1.0000 | [0.9872, 1.0000] | 0.9867 | [0.9662, 0.9948] | 0.9933 | 0.00 |
| 9001 | Sentinel | shared-strict | TOTAL | 265 | 3 | 7 | 0.9888 | [0.9676, 0.9962] | 0.9743 | [0.9478, 0.9875] | 0.9815 | 0.00 |
| 9002 | Sentinel | strict | TOTAL | 296 | 3 | 4 | 0.9900 | [0.9709, 0.9966] | 0.9867 | [0.9662, 0.9948] | 0.9883 | 0.00 |
| 9002 | Sentinel | loose | TOTAL | 299 | 0 | 1 | 1.0000 | [0.9873, 1.0000] | 0.9967 | [0.9814, 0.9994] | 0.9983 | 0.00 |
| 9002 | Sentinel | shared-strict | TOTAL | 273 | 3 | 4 | 0.9891 | [0.9685, 0.9963] | 0.9856 | [0.9635, 0.9944] | 0.9873 | 0.00 |
| 9003 | Sentinel | strict | TOTAL | 298 | 2 | 2 | 0.9933 | [0.9760, 0.9982] | 0.9933 | [0.9760, 0.9982] | 0.9933 | 0.00 |
| 9003 | Sentinel | loose | TOTAL | 300 | 0 | 0 | 1.0000 | [0.9874, 1.0000] | 1.0000 | [0.9874, 1.0000] | 1.0000 | 0.00 |
| 9003 | Sentinel | shared-strict | TOTAL | 273 | 2 | 2 | 0.9927 | [0.9739, 0.9980] | 0.9927 | [0.9739, 0.9980] | 0.9927 | 0.00 |
| 9004 | Sentinel | strict | TOTAL | 297 | 2 | 3 | 0.9933 | [0.9759, 0.9982] | 0.9900 | [0.9710, 0.9966] | 0.9917 | 0.00 |
| 9004 | Sentinel | loose | TOTAL | 299 | 0 | 1 | 1.0000 | [0.9873, 1.0000] | 0.9967 | [0.9814, 0.9994] | 0.9983 | 0.00 |
| 9004 | Sentinel | shared-strict | TOTAL | 258 | 2 | 3 | 0.9923 | [0.9724, 0.9979] | 0.9885 | [0.9668, 0.9961] | 0.9904 | 0.00 |
| 9005 | Sentinel | strict | TOTAL | 294 | 4 | 6 | 0.9866 | [0.9660, 0.9948] | 0.9800 | [0.9571, 0.9908] | 0.9833 | 0.00 |
| 9005 | Sentinel | loose | TOTAL | 298 | 0 | 2 | 1.0000 | [0.9873, 1.0000] | 0.9933 | [0.9760, 0.9982] | 0.9967 | 0.00 |
| 9005 | Sentinel | shared-strict | TOTAL | 255 | 4 | 6 | 0.9846 | [0.9610, 0.9940] | 0.9770 | [0.9508, 0.9894] | 0.9808 | 0.00 |
| all | Gitleaks default | strict | TOTAL | 621 | 199 | 879 | 0.7573 | [0.7268, 0.7854] | 0.4140 | [0.3893, 0.4391] | 0.5353 | 0.00 |
| all | Gitleaks default | loose | TOTAL | 814 | 6 | 686 | 0.9927 | [0.9841, 0.9966] | 0.5427 | [0.5174, 0.5677] | 0.7017 | 0.00 |
| all | Gitleaks default | shared-strict | TOTAL | 621 | 186 | 725 | 0.7695 | [0.7392, 0.7973] | 0.4614 | [0.4349, 0.4881] | 0.5769 | 0.00 |
| 9001 | Gitleaks default | strict | TOTAL | 135 | 37 | 165 | 0.7849 | [0.7176, 0.8397] | 0.4500 | [0.3947, 0.5066] | 0.5720 | 0.00 |
| 9001 | Gitleaks default | loose | TOTAL | 170 | 2 | 130 | 0.9884 | [0.9586, 0.9968] | 0.5667 | [0.5101, 0.6215] | 0.7203 | 0.00 |
| 9001 | Gitleaks default | shared-strict | TOTAL | 135 | 32 | 137 | 0.8084 | [0.7420, 0.8609] | 0.4963 | [0.4374, 0.5554] | 0.6150 | 0.00 |
| 9002 | Gitleaks default | strict | TOTAL | 131 | 41 | 169 | 0.7616 | [0.6927, 0.8191] | 0.4367 | [0.3817, 0.4932] | 0.5551 | 0.00 |
| 9002 | Gitleaks default | loose | TOTAL | 170 | 2 | 130 | 0.9884 | [0.9586, 0.9968] | 0.5667 | [0.5101, 0.6215] | 0.7203 | 0.00 |
| 9002 | Gitleaks default | shared-strict | TOTAL | 131 | 39 | 146 | 0.7706 | [0.7018, 0.8274] | 0.4729 | [0.4149, 0.5317] | 0.5861 | 0.00 |
| 9003 | Gitleaks default | strict | TOTAL | 112 | 51 | 188 | 0.6871 | [0.6123, 0.7533] | 0.3733 | [0.3205, 0.4293] | 0.4838 | 0.00 |
| 9003 | Gitleaks default | loose | TOTAL | 163 | 0 | 137 | 1.0000 | [0.9770, 1.0000] | 0.5433 | [0.4868, 0.5988] | 0.7041 | 0.00 |
| 9003 | Gitleaks default | shared-strict | TOTAL | 112 | 50 | 163 | 0.6914 | [0.6165, 0.7574] | 0.4073 | [0.3509, 0.4662] | 0.5126 | 0.00 |
| 9004 | Gitleaks default | strict | TOTAL | 122 | 34 | 178 | 0.7821 | [0.7109, 0.8396] | 0.4067 | [0.3526, 0.4631] | 0.5351 | 0.00 |
| 9004 | Gitleaks default | loose | TOTAL | 155 | 1 | 145 | 0.9936 | [0.9646, 0.9989] | 0.5167 | [0.4603, 0.5726] | 0.6798 | 0.00 |
| 9004 | Gitleaks default | shared-strict | TOTAL | 122 | 30 | 139 | 0.8026 | [0.7322, 0.8581] | 0.4674 | [0.4078, 0.5280] | 0.5908 | 0.00 |
| 9005 | Gitleaks default | strict | TOTAL | 121 | 36 | 179 | 0.7707 | [0.6989, 0.8295] | 0.4033 | [0.3494, 0.4597] | 0.5295 | 0.00 |
| 9005 | Gitleaks default | loose | TOTAL | 156 | 1 | 144 | 0.9936 | [0.9648, 0.9989] | 0.5200 | [0.4636, 0.5759] | 0.6827 | 0.00 |
| 9005 | Gitleaks default | shared-strict | TOTAL | 121 | 35 | 140 | 0.7756 | [0.7040, 0.8340] | 0.4636 | [0.4041, 0.5242] | 0.5803 | 0.00 |
| all | Gitleaks extra | strict | TOTAL | 699 | 199 | 801 | 0.7784 | [0.7501, 0.8043] | 0.4660 | [0.4409, 0.4913] | 0.5830 | 0.00 |
| all | Gitleaks extra | loose | TOTAL | 892 | 6 | 608 | 0.9933 | [0.9855, 0.9969] | 0.5947 | [0.5696, 0.6192] | 0.7440 | 0.00 |
| all | Gitleaks extra | shared-strict | TOTAL | 699 | 186 | 647 | 0.7898 | [0.7618, 0.8154] | 0.5193 | [0.4926, 0.5459] | 0.6266 | 0.00 |
| 9001 | Gitleaks extra | strict | TOTAL | 146 | 37 | 154 | 0.7978 | [0.7338, 0.8496] | 0.4867 | [0.4306, 0.5430] | 0.6046 | 0.00 |
| 9001 | Gitleaks extra | loose | TOTAL | 181 | 2 | 119 | 0.9891 | [0.9610, 0.9970] | 0.6033 | [0.5470, 0.6570] | 0.7495 | 0.00 |
| 9001 | Gitleaks extra | shared-strict | TOTAL | 146 | 32 | 126 | 0.8202 | [0.7572, 0.8697] | 0.5368 | [0.4774, 0.5951] | 0.6489 | 0.00 |
| 9002 | Gitleaks extra | strict | TOTAL | 147 | 41 | 153 | 0.7819 | [0.7176, 0.8350] | 0.4900 | [0.4339, 0.5463] | 0.6025 | 0.00 |
| 9002 | Gitleaks extra | loose | TOTAL | 186 | 2 | 114 | 0.9894 | [0.9620, 0.9971] | 0.6200 | [0.5639, 0.6731] | 0.7623 | 0.00 |
| 9002 | Gitleaks extra | shared-strict | TOTAL | 147 | 39 | 130 | 0.7903 | [0.7262, 0.8427] | 0.5307 | [0.4719, 0.5886] | 0.6350 | 0.00 |
| 9003 | Gitleaks extra | strict | TOTAL | 131 | 51 | 169 | 0.7198 | [0.6505, 0.7800] | 0.4367 | [0.3817, 0.4932] | 0.5436 | 0.00 |
| 9003 | Gitleaks extra | loose | TOTAL | 182 | 0 | 118 | 1.0000 | [0.9793, 1.0000] | 0.6067 | [0.5504, 0.6603] | 0.7552 | 0.00 |
| 9003 | Gitleaks extra | shared-strict | TOTAL | 131 | 50 | 144 | 0.7238 | [0.6545, 0.7837] | 0.4764 | [0.4181, 0.5353] | 0.5746 | 0.00 |
| 9004 | Gitleaks extra | strict | TOTAL | 134 | 34 | 166 | 0.7976 | [0.7305, 0.8514] | 0.4467 | [0.3914, 0.5032] | 0.5726 | 0.00 |
| 9004 | Gitleaks extra | loose | TOTAL | 167 | 1 | 133 | 0.9940 | [0.9671, 0.9989] | 0.5567 | [0.5001, 0.6118] | 0.7137 | 0.00 |
| 9004 | Gitleaks extra | shared-strict | TOTAL | 134 | 30 | 127 | 0.8171 | [0.7509, 0.8688] | 0.5134 | [0.4530, 0.5734] | 0.6306 | 0.00 |
| 9005 | Gitleaks extra | strict | TOTAL | 141 | 36 | 159 | 0.7966 | [0.7313, 0.8493] | 0.4700 | [0.4143, 0.5265] | 0.5912 | 0.00 |
| 9005 | Gitleaks extra | loose | TOTAL | 176 | 1 | 124 | 0.9944 | [0.9687, 0.9990] | 0.5867 | [0.5302, 0.6410] | 0.7379 | 0.00 |
| 9005 | Gitleaks extra | shared-strict | TOTAL | 141 | 35 | 120 | 0.8011 | [0.7360, 0.8534] | 0.5402 | [0.4796, 0.5997] | 0.6453 | 0.00 |

## Aggregate per type

| scope | tool | matching | type | TP | FP | FN | Precision | P Wilson 95% | Recall | R Wilson 95% | F1 | FP per 1000 negative lines |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| all | Sentinel | strict | anthropic | 82 | 0 | 0 | 1.0000 | [0.9552, 1.0000] | 1.0000 | [0.9552, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | aws | 84 | 0 | 0 | 1.0000 | [0.9563, 1.0000] | 1.0000 | [0.9563, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | database | 72 | 0 | 0 | 1.0000 | [0.9493, 1.0000] | 1.0000 | [0.9493, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | generic-base64 | 89 | 0 | 2 | 1.0000 | [0.9586, 1.0000] | 0.9780 | [0.9234, 0.9940] | 0.9889 | — |
| all | Sentinel | strict | generic-hex | 66 | 0 | 0 | 1.0000 | [0.9450, 1.0000] | 1.0000 | [0.9450, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | github | 40 | 0 | 17 | 1.0000 | [0.9124, 1.0000] | 0.7018 | [0.5734, 0.8047] | 0.8247 | — |
| all | Sentinel | strict | gitlab | 78 | 0 | 0 | 1.0000 | [0.9531, 1.0000] | 1.0000 | [0.9531, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | google | 66 | 0 | 0 | 1.0000 | [0.9450, 1.0000] | 1.0000 | [0.9450, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | jwt | 77 | 0 | 0 | 1.0000 | [0.9525, 1.0000] | 1.0000 | [0.9525, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | low-entropy | 71 | 0 | 3 | 1.0000 | [0.9487, 1.0000] | 0.9595 | [0.8875, 0.9861] | 0.9793 | — |
| all | Sentinel | strict | npm | 72 | 0 | 0 | 1.0000 | [0.9493, 1.0000] | 1.0000 | [0.9493, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | openai | 73 | 0 | 0 | 1.0000 | [0.9500, 1.0000] | 1.0000 | [0.9500, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | passphrase | 90 | 0 | 0 | 1.0000 | [0.9591, 1.0000] | 1.0000 | [0.9591, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | private-key | 62 | 0 | 0 | 1.0000 | [0.9417, 1.0000] | 1.0000 | [0.9417, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | pypi | 71 | 0 | 0 | 1.0000 | [0.9487, 1.0000] | 1.0000 | [0.9487, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | random-password | 78 | 0 | 0 | 1.0000 | [0.9531, 1.0000] | 1.0000 | [0.9531, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | rule:hardcoded-credential | 0 | 14 | 0 | 0.0000 | [0.0000, 0.2153] | — | — | 0.0000 | — |
| all | Sentinel | strict | sendgrid | 74 | 0 | 0 | 1.0000 | [0.9507, 1.0000] | 1.0000 | [0.9507, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | slack | 81 | 0 | 0 | 1.0000 | [0.9547, 1.0000] | 1.0000 | [0.9547, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | stripe | 73 | 0 | 0 | 1.0000 | [0.9500, 1.0000] | 1.0000 | [0.9500, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | telegram | 79 | 0 | 0 | 1.0000 | [0.9536, 1.0000] | 1.0000 | [0.9536, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | anthropic | 82 | 0 | 0 | 1.0000 | [0.9552, 1.0000] | 1.0000 | [0.9552, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | aws | 84 | 0 | 0 | 1.0000 | [0.9563, 1.0000] | 1.0000 | [0.9563, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | database | 72 | 0 | 0 | 1.0000 | [0.9493, 1.0000] | 1.0000 | [0.9493, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | generic-base64 | 89 | 0 | 2 | 1.0000 | [0.9586, 1.0000] | 0.9780 | [0.9234, 0.9940] | 0.9889 | — |
| all | Sentinel | loose | generic-hex | 66 | 0 | 0 | 1.0000 | [0.9450, 1.0000] | 1.0000 | [0.9450, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | github | 54 | 0 | 3 | 1.0000 | [0.9336, 1.0000] | 0.9474 | [0.8563, 0.9819] | 0.9730 | — |
| all | Sentinel | loose | gitlab | 78 | 0 | 0 | 1.0000 | [0.9531, 1.0000] | 1.0000 | [0.9531, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | google | 66 | 0 | 0 | 1.0000 | [0.9450, 1.0000] | 1.0000 | [0.9450, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | jwt | 77 | 0 | 0 | 1.0000 | [0.9525, 1.0000] | 1.0000 | [0.9525, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | low-entropy | 71 | 0 | 3 | 1.0000 | [0.9487, 1.0000] | 0.9595 | [0.8875, 0.9861] | 0.9793 | — |
| all | Sentinel | loose | npm | 72 | 0 | 0 | 1.0000 | [0.9493, 1.0000] | 1.0000 | [0.9493, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | openai | 73 | 0 | 0 | 1.0000 | [0.9500, 1.0000] | 1.0000 | [0.9500, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | passphrase | 90 | 0 | 0 | 1.0000 | [0.9591, 1.0000] | 1.0000 | [0.9591, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | private-key | 62 | 0 | 0 | 1.0000 | [0.9417, 1.0000] | 1.0000 | [0.9417, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | pypi | 71 | 0 | 0 | 1.0000 | [0.9487, 1.0000] | 1.0000 | [0.9487, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | random-password | 78 | 0 | 0 | 1.0000 | [0.9531, 1.0000] | 1.0000 | [0.9531, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | sendgrid | 74 | 0 | 0 | 1.0000 | [0.9507, 1.0000] | 1.0000 | [0.9507, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | slack | 81 | 0 | 0 | 1.0000 | [0.9547, 1.0000] | 1.0000 | [0.9547, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | stripe | 73 | 0 | 0 | 1.0000 | [0.9500, 1.0000] | 1.0000 | [0.9500, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | telegram | 79 | 0 | 0 | 1.0000 | [0.9536, 1.0000] | 1.0000 | [0.9536, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | aws | 84 | 0 | 0 | 1.0000 | [0.9563, 1.0000] | 1.0000 | [0.9563, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | generic-base64 | 89 | 0 | 2 | 1.0000 | [0.9586, 1.0000] | 0.9780 | [0.9234, 0.9940] | 0.9889 | — |
| all | Sentinel | shared-strict | generic-hex | 66 | 0 | 0 | 1.0000 | [0.9450, 1.0000] | 1.0000 | [0.9450, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | github | 40 | 0 | 17 | 1.0000 | [0.9124, 1.0000] | 0.7018 | [0.5734, 0.8047] | 0.8247 | — |
| all | Sentinel | shared-strict | gitlab | 78 | 0 | 0 | 1.0000 | [0.9531, 1.0000] | 1.0000 | [0.9531, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | google | 66 | 0 | 0 | 1.0000 | [0.9450, 1.0000] | 1.0000 | [0.9450, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | jwt | 77 | 0 | 0 | 1.0000 | [0.9525, 1.0000] | 1.0000 | [0.9525, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | low-entropy | 71 | 0 | 3 | 1.0000 | [0.9487, 1.0000] | 0.9595 | [0.8875, 0.9861] | 0.9793 | — |
| all | Sentinel | shared-strict | npm | 72 | 0 | 0 | 1.0000 | [0.9493, 1.0000] | 1.0000 | [0.9493, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | openai | 73 | 0 | 0 | 1.0000 | [0.9500, 1.0000] | 1.0000 | [0.9500, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | passphrase | 90 | 0 | 0 | 1.0000 | [0.9591, 1.0000] | 1.0000 | [0.9591, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | private-key | 62 | 0 | 0 | 1.0000 | [0.9417, 1.0000] | 1.0000 | [0.9417, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | pypi | 71 | 0 | 0 | 1.0000 | [0.9487, 1.0000] | 1.0000 | [0.9487, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | random-password | 78 | 0 | 0 | 1.0000 | [0.9531, 1.0000] | 1.0000 | [0.9531, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | rule:hardcoded-credential | 0 | 14 | 0 | 0.0000 | [0.0000, 0.2153] | — | — | 0.0000 | — |
| all | Sentinel | shared-strict | sendgrid | 74 | 0 | 0 | 1.0000 | [0.9507, 1.0000] | 1.0000 | [0.9507, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | slack | 81 | 0 | 0 | 1.0000 | [0.9547, 1.0000] | 1.0000 | [0.9547, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | stripe | 73 | 0 | 0 | 1.0000 | [0.9500, 1.0000] | 1.0000 | [0.9500, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | telegram | 79 | 0 | 0 | 1.0000 | [0.9536, 1.0000] | 1.0000 | [0.9536, 1.0000] | 1.0000 | — |
| all | Gitleaks default | strict | anthropic | 0 | 0 | 82 | — | — | 0.0000 | [0.0000, 0.0448] | 0.0000 | — |
| all | Gitleaks default | strict | aws | 80 | 0 | 4 | 1.0000 | [0.9542, 1.0000] | 0.9524 | [0.8839, 0.9813] | 0.9756 | — |
| all | Gitleaks default | strict | database | 0 | 0 | 72 | — | — | 0.0000 | [0.0000, 0.0507] | 0.0000 | — |
| all | Gitleaks default | strict | generic-base64 | 76 | 0 | 15 | 1.0000 | [0.9519, 1.0000] | 0.8352 | [0.7457, 0.8975] | 0.9102 | — |
| all | Gitleaks default | strict | generic-hex | 53 | 0 | 13 | 1.0000 | [0.9324, 1.0000] | 0.8030 | [0.6916, 0.8811] | 0.8908 | — |
| all | Gitleaks default | strict | github | 36 | 0 | 21 | 1.0000 | [0.9036, 1.0000] | 0.6316 | [0.5018, 0.7448] | 0.7742 | — |
| all | Gitleaks default | strict | gitlab | 74 | 0 | 4 | 1.0000 | [0.9507, 1.0000] | 0.9487 | [0.8754, 0.9799] | 0.9737 | — |
| all | Gitleaks default | strict | google | 63 | 0 | 3 | 1.0000 | [0.9425, 1.0000] | 0.9545 | [0.8747, 0.9844] | 0.9767 | — |
| all | Gitleaks default | strict | jwt | 0 | 0 | 77 | — | — | 0.0000 | [0.0000, 0.0475] | 0.0000 | — |
| all | Gitleaks default | strict | low-entropy | 1 | 0 | 73 | 1.0000 | [0.2065, 1.0000] | 0.0135 | [0.0024, 0.0727] | 0.0267 | — |
| all | Gitleaks default | strict | npm | 63 | 0 | 9 | 1.0000 | [0.9425, 1.0000] | 0.8750 | [0.7792, 0.9328] | 0.9333 | — |
| all | Gitleaks default | strict | openai | 0 | 0 | 73 | — | — | 0.0000 | [0.0000, 0.0500] | 0.0000 | — |
| all | Gitleaks default | strict | passphrase | 4 | 0 | 86 | 1.0000 | [0.5101, 1.0000] | 0.0444 | [0.0174, 0.1088] | 0.0851 | — |
| all | Gitleaks default | strict | private-key | 0 | 0 | 62 | — | — | 0.0000 | [0.0000, 0.0583] | 0.0000 | — |
| all | Gitleaks default | strict | pypi | 0 | 0 | 71 | — | — | 0.0000 | [0.0000, 0.0513] | 0.0000 | — |
| all | Gitleaks default | strict | random-password | 2 | 0 | 76 | 1.0000 | [0.3424, 1.0000] | 0.0256 | [0.0071, 0.0888] | 0.0500 | — |
| all | Gitleaks default | strict | rule:generic-api-key | 0 | 186 | 0 | 0.0000 | [0.0000, 0.0202] | — | — | 0.0000 | — |
| all | Gitleaks default | strict | rule:hashicorp-tf-password | 0 | 13 | 0 | 0.0000 | [0.0000, 0.2281] | — | — | 0.0000 | — |
| all | Gitleaks default | strict | sendgrid | 67 | 0 | 7 | 1.0000 | [0.9458, 1.0000] | 0.9054 | [0.8174, 0.9534] | 0.9504 | — |
| all | Gitleaks default | strict | slack | 33 | 0 | 48 | 1.0000 | [0.8957, 1.0000] | 0.4074 | [0.3070, 0.5162] | 0.5789 | — |
| all | Gitleaks default | strict | stripe | 69 | 0 | 4 | 1.0000 | [0.9473, 1.0000] | 0.9452 | [0.8674, 0.9785] | 0.9718 | — |
| all | Gitleaks default | strict | telegram | 0 | 0 | 79 | — | — | 0.0000 | [0.0000, 0.0464] | 0.0000 | — |
| all | Gitleaks default | loose | anthropic | 4 | 0 | 78 | 1.0000 | [0.5101, 1.0000] | 0.0488 | [0.0191, 0.1188] | 0.0930 | — |
| all | Gitleaks default | loose | aws | 80 | 0 | 4 | 1.0000 | [0.9542, 1.0000] | 0.9524 | [0.8839, 0.9813] | 0.9756 | — |
| all | Gitleaks default | loose | database | 2 | 0 | 70 | 1.0000 | [0.3424, 1.0000] | 0.0278 | [0.0077, 0.0957] | 0.0541 | — |
| all | Gitleaks default | loose | generic-base64 | 76 | 0 | 15 | 1.0000 | [0.9519, 1.0000] | 0.8352 | [0.7457, 0.8975] | 0.9102 | — |
| all | Gitleaks default | loose | generic-hex | 53 | 0 | 13 | 1.0000 | [0.9324, 1.0000] | 0.8030 | [0.6916, 0.8811] | 0.8908 | — |
| all | Gitleaks default | loose | github | 37 | 0 | 20 | 1.0000 | [0.9059, 1.0000] | 0.6491 | [0.5194, 0.7600] | 0.7872 | — |
| all | Gitleaks default | loose | gitlab | 74 | 0 | 4 | 1.0000 | [0.9507, 1.0000] | 0.9487 | [0.8754, 0.9799] | 0.9737 | — |
| all | Gitleaks default | loose | google | 63 | 0 | 3 | 1.0000 | [0.9425, 1.0000] | 0.9545 | [0.8747, 0.9844] | 0.9767 | — |
| all | Gitleaks default | loose | jwt | 54 | 0 | 23 | 1.0000 | [0.9336, 1.0000] | 0.7013 | [0.5915, 0.7920] | 0.8244 | — |
| all | Gitleaks default | loose | low-entropy | 3 | 0 | 71 | 1.0000 | [0.4385, 1.0000] | 0.0405 | [0.0139, 0.1125] | 0.0779 | — |
| all | Gitleaks default | loose | npm | 63 | 0 | 9 | 1.0000 | [0.9425, 1.0000] | 0.8750 | [0.7792, 0.9328] | 0.9333 | — |
| all | Gitleaks default | loose | openai | 50 | 0 | 23 | 1.0000 | [0.9287, 1.0000] | 0.6849 | [0.5714, 0.7800] | 0.8130 | — |
| all | Gitleaks default | loose | passphrase | 9 | 0 | 81 | 1.0000 | [0.7009, 1.0000] | 0.1000 | [0.0535, 0.1792] | 0.1818 | — |
| all | Gitleaks default | loose | private-key | 0 | 0 | 62 | — | — | 0.0000 | [0.0000, 0.0583] | 0.0000 | — |
| all | Gitleaks default | loose | pypi | 46 | 0 | 25 | 1.0000 | [0.9229, 1.0000] | 0.6479 | [0.5318, 0.7488] | 0.7863 | — |
| all | Gitleaks default | loose | random-password | 2 | 0 | 76 | 1.0000 | [0.3424, 1.0000] | 0.0256 | [0.0071, 0.0888] | 0.0500 | — |
| all | Gitleaks default | loose | rule:hashicorp-tf-password | 0 | 6 | 0 | 0.0000 | [0.0000, 0.3903] | — | — | 0.0000 | — |
| all | Gitleaks default | loose | sendgrid | 67 | 0 | 7 | 1.0000 | [0.9458, 1.0000] | 0.9054 | [0.8174, 0.9534] | 0.9504 | — |
| all | Gitleaks default | loose | slack | 62 | 0 | 19 | 1.0000 | [0.9417, 1.0000] | 0.7654 | [0.6625, 0.8444] | 0.8671 | — |
| all | Gitleaks default | loose | stripe | 69 | 0 | 4 | 1.0000 | [0.9473, 1.0000] | 0.9452 | [0.8674, 0.9785] | 0.9718 | — |
| all | Gitleaks default | loose | telegram | 0 | 0 | 79 | — | — | 0.0000 | [0.0000, 0.0464] | 0.0000 | — |
| all | Gitleaks default | shared-strict | aws | 80 | 0 | 4 | 1.0000 | [0.9542, 1.0000] | 0.9524 | [0.8839, 0.9813] | 0.9756 | — |
| all | Gitleaks default | shared-strict | generic-base64 | 76 | 0 | 15 | 1.0000 | [0.9519, 1.0000] | 0.8352 | [0.7457, 0.8975] | 0.9102 | — |
| all | Gitleaks default | shared-strict | generic-hex | 53 | 0 | 13 | 1.0000 | [0.9324, 1.0000] | 0.8030 | [0.6916, 0.8811] | 0.8908 | — |
| all | Gitleaks default | shared-strict | github | 36 | 0 | 21 | 1.0000 | [0.9036, 1.0000] | 0.6316 | [0.5018, 0.7448] | 0.7742 | — |
| all | Gitleaks default | shared-strict | gitlab | 74 | 0 | 4 | 1.0000 | [0.9507, 1.0000] | 0.9487 | [0.8754, 0.9799] | 0.9737 | — |
| all | Gitleaks default | shared-strict | google | 63 | 0 | 3 | 1.0000 | [0.9425, 1.0000] | 0.9545 | [0.8747, 0.9844] | 0.9767 | — |
| all | Gitleaks default | shared-strict | jwt | 0 | 0 | 77 | — | — | 0.0000 | [0.0000, 0.0475] | 0.0000 | — |
| all | Gitleaks default | shared-strict | low-entropy | 1 | 0 | 73 | 1.0000 | [0.2065, 1.0000] | 0.0135 | [0.0024, 0.0727] | 0.0267 | — |
| all | Gitleaks default | shared-strict | npm | 63 | 0 | 9 | 1.0000 | [0.9425, 1.0000] | 0.8750 | [0.7792, 0.9328] | 0.9333 | — |
| all | Gitleaks default | shared-strict | openai | 0 | 0 | 73 | — | — | 0.0000 | [0.0000, 0.0500] | 0.0000 | — |
| all | Gitleaks default | shared-strict | passphrase | 4 | 0 | 86 | 1.0000 | [0.5101, 1.0000] | 0.0444 | [0.0174, 0.1088] | 0.0851 | — |
| all | Gitleaks default | shared-strict | private-key | 0 | 0 | 62 | — | — | 0.0000 | [0.0000, 0.0583] | 0.0000 | — |
| all | Gitleaks default | shared-strict | pypi | 0 | 0 | 71 | — | — | 0.0000 | [0.0000, 0.0513] | 0.0000 | — |
| all | Gitleaks default | shared-strict | random-password | 2 | 0 | 76 | 1.0000 | [0.3424, 1.0000] | 0.0256 | [0.0071, 0.0888] | 0.0500 | — |
| all | Gitleaks default | shared-strict | rule:generic-api-key | 0 | 186 | 0 | 0.0000 | [0.0000, 0.0202] | — | — | 0.0000 | — |
| all | Gitleaks default | shared-strict | sendgrid | 67 | 0 | 7 | 1.0000 | [0.9458, 1.0000] | 0.9054 | [0.8174, 0.9534] | 0.9504 | — |
| all | Gitleaks default | shared-strict | slack | 33 | 0 | 48 | 1.0000 | [0.8957, 1.0000] | 0.4074 | [0.3070, 0.5162] | 0.5789 | — |
| all | Gitleaks default | shared-strict | stripe | 69 | 0 | 4 | 1.0000 | [0.9473, 1.0000] | 0.9452 | [0.8674, 0.9785] | 0.9718 | — |
| all | Gitleaks default | shared-strict | telegram | 0 | 0 | 79 | — | — | 0.0000 | [0.0000, 0.0464] | 0.0000 | — |
| all | Gitleaks extra | strict | anthropic | 0 | 0 | 82 | — | — | 0.0000 | [0.0000, 0.0448] | 0.0000 | — |
| all | Gitleaks extra | strict | aws | 80 | 0 | 4 | 1.0000 | [0.9542, 1.0000] | 0.9524 | [0.8839, 0.9813] | 0.9756 | — |
| all | Gitleaks extra | strict | database | 0 | 0 | 72 | — | — | 0.0000 | [0.0000, 0.0507] | 0.0000 | — |
| all | Gitleaks extra | strict | generic-base64 | 76 | 0 | 15 | 1.0000 | [0.9519, 1.0000] | 0.8352 | [0.7457, 0.8975] | 0.9102 | — |
| all | Gitleaks extra | strict | generic-hex | 55 | 0 | 11 | 1.0000 | [0.9347, 1.0000] | 0.8333 | [0.7257, 0.9043] | 0.9091 | — |
| all | Gitleaks extra | strict | github | 36 | 0 | 21 | 1.0000 | [0.9036, 1.0000] | 0.6316 | [0.5018, 0.7448] | 0.7742 | — |
| all | Gitleaks extra | strict | gitlab | 74 | 0 | 4 | 1.0000 | [0.9507, 1.0000] | 0.9487 | [0.8754, 0.9799] | 0.9737 | — |
| all | Gitleaks extra | strict | google | 63 | 0 | 3 | 1.0000 | [0.9425, 1.0000] | 0.9545 | [0.8747, 0.9844] | 0.9767 | — |
| all | Gitleaks extra | strict | jwt | 0 | 0 | 77 | — | — | 0.0000 | [0.0000, 0.0475] | 0.0000 | — |
| all | Gitleaks extra | strict | low-entropy | 1 | 0 | 73 | 1.0000 | [0.2065, 1.0000] | 0.0135 | [0.0024, 0.0727] | 0.0267 | — |
| all | Gitleaks extra | strict | npm | 63 | 0 | 9 | 1.0000 | [0.9425, 1.0000] | 0.8750 | [0.7792, 0.9328] | 0.9333 | — |
| all | Gitleaks extra | strict | openai | 0 | 0 | 73 | — | — | 0.0000 | [0.0000, 0.0500] | 0.0000 | — |
| all | Gitleaks extra | strict | passphrase | 4 | 0 | 86 | 1.0000 | [0.5101, 1.0000] | 0.0444 | [0.0174, 0.1088] | 0.0851 | — |
| all | Gitleaks extra | strict | private-key | 0 | 0 | 62 | — | — | 0.0000 | [0.0000, 0.0583] | 0.0000 | — |
| all | Gitleaks extra | strict | pypi | 0 | 0 | 71 | — | — | 0.0000 | [0.0000, 0.0513] | 0.0000 | — |
| all | Gitleaks extra | strict | random-password | 2 | 0 | 76 | 1.0000 | [0.3424, 1.0000] | 0.0256 | [0.0071, 0.0888] | 0.0500 | — |
| all | Gitleaks extra | strict | rule:generic-api-key | 0 | 186 | 0 | 0.0000 | [0.0000, 0.0202] | — | — | 0.0000 | — |
| all | Gitleaks extra | strict | rule:hashicorp-tf-password | 0 | 13 | 0 | 0.0000 | [0.0000, 0.2281] | — | — | 0.0000 | — |
| all | Gitleaks extra | strict | sendgrid | 67 | 0 | 7 | 1.0000 | [0.9458, 1.0000] | 0.9054 | [0.8174, 0.9534] | 0.9504 | — |
| all | Gitleaks extra | strict | slack | 33 | 0 | 48 | 1.0000 | [0.8957, 1.0000] | 0.4074 | [0.3070, 0.5162] | 0.5789 | — |
| all | Gitleaks extra | strict | stripe | 69 | 0 | 4 | 1.0000 | [0.9473, 1.0000] | 0.9452 | [0.8674, 0.9785] | 0.9718 | — |
| all | Gitleaks extra | strict | telegram | 76 | 0 | 3 | 1.0000 | [0.9519, 1.0000] | 0.9620 | [0.8942, 0.9870] | 0.9806 | — |
| all | Gitleaks extra | loose | anthropic | 4 | 0 | 78 | 1.0000 | [0.5101, 1.0000] | 0.0488 | [0.0191, 0.1188] | 0.0930 | — |
| all | Gitleaks extra | loose | aws | 80 | 0 | 4 | 1.0000 | [0.9542, 1.0000] | 0.9524 | [0.8839, 0.9813] | 0.9756 | — |
| all | Gitleaks extra | loose | database | 2 | 0 | 70 | 1.0000 | [0.3424, 1.0000] | 0.0278 | [0.0077, 0.0957] | 0.0541 | — |
| all | Gitleaks extra | loose | generic-base64 | 76 | 0 | 15 | 1.0000 | [0.9519, 1.0000] | 0.8352 | [0.7457, 0.8975] | 0.9102 | — |
| all | Gitleaks extra | loose | generic-hex | 55 | 0 | 11 | 1.0000 | [0.9347, 1.0000] | 0.8333 | [0.7257, 0.9043] | 0.9091 | — |
| all | Gitleaks extra | loose | github | 37 | 0 | 20 | 1.0000 | [0.9059, 1.0000] | 0.6491 | [0.5194, 0.7600] | 0.7872 | — |
| all | Gitleaks extra | loose | gitlab | 74 | 0 | 4 | 1.0000 | [0.9507, 1.0000] | 0.9487 | [0.8754, 0.9799] | 0.9737 | — |
| all | Gitleaks extra | loose | google | 63 | 0 | 3 | 1.0000 | [0.9425, 1.0000] | 0.9545 | [0.8747, 0.9844] | 0.9767 | — |
| all | Gitleaks extra | loose | jwt | 54 | 0 | 23 | 1.0000 | [0.9336, 1.0000] | 0.7013 | [0.5915, 0.7920] | 0.8244 | — |
| all | Gitleaks extra | loose | low-entropy | 3 | 0 | 71 | 1.0000 | [0.4385, 1.0000] | 0.0405 | [0.0139, 0.1125] | 0.0779 | — |
| all | Gitleaks extra | loose | npm | 63 | 0 | 9 | 1.0000 | [0.9425, 1.0000] | 0.8750 | [0.7792, 0.9328] | 0.9333 | — |
| all | Gitleaks extra | loose | openai | 50 | 0 | 23 | 1.0000 | [0.9287, 1.0000] | 0.6849 | [0.5714, 0.7800] | 0.8130 | — |
| all | Gitleaks extra | loose | passphrase | 9 | 0 | 81 | 1.0000 | [0.7009, 1.0000] | 0.1000 | [0.0535, 0.1792] | 0.1818 | — |
| all | Gitleaks extra | loose | private-key | 0 | 0 | 62 | — | — | 0.0000 | [0.0000, 0.0583] | 0.0000 | — |
| all | Gitleaks extra | loose | pypi | 46 | 0 | 25 | 1.0000 | [0.9229, 1.0000] | 0.6479 | [0.5318, 0.7488] | 0.7863 | — |
| all | Gitleaks extra | loose | random-password | 2 | 0 | 76 | 1.0000 | [0.3424, 1.0000] | 0.0256 | [0.0071, 0.0888] | 0.0500 | — |
| all | Gitleaks extra | loose | rule:hashicorp-tf-password | 0 | 6 | 0 | 0.0000 | [0.0000, 0.3903] | — | — | 0.0000 | — |
| all | Gitleaks extra | loose | sendgrid | 67 | 0 | 7 | 1.0000 | [0.9458, 1.0000] | 0.9054 | [0.8174, 0.9534] | 0.9504 | — |
| all | Gitleaks extra | loose | slack | 62 | 0 | 19 | 1.0000 | [0.9417, 1.0000] | 0.7654 | [0.6625, 0.8444] | 0.8671 | — |
| all | Gitleaks extra | loose | stripe | 69 | 0 | 4 | 1.0000 | [0.9473, 1.0000] | 0.9452 | [0.8674, 0.9785] | 0.9718 | — |
| all | Gitleaks extra | loose | telegram | 76 | 0 | 3 | 1.0000 | [0.9519, 1.0000] | 0.9620 | [0.8942, 0.9870] | 0.9806 | — |
| all | Gitleaks extra | shared-strict | aws | 80 | 0 | 4 | 1.0000 | [0.9542, 1.0000] | 0.9524 | [0.8839, 0.9813] | 0.9756 | — |
| all | Gitleaks extra | shared-strict | generic-base64 | 76 | 0 | 15 | 1.0000 | [0.9519, 1.0000] | 0.8352 | [0.7457, 0.8975] | 0.9102 | — |
| all | Gitleaks extra | shared-strict | generic-hex | 55 | 0 | 11 | 1.0000 | [0.9347, 1.0000] | 0.8333 | [0.7257, 0.9043] | 0.9091 | — |
| all | Gitleaks extra | shared-strict | github | 36 | 0 | 21 | 1.0000 | [0.9036, 1.0000] | 0.6316 | [0.5018, 0.7448] | 0.7742 | — |
| all | Gitleaks extra | shared-strict | gitlab | 74 | 0 | 4 | 1.0000 | [0.9507, 1.0000] | 0.9487 | [0.8754, 0.9799] | 0.9737 | — |
| all | Gitleaks extra | shared-strict | google | 63 | 0 | 3 | 1.0000 | [0.9425, 1.0000] | 0.9545 | [0.8747, 0.9844] | 0.9767 | — |
| all | Gitleaks extra | shared-strict | jwt | 0 | 0 | 77 | — | — | 0.0000 | [0.0000, 0.0475] | 0.0000 | — |
| all | Gitleaks extra | shared-strict | low-entropy | 1 | 0 | 73 | 1.0000 | [0.2065, 1.0000] | 0.0135 | [0.0024, 0.0727] | 0.0267 | — |
| all | Gitleaks extra | shared-strict | npm | 63 | 0 | 9 | 1.0000 | [0.9425, 1.0000] | 0.8750 | [0.7792, 0.9328] | 0.9333 | — |
| all | Gitleaks extra | shared-strict | openai | 0 | 0 | 73 | — | — | 0.0000 | [0.0000, 0.0500] | 0.0000 | — |
| all | Gitleaks extra | shared-strict | passphrase | 4 | 0 | 86 | 1.0000 | [0.5101, 1.0000] | 0.0444 | [0.0174, 0.1088] | 0.0851 | — |
| all | Gitleaks extra | shared-strict | private-key | 0 | 0 | 62 | — | — | 0.0000 | [0.0000, 0.0583] | 0.0000 | — |
| all | Gitleaks extra | shared-strict | pypi | 0 | 0 | 71 | — | — | 0.0000 | [0.0000, 0.0513] | 0.0000 | — |
| all | Gitleaks extra | shared-strict | random-password | 2 | 0 | 76 | 1.0000 | [0.3424, 1.0000] | 0.0256 | [0.0071, 0.0888] | 0.0500 | — |
| all | Gitleaks extra | shared-strict | rule:generic-api-key | 0 | 186 | 0 | 0.0000 | [0.0000, 0.0202] | — | — | 0.0000 | — |
| all | Gitleaks extra | shared-strict | sendgrid | 67 | 0 | 7 | 1.0000 | [0.9458, 1.0000] | 0.9054 | [0.8174, 0.9534] | 0.9504 | — |
| all | Gitleaks extra | shared-strict | slack | 33 | 0 | 48 | 1.0000 | [0.8957, 1.0000] | 0.4074 | [0.3070, 0.5162] | 0.5789 | — |
| all | Gitleaks extra | shared-strict | stripe | 69 | 0 | 4 | 1.0000 | [0.9473, 1.0000] | 0.9452 | [0.8674, 0.9785] | 0.9718 | — |
| all | Gitleaks extra | shared-strict | telegram | 76 | 0 | 3 | 1.0000 | [0.9519, 1.0000] | 0.9620 | [0.8942, 0.9870] | 0.9806 | — |

## Unsupported by tool

| Tool | Type |
| --- | --- |
| Gitleaks default | anthropic |
| Gitleaks default | database |
| Gitleaks extra | anthropic |
| Gitleaks extra | database |
