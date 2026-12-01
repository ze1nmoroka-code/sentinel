# V3-BEFORE-dev

Seeds 1101, 1102, 1103, 1104, 1105. 10 runs per tool.

1500 labels and 3000 designated negative lines.

Python 3.12.14 · git version 2.56.1 · Linux-6.18.57-x86_64-with-glibc2.41

Gitleaks 8.24.3 (version checked before runs).

## Whole split runtime

| Tool | Median seconds |
| --- | --- |
| Sentinel | 0.8732 |
| Gitleaks default | 1.0062 |
| Gitleaks extra | 1.0257 |

## Aggregate and per-seed totals

| scope | tool | matching | type | TP | FP | FN | Precision | P Wilson 95% | Recall | R Wilson 95% | F1 | FP per 1000 negative lines |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| all | Sentinel | strict | TOTAL | 1499 | 245 | 1 | 0.8595 | [0.8424, 0.8750] | 0.9993 | [0.9962, 0.9999] | 0.9242 | 81.67 |
| all | Sentinel | loose | TOTAL | 1499 | 245 | 1 | 0.8595 | [0.8424, 0.8750] | 0.9993 | [0.9962, 0.9999] | 0.9242 | 81.67 |
| all | Sentinel | shared-strict | TOTAL | 1354 | 138 | 1 | 0.9075 | [0.8917, 0.9212] | 0.9993 | [0.9958, 0.9999] | 0.9512 | 46.00 |
| 1101 | Sentinel | strict | TOTAL | 300 | 54 | 0 | 0.8475 | [0.8063, 0.8812] | 1.0000 | [0.9874, 1.0000] | 0.9174 | 90.00 |
| 1101 | Sentinel | loose | TOTAL | 300 | 54 | 0 | 0.8475 | [0.8063, 0.8812] | 1.0000 | [0.9874, 1.0000] | 0.9174 | 90.00 |
| 1101 | Sentinel | shared-strict | TOTAL | 273 | 32 | 0 | 0.8951 | [0.8556, 0.9247] | 1.0000 | [0.9861, 1.0000] | 0.9446 | 53.33 |
| 1102 | Sentinel | strict | TOTAL | 300 | 52 | 0 | 0.8523 | [0.8114, 0.8855] | 1.0000 | [0.9874, 1.0000] | 0.9202 | 86.67 |
| 1102 | Sentinel | loose | TOTAL | 300 | 52 | 0 | 0.8523 | [0.8114, 0.8855] | 1.0000 | [0.9874, 1.0000] | 0.9202 | 86.67 |
| 1102 | Sentinel | shared-strict | TOTAL | 263 | 36 | 0 | 0.8796 | [0.8378, 0.9118] | 1.0000 | [0.9856, 1.0000] | 0.9359 | 60.00 |
| 1103 | Sentinel | strict | TOTAL | 300 | 41 | 0 | 0.8798 | [0.8409, 0.9101] | 1.0000 | [0.9874, 1.0000] | 0.9360 | 68.33 |
| 1103 | Sentinel | loose | TOTAL | 300 | 41 | 0 | 0.8798 | [0.8409, 0.9101] | 1.0000 | [0.9874, 1.0000] | 0.9360 | 68.33 |
| 1103 | Sentinel | shared-strict | TOTAL | 276 | 22 | 0 | 0.9262 | [0.8908, 0.9507] | 1.0000 | [0.9863, 1.0000] | 0.9617 | 36.67 |
| 1104 | Sentinel | strict | TOTAL | 300 | 48 | 0 | 0.8621 | [0.8219, 0.8944] | 1.0000 | [0.9874, 1.0000] | 0.9259 | 80.00 |
| 1104 | Sentinel | loose | TOTAL | 300 | 48 | 0 | 0.8621 | [0.8219, 0.8944] | 1.0000 | [0.9874, 1.0000] | 0.9259 | 80.00 |
| 1104 | Sentinel | shared-strict | TOTAL | 269 | 25 | 0 | 0.9150 | [0.8775, 0.9417] | 1.0000 | [0.9859, 1.0000] | 0.9556 | 41.67 |
| 1105 | Sentinel | strict | TOTAL | 299 | 50 | 1 | 0.8567 | [0.8161, 0.8896] | 0.9967 | [0.9814, 0.9994] | 0.9214 | 83.33 |
| 1105 | Sentinel | loose | TOTAL | 299 | 50 | 1 | 0.8567 | [0.8161, 0.8896] | 0.9967 | [0.9814, 0.9994] | 0.9214 | 83.33 |
| 1105 | Sentinel | shared-strict | TOTAL | 273 | 23 | 1 | 0.9223 | [0.8861, 0.9477] | 0.9964 | [0.9796, 0.9994] | 0.9579 | 38.33 |
| all | Gitleaks default | strict | TOTAL | 668 | 206 | 832 | 0.7643 | [0.7350, 0.7912] | 0.4453 | [0.4204, 0.4706] | 0.5628 | 0.00 |
| all | Gitleaks default | loose | TOTAL | 869 | 5 | 631 | 0.9943 | [0.9867, 0.9976] | 0.5793 | [0.5542, 0.6041] | 0.7321 | 0.00 |
| all | Gitleaks default | shared-strict | TOTAL | 668 | 192 | 687 | 0.7767 | [0.7477, 0.8033] | 0.4930 | [0.4664, 0.5196] | 0.6032 | 0.00 |
| 1101 | Gitleaks default | strict | TOTAL | 129 | 47 | 171 | 0.7330 | [0.6631, 0.7928] | 0.4300 | [0.3752, 0.4866] | 0.5420 | 0.00 |
| 1101 | Gitleaks default | loose | TOTAL | 176 | 0 | 124 | 1.0000 | [0.9786, 1.0000] | 0.5867 | [0.5302, 0.6410] | 0.7395 | 0.00 |
| 1101 | Gitleaks default | shared-strict | TOTAL | 129 | 45 | 144 | 0.7414 | [0.6716, 0.8007] | 0.4725 | [0.4141, 0.5317] | 0.5772 | 0.00 |
| 1102 | Gitleaks default | strict | TOTAL | 126 | 40 | 174 | 0.7590 | [0.6886, 0.8178] | 0.4200 | [0.3655, 0.4765] | 0.5408 | 0.00 |
| 1102 | Gitleaks default | loose | TOTAL | 163 | 3 | 137 | 0.9819 | [0.9482, 0.9938] | 0.5433 | [0.4868, 0.5988] | 0.6996 | 0.00 |
| 1102 | Gitleaks default | shared-strict | TOTAL | 126 | 33 | 137 | 0.7925 | [0.7229, 0.8482] | 0.4791 | [0.4194, 0.5393] | 0.5972 | 0.00 |
| 1103 | Gitleaks default | strict | TOTAL | 135 | 32 | 165 | 0.8084 | [0.7420, 0.8609] | 0.4500 | [0.3947, 0.5066] | 0.5782 | 0.00 |
| 1103 | Gitleaks default | loose | TOTAL | 167 | 0 | 133 | 1.0000 | [0.9775, 1.0000] | 0.5567 | [0.5001, 0.6118] | 0.7152 | 0.00 |
| 1103 | Gitleaks default | shared-strict | TOTAL | 135 | 30 | 141 | 0.8182 | [0.7523, 0.8696] | 0.4891 | [0.4307, 0.5478] | 0.6122 | 0.00 |
| 1104 | Gitleaks default | strict | TOTAL | 131 | 51 | 169 | 0.7198 | [0.6505, 0.7800] | 0.4367 | [0.3817, 0.4932] | 0.5436 | 0.00 |
| 1104 | Gitleaks default | loose | TOTAL | 180 | 2 | 120 | 0.9890 | [0.9608, 0.9970] | 0.6000 | [0.5436, 0.6538] | 0.7469 | 0.00 |
| 1104 | Gitleaks default | shared-strict | TOTAL | 131 | 49 | 138 | 0.7278 | [0.6585, 0.7875] | 0.4870 | [0.4279, 0.5465] | 0.5835 | 0.00 |
| 1105 | Gitleaks default | strict | TOTAL | 147 | 36 | 153 | 0.8033 | [0.7397, 0.8544] | 0.4900 | [0.4339, 0.5463] | 0.6087 | 0.00 |
| 1105 | Gitleaks default | loose | TOTAL | 183 | 0 | 117 | 1.0000 | [0.9794, 1.0000] | 0.6100 | [0.5537, 0.6635] | 0.7578 | 0.00 |
| 1105 | Gitleaks default | shared-strict | TOTAL | 147 | 35 | 127 | 0.8077 | [0.7443, 0.8584] | 0.5365 | [0.4774, 0.5946] | 0.6447 | 0.00 |
| all | Gitleaks extra | strict | TOTAL | 744 | 206 | 756 | 0.7832 | [0.7558, 0.8082] | 0.4960 | [0.4707, 0.5213] | 0.6073 | 0.00 |
| all | Gitleaks extra | loose | TOTAL | 945 | 5 | 555 | 0.9947 | [0.9877, 0.9977] | 0.6300 | [0.6053, 0.6541] | 0.7714 | 0.00 |
| all | Gitleaks extra | shared-strict | TOTAL | 744 | 192 | 611 | 0.7949 | [0.7678, 0.8195] | 0.5491 | [0.5225, 0.5754] | 0.6495 | 0.00 |
| 1101 | Gitleaks extra | strict | TOTAL | 143 | 47 | 157 | 0.7526 | [0.6867, 0.8086] | 0.4767 | [0.4208, 0.5331] | 0.5837 | 0.00 |
| 1101 | Gitleaks extra | loose | TOTAL | 190 | 0 | 110 | 1.0000 | [0.9802, 1.0000] | 0.6333 | [0.5774, 0.6859] | 0.7755 | 0.00 |
| 1101 | Gitleaks extra | shared-strict | TOTAL | 143 | 45 | 130 | 0.7606 | [0.6948, 0.8160] | 0.5238 | [0.4646, 0.5823] | 0.6204 | 0.00 |
| 1102 | Gitleaks extra | strict | TOTAL | 142 | 40 | 158 | 0.7802 | [0.7146, 0.8342] | 0.4733 | [0.4175, 0.5298] | 0.5892 | 0.00 |
| 1102 | Gitleaks extra | loose | TOTAL | 179 | 3 | 121 | 0.9835 | [0.9527, 0.9944] | 0.5967 | [0.5403, 0.6506] | 0.7427 | 0.00 |
| 1102 | Gitleaks extra | shared-strict | TOTAL | 142 | 33 | 121 | 0.8114 | [0.7470, 0.8625] | 0.5399 | [0.4795, 0.5992] | 0.6484 | 0.00 |
| 1103 | Gitleaks extra | strict | TOTAL | 158 | 32 | 142 | 0.8316 | [0.7719, 0.8781] | 0.5267 | [0.4702, 0.5825] | 0.6449 | 0.00 |
| 1103 | Gitleaks extra | loose | TOTAL | 190 | 0 | 110 | 1.0000 | [0.9802, 1.0000] | 0.6333 | [0.5774, 0.6859] | 0.7755 | 0.00 |
| 1103 | Gitleaks extra | shared-strict | TOTAL | 158 | 30 | 118 | 0.8404 | [0.7813, 0.8859] | 0.5725 | [0.5135, 0.6294] | 0.6810 | 0.00 |
| 1104 | Gitleaks extra | strict | TOTAL | 140 | 51 | 160 | 0.7330 | [0.6661, 0.7907] | 0.4667 | [0.4110, 0.5232] | 0.5703 | 0.00 |
| 1104 | Gitleaks extra | loose | TOTAL | 189 | 2 | 111 | 0.9895 | [0.9626, 0.9971] | 0.6300 | [0.5740, 0.6827] | 0.7699 | 0.00 |
| 1104 | Gitleaks extra | shared-strict | TOTAL | 140 | 49 | 129 | 0.7407 | [0.6739, 0.7980] | 0.5204 | [0.4609, 0.5794] | 0.6114 | 0.00 |
| 1105 | Gitleaks extra | strict | TOTAL | 161 | 36 | 139 | 0.8173 | [0.7574, 0.8650] | 0.5367 | [0.4801, 0.5923] | 0.6479 | 0.00 |
| 1105 | Gitleaks extra | loose | TOTAL | 197 | 0 | 103 | 1.0000 | [0.9809, 1.0000] | 0.6567 | [0.6013, 0.7081] | 0.7928 | 0.00 |
| 1105 | Gitleaks extra | shared-strict | TOTAL | 161 | 35 | 113 | 0.8214 | [0.7618, 0.8687] | 0.5876 | [0.5285, 0.6443] | 0.6851 | 0.00 |

## Aggregate per type

| scope | tool | matching | type | TP | FP | FN | Precision | P Wilson 95% | Recall | R Wilson 95% | F1 | FP per 1000 negative lines |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| all | Sentinel | strict | anthropic | 77 | 0 | 0 | 1.0000 | [0.9525, 1.0000] | 1.0000 | [0.9525, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | aws | 76 | 0 | 0 | 1.0000 | [0.9519, 1.0000] | 1.0000 | [0.9519, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | database | 68 | 107 | 0 | 0.3886 | [0.3195, 0.4624] | 1.0000 | [0.9465, 1.0000] | 0.5597 | — |
| all | Sentinel | strict | generic-base64 | 75 | 0 | 1 | 1.0000 | [0.9513, 1.0000] | 0.9868 | [0.9292, 0.9977] | 0.9934 | — |
| all | Sentinel | strict | generic-hex | 77 | 0 | 0 | 1.0000 | [0.9525, 1.0000] | 1.0000 | [0.9525, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | github | 84 | 0 | 0 | 1.0000 | [0.9563, 1.0000] | 1.0000 | [0.9563, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | gitlab | 69 | 0 | 0 | 1.0000 | [0.9473, 1.0000] | 1.0000 | [0.9473, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | google | 78 | 0 | 0 | 1.0000 | [0.9531, 1.0000] | 1.0000 | [0.9531, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | jwt | 75 | 0 | 0 | 1.0000 | [0.9513, 1.0000] | 1.0000 | [0.9513, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | low-entropy | 65 | 0 | 0 | 1.0000 | [0.9442, 1.0000] | 1.0000 | [0.9442, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | npm | 71 | 0 | 0 | 1.0000 | [0.9487, 1.0000] | 1.0000 | [0.9487, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | openai | 77 | 0 | 0 | 1.0000 | [0.9525, 1.0000] | 1.0000 | [0.9525, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | passphrase | 77 | 0 | 0 | 1.0000 | [0.9525, 1.0000] | 1.0000 | [0.9525, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | private-key | 57 | 0 | 0 | 1.0000 | [0.9369, 1.0000] | 1.0000 | [0.9369, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | pypi | 84 | 0 | 0 | 1.0000 | [0.9563, 1.0000] | 1.0000 | [0.9563, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | random-password | 73 | 0 | 0 | 1.0000 | [0.9500, 1.0000] | 1.0000 | [0.9500, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | rule:hardcoded-credential | 0 | 138 | 0 | 0.0000 | [0.0000, 0.0271] | — | — | 0.0000 | — |
| all | Sentinel | strict | sendgrid | 88 | 0 | 0 | 1.0000 | [0.9582, 1.0000] | 1.0000 | [0.9582, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | slack | 84 | 0 | 0 | 1.0000 | [0.9563, 1.0000] | 1.0000 | [0.9563, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | stripe | 73 | 0 | 0 | 1.0000 | [0.9500, 1.0000] | 1.0000 | [0.9500, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | telegram | 71 | 0 | 0 | 1.0000 | [0.9487, 1.0000] | 1.0000 | [0.9487, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | anthropic | 77 | 0 | 0 | 1.0000 | [0.9525, 1.0000] | 1.0000 | [0.9525, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | aws | 76 | 0 | 0 | 1.0000 | [0.9519, 1.0000] | 1.0000 | [0.9519, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | database | 68 | 107 | 0 | 0.3886 | [0.3195, 0.4624] | 1.0000 | [0.9465, 1.0000] | 0.5597 | — |
| all | Sentinel | loose | generic-base64 | 75 | 0 | 1 | 1.0000 | [0.9513, 1.0000] | 0.9868 | [0.9292, 0.9977] | 0.9934 | — |
| all | Sentinel | loose | generic-hex | 77 | 0 | 0 | 1.0000 | [0.9525, 1.0000] | 1.0000 | [0.9525, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | github | 84 | 0 | 0 | 1.0000 | [0.9563, 1.0000] | 1.0000 | [0.9563, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | gitlab | 69 | 0 | 0 | 1.0000 | [0.9473, 1.0000] | 1.0000 | [0.9473, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | google | 78 | 0 | 0 | 1.0000 | [0.9531, 1.0000] | 1.0000 | [0.9531, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | jwt | 75 | 0 | 0 | 1.0000 | [0.9513, 1.0000] | 1.0000 | [0.9513, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | low-entropy | 65 | 0 | 0 | 1.0000 | [0.9442, 1.0000] | 1.0000 | [0.9442, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | npm | 71 | 0 | 0 | 1.0000 | [0.9487, 1.0000] | 1.0000 | [0.9487, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | openai | 77 | 0 | 0 | 1.0000 | [0.9525, 1.0000] | 1.0000 | [0.9525, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | passphrase | 77 | 0 | 0 | 1.0000 | [0.9525, 1.0000] | 1.0000 | [0.9525, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | private-key | 57 | 0 | 0 | 1.0000 | [0.9369, 1.0000] | 1.0000 | [0.9369, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | pypi | 84 | 0 | 0 | 1.0000 | [0.9563, 1.0000] | 1.0000 | [0.9563, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | random-password | 73 | 0 | 0 | 1.0000 | [0.9500, 1.0000] | 1.0000 | [0.9500, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | rule:hardcoded-credential | 0 | 138 | 0 | 0.0000 | [0.0000, 0.0271] | — | — | 0.0000 | — |
| all | Sentinel | loose | sendgrid | 88 | 0 | 0 | 1.0000 | [0.9582, 1.0000] | 1.0000 | [0.9582, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | slack | 84 | 0 | 0 | 1.0000 | [0.9563, 1.0000] | 1.0000 | [0.9563, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | stripe | 73 | 0 | 0 | 1.0000 | [0.9500, 1.0000] | 1.0000 | [0.9500, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | telegram | 71 | 0 | 0 | 1.0000 | [0.9487, 1.0000] | 1.0000 | [0.9487, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | aws | 76 | 0 | 0 | 1.0000 | [0.9519, 1.0000] | 1.0000 | [0.9519, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | generic-base64 | 75 | 0 | 1 | 1.0000 | [0.9513, 1.0000] | 0.9868 | [0.9292, 0.9977] | 0.9934 | — |
| all | Sentinel | shared-strict | generic-hex | 77 | 0 | 0 | 1.0000 | [0.9525, 1.0000] | 1.0000 | [0.9525, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | github | 84 | 0 | 0 | 1.0000 | [0.9563, 1.0000] | 1.0000 | [0.9563, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | gitlab | 69 | 0 | 0 | 1.0000 | [0.9473, 1.0000] | 1.0000 | [0.9473, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | google | 78 | 0 | 0 | 1.0000 | [0.9531, 1.0000] | 1.0000 | [0.9531, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | jwt | 75 | 0 | 0 | 1.0000 | [0.9513, 1.0000] | 1.0000 | [0.9513, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | low-entropy | 65 | 0 | 0 | 1.0000 | [0.9442, 1.0000] | 1.0000 | [0.9442, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | npm | 71 | 0 | 0 | 1.0000 | [0.9487, 1.0000] | 1.0000 | [0.9487, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | openai | 77 | 0 | 0 | 1.0000 | [0.9525, 1.0000] | 1.0000 | [0.9525, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | passphrase | 77 | 0 | 0 | 1.0000 | [0.9525, 1.0000] | 1.0000 | [0.9525, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | private-key | 57 | 0 | 0 | 1.0000 | [0.9369, 1.0000] | 1.0000 | [0.9369, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | pypi | 84 | 0 | 0 | 1.0000 | [0.9563, 1.0000] | 1.0000 | [0.9563, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | random-password | 73 | 0 | 0 | 1.0000 | [0.9500, 1.0000] | 1.0000 | [0.9500, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | rule:hardcoded-credential | 0 | 138 | 0 | 0.0000 | [0.0000, 0.0271] | — | — | 0.0000 | — |
| all | Sentinel | shared-strict | sendgrid | 88 | 0 | 0 | 1.0000 | [0.9582, 1.0000] | 1.0000 | [0.9582, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | slack | 84 | 0 | 0 | 1.0000 | [0.9563, 1.0000] | 1.0000 | [0.9563, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | stripe | 73 | 0 | 0 | 1.0000 | [0.9500, 1.0000] | 1.0000 | [0.9500, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | telegram | 71 | 0 | 0 | 1.0000 | [0.9487, 1.0000] | 1.0000 | [0.9487, 1.0000] | 1.0000 | — |
| all | Gitleaks default | strict | anthropic | 0 | 0 | 77 | — | — | 0.0000 | [0.0000, 0.0475] | 0.0000 | — |
| all | Gitleaks default | strict | aws | 72 | 0 | 4 | 1.0000 | [0.9493, 1.0000] | 0.9474 | [0.8723, 0.9793] | 0.9730 | — |
| all | Gitleaks default | strict | database | 0 | 0 | 68 | — | — | 0.0000 | [0.0000, 0.0535] | 0.0000 | — |
| all | Gitleaks default | strict | generic-base64 | 61 | 0 | 15 | 1.0000 | [0.9408, 1.0000] | 0.8026 | [0.6996, 0.8766] | 0.8905 | — |
| all | Gitleaks default | strict | generic-hex | 55 | 0 | 22 | 1.0000 | [0.9347, 1.0000] | 0.7143 | [0.6051, 0.8031] | 0.8333 | — |
| all | Gitleaks default | strict | github | 80 | 0 | 4 | 1.0000 | [0.9542, 1.0000] | 0.9524 | [0.8839, 0.9813] | 0.9756 | — |
| all | Gitleaks default | strict | gitlab | 66 | 0 | 3 | 1.0000 | [0.9450, 1.0000] | 0.9565 | [0.8798, 0.9851] | 0.9778 | — |
| all | Gitleaks default | strict | google | 73 | 0 | 5 | 1.0000 | [0.9500, 1.0000] | 0.9359 | [0.8586, 0.9723] | 0.9669 | — |
| all | Gitleaks default | strict | jwt | 0 | 0 | 75 | — | — | 0.0000 | [0.0000, 0.0487] | 0.0000 | — |
| all | Gitleaks default | strict | low-entropy | 3 | 0 | 62 | 1.0000 | [0.4385, 1.0000] | 0.0462 | [0.0158, 0.1271] | 0.0882 | — |
| all | Gitleaks default | strict | npm | 69 | 0 | 2 | 1.0000 | [0.9473, 1.0000] | 0.9718 | [0.9030, 0.9922] | 0.9857 | — |
| all | Gitleaks default | strict | openai | 0 | 0 | 77 | — | — | 0.0000 | [0.0000, 0.0475] | 0.0000 | — |
| all | Gitleaks default | strict | passphrase | 5 | 0 | 72 | 1.0000 | [0.5655, 1.0000] | 0.0649 | [0.0281, 0.1432] | 0.1220 | — |
| all | Gitleaks default | strict | private-key | 0 | 0 | 57 | — | — | 0.0000 | [0.0000, 0.0631] | 0.0000 | — |
| all | Gitleaks default | strict | pypi | 0 | 0 | 84 | — | — | 0.0000 | [0.0000, 0.0437] | 0.0000 | — |
| all | Gitleaks default | strict | random-password | 1 | 0 | 72 | 1.0000 | [0.2065, 1.0000] | 0.0137 | [0.0024, 0.0736] | 0.0270 | — |
| all | Gitleaks default | strict | rule:generic-api-key | 0 | 192 | 0 | 0.0000 | [0.0000, 0.0196] | — | — | 0.0000 | — |
| all | Gitleaks default | strict | rule:hashicorp-tf-password | 0 | 14 | 0 | 0.0000 | [0.0000, 0.2153] | — | — | 0.0000 | — |
| all | Gitleaks default | strict | sendgrid | 80 | 0 | 8 | 1.0000 | [0.9542, 1.0000] | 0.9091 | [0.8307, 0.9532] | 0.9524 | — |
| all | Gitleaks default | strict | slack | 33 | 0 | 51 | 1.0000 | [0.8957, 1.0000] | 0.3929 | [0.2953, 0.4998] | 0.5641 | — |
| all | Gitleaks default | strict | stripe | 70 | 0 | 3 | 1.0000 | [0.9480, 1.0000] | 0.9589 | [0.8860, 0.9859] | 0.9790 | — |
| all | Gitleaks default | strict | telegram | 0 | 0 | 71 | — | — | 0.0000 | [0.0000, 0.0513] | 0.0000 | — |
| all | Gitleaks default | loose | anthropic | 0 | 0 | 77 | — | — | 0.0000 | [0.0000, 0.0475] | 0.0000 | — |
| all | Gitleaks default | loose | aws | 72 | 0 | 4 | 1.0000 | [0.9493, 1.0000] | 0.9474 | [0.8723, 0.9793] | 0.9730 | — |
| all | Gitleaks default | loose | database | 1 | 0 | 67 | 1.0000 | [0.2065, 1.0000] | 0.0147 | [0.0026, 0.0787] | 0.0290 | — |
| all | Gitleaks default | loose | generic-base64 | 61 | 0 | 15 | 1.0000 | [0.9408, 1.0000] | 0.8026 | [0.6996, 0.8766] | 0.8905 | — |
| all | Gitleaks default | loose | generic-hex | 55 | 0 | 22 | 1.0000 | [0.9347, 1.0000] | 0.7143 | [0.6051, 0.8031] | 0.8333 | — |
| all | Gitleaks default | loose | github | 80 | 0 | 4 | 1.0000 | [0.9542, 1.0000] | 0.9524 | [0.8839, 0.9813] | 0.9756 | — |
| all | Gitleaks default | loose | gitlab | 66 | 0 | 3 | 1.0000 | [0.9450, 1.0000] | 0.9565 | [0.8798, 0.9851] | 0.9778 | — |
| all | Gitleaks default | loose | google | 73 | 0 | 5 | 1.0000 | [0.9500, 1.0000] | 0.9359 | [0.8586, 0.9723] | 0.9669 | — |
| all | Gitleaks default | loose | jwt | 47 | 0 | 28 | 1.0000 | [0.9244, 1.0000] | 0.6267 | [0.5135, 0.7274] | 0.7705 | — |
| all | Gitleaks default | loose | low-entropy | 9 | 0 | 56 | 1.0000 | [0.7009, 1.0000] | 0.1385 | [0.0746, 0.2427] | 0.2432 | — |
| all | Gitleaks default | loose | npm | 69 | 0 | 2 | 1.0000 | [0.9473, 1.0000] | 0.9718 | [0.9030, 0.9922] | 0.9857 | — |
| all | Gitleaks default | loose | openai | 50 | 0 | 27 | 1.0000 | [0.9287, 1.0000] | 0.6494 | [0.5380, 0.7465] | 0.7874 | — |
| all | Gitleaks default | loose | passphrase | 8 | 0 | 69 | 1.0000 | [0.6756, 1.0000] | 0.1039 | [0.0536, 0.1918] | 0.1882 | — |
| all | Gitleaks default | loose | private-key | 0 | 0 | 57 | — | — | 0.0000 | [0.0000, 0.0631] | 0.0000 | — |
| all | Gitleaks default | loose | pypi | 60 | 0 | 24 | 1.0000 | [0.9398, 1.0000] | 0.7143 | [0.6100, 0.7998] | 0.8333 | — |
| all | Gitleaks default | loose | random-password | 1 | 0 | 72 | 1.0000 | [0.2065, 1.0000] | 0.0137 | [0.0024, 0.0736] | 0.0270 | — |
| all | Gitleaks default | loose | rule:hashicorp-tf-password | 0 | 5 | 0 | 0.0000 | [0.0000, 0.4345] | — | — | 0.0000 | — |
| all | Gitleaks default | loose | sendgrid | 80 | 0 | 8 | 1.0000 | [0.9542, 1.0000] | 0.9091 | [0.8307, 0.9532] | 0.9524 | — |
| all | Gitleaks default | loose | slack | 66 | 0 | 18 | 1.0000 | [0.9450, 1.0000] | 0.7857 | [0.6865, 0.8599] | 0.8800 | — |
| all | Gitleaks default | loose | stripe | 70 | 0 | 3 | 1.0000 | [0.9480, 1.0000] | 0.9589 | [0.8860, 0.9859] | 0.9790 | — |
| all | Gitleaks default | loose | telegram | 1 | 0 | 70 | 1.0000 | [0.2065, 1.0000] | 0.0141 | [0.0025, 0.0756] | 0.0278 | — |
| all | Gitleaks default | shared-strict | aws | 72 | 0 | 4 | 1.0000 | [0.9493, 1.0000] | 0.9474 | [0.8723, 0.9793] | 0.9730 | — |
| all | Gitleaks default | shared-strict | generic-base64 | 61 | 0 | 15 | 1.0000 | [0.9408, 1.0000] | 0.8026 | [0.6996, 0.8766] | 0.8905 | — |
| all | Gitleaks default | shared-strict | generic-hex | 55 | 0 | 22 | 1.0000 | [0.9347, 1.0000] | 0.7143 | [0.6051, 0.8031] | 0.8333 | — |
| all | Gitleaks default | shared-strict | github | 80 | 0 | 4 | 1.0000 | [0.9542, 1.0000] | 0.9524 | [0.8839, 0.9813] | 0.9756 | — |
| all | Gitleaks default | shared-strict | gitlab | 66 | 0 | 3 | 1.0000 | [0.9450, 1.0000] | 0.9565 | [0.8798, 0.9851] | 0.9778 | — |
| all | Gitleaks default | shared-strict | google | 73 | 0 | 5 | 1.0000 | [0.9500, 1.0000] | 0.9359 | [0.8586, 0.9723] | 0.9669 | — |
| all | Gitleaks default | shared-strict | jwt | 0 | 0 | 75 | — | — | 0.0000 | [0.0000, 0.0487] | 0.0000 | — |
| all | Gitleaks default | shared-strict | low-entropy | 3 | 0 | 62 | 1.0000 | [0.4385, 1.0000] | 0.0462 | [0.0158, 0.1271] | 0.0882 | — |
| all | Gitleaks default | shared-strict | npm | 69 | 0 | 2 | 1.0000 | [0.9473, 1.0000] | 0.9718 | [0.9030, 0.9922] | 0.9857 | — |
| all | Gitleaks default | shared-strict | openai | 0 | 0 | 77 | — | — | 0.0000 | [0.0000, 0.0475] | 0.0000 | — |
| all | Gitleaks default | shared-strict | passphrase | 5 | 0 | 72 | 1.0000 | [0.5655, 1.0000] | 0.0649 | [0.0281, 0.1432] | 0.1220 | — |
| all | Gitleaks default | shared-strict | private-key | 0 | 0 | 57 | — | — | 0.0000 | [0.0000, 0.0631] | 0.0000 | — |
| all | Gitleaks default | shared-strict | pypi | 0 | 0 | 84 | — | — | 0.0000 | [0.0000, 0.0437] | 0.0000 | — |
| all | Gitleaks default | shared-strict | random-password | 1 | 0 | 72 | 1.0000 | [0.2065, 1.0000] | 0.0137 | [0.0024, 0.0736] | 0.0270 | — |
| all | Gitleaks default | shared-strict | rule:generic-api-key | 0 | 192 | 0 | 0.0000 | [0.0000, 0.0196] | — | — | 0.0000 | — |
| all | Gitleaks default | shared-strict | sendgrid | 80 | 0 | 8 | 1.0000 | [0.9542, 1.0000] | 0.9091 | [0.8307, 0.9532] | 0.9524 | — |
| all | Gitleaks default | shared-strict | slack | 33 | 0 | 51 | 1.0000 | [0.8957, 1.0000] | 0.3929 | [0.2953, 0.4998] | 0.5641 | — |
| all | Gitleaks default | shared-strict | stripe | 70 | 0 | 3 | 1.0000 | [0.9480, 1.0000] | 0.9589 | [0.8860, 0.9859] | 0.9790 | — |
| all | Gitleaks default | shared-strict | telegram | 0 | 0 | 71 | — | — | 0.0000 | [0.0000, 0.0513] | 0.0000 | — |
| all | Gitleaks extra | strict | anthropic | 0 | 0 | 77 | — | — | 0.0000 | [0.0000, 0.0475] | 0.0000 | — |
| all | Gitleaks extra | strict | aws | 72 | 0 | 4 | 1.0000 | [0.9493, 1.0000] | 0.9474 | [0.8723, 0.9793] | 0.9730 | — |
| all | Gitleaks extra | strict | database | 0 | 0 | 68 | — | — | 0.0000 | [0.0000, 0.0535] | 0.0000 | — |
| all | Gitleaks extra | strict | generic-base64 | 61 | 0 | 15 | 1.0000 | [0.9408, 1.0000] | 0.8026 | [0.6996, 0.8766] | 0.8905 | — |
| all | Gitleaks extra | strict | generic-hex | 64 | 0 | 13 | 1.0000 | [0.9434, 1.0000] | 0.8312 | [0.7323, 0.8986] | 0.9078 | — |
| all | Gitleaks extra | strict | github | 80 | 0 | 4 | 1.0000 | [0.9542, 1.0000] | 0.9524 | [0.8839, 0.9813] | 0.9756 | — |
| all | Gitleaks extra | strict | gitlab | 66 | 0 | 3 | 1.0000 | [0.9450, 1.0000] | 0.9565 | [0.8798, 0.9851] | 0.9778 | — |
| all | Gitleaks extra | strict | google | 73 | 0 | 5 | 1.0000 | [0.9500, 1.0000] | 0.9359 | [0.8586, 0.9723] | 0.9669 | — |
| all | Gitleaks extra | strict | jwt | 0 | 0 | 75 | — | — | 0.0000 | [0.0000, 0.0487] | 0.0000 | — |
| all | Gitleaks extra | strict | low-entropy | 3 | 0 | 62 | 1.0000 | [0.4385, 1.0000] | 0.0462 | [0.0158, 0.1271] | 0.0882 | — |
| all | Gitleaks extra | strict | npm | 69 | 0 | 2 | 1.0000 | [0.9473, 1.0000] | 0.9718 | [0.9030, 0.9922] | 0.9857 | — |
| all | Gitleaks extra | strict | openai | 0 | 0 | 77 | — | — | 0.0000 | [0.0000, 0.0475] | 0.0000 | — |
| all | Gitleaks extra | strict | passphrase | 5 | 0 | 72 | 1.0000 | [0.5655, 1.0000] | 0.0649 | [0.0281, 0.1432] | 0.1220 | — |
| all | Gitleaks extra | strict | private-key | 0 | 0 | 57 | — | — | 0.0000 | [0.0000, 0.0631] | 0.0000 | — |
| all | Gitleaks extra | strict | pypi | 0 | 0 | 84 | — | — | 0.0000 | [0.0000, 0.0437] | 0.0000 | — |
| all | Gitleaks extra | strict | random-password | 1 | 0 | 72 | 1.0000 | [0.2065, 1.0000] | 0.0137 | [0.0024, 0.0736] | 0.0270 | — |
| all | Gitleaks extra | strict | rule:generic-api-key | 0 | 192 | 0 | 0.0000 | [0.0000, 0.0196] | — | — | 0.0000 | — |
| all | Gitleaks extra | strict | rule:hashicorp-tf-password | 0 | 14 | 0 | 0.0000 | [0.0000, 0.2153] | — | — | 0.0000 | — |
| all | Gitleaks extra | strict | sendgrid | 80 | 0 | 8 | 1.0000 | [0.9542, 1.0000] | 0.9091 | [0.8307, 0.9532] | 0.9524 | — |
| all | Gitleaks extra | strict | slack | 33 | 0 | 51 | 1.0000 | [0.8957, 1.0000] | 0.3929 | [0.2953, 0.4998] | 0.5641 | — |
| all | Gitleaks extra | strict | stripe | 70 | 0 | 3 | 1.0000 | [0.9480, 1.0000] | 0.9589 | [0.8860, 0.9859] | 0.9790 | — |
| all | Gitleaks extra | strict | telegram | 67 | 0 | 4 | 1.0000 | [0.9458, 1.0000] | 0.9437 | [0.8639, 0.9779] | 0.9710 | — |
| all | Gitleaks extra | loose | anthropic | 0 | 0 | 77 | — | — | 0.0000 | [0.0000, 0.0475] | 0.0000 | — |
| all | Gitleaks extra | loose | aws | 72 | 0 | 4 | 1.0000 | [0.9493, 1.0000] | 0.9474 | [0.8723, 0.9793] | 0.9730 | — |
| all | Gitleaks extra | loose | database | 1 | 0 | 67 | 1.0000 | [0.2065, 1.0000] | 0.0147 | [0.0026, 0.0787] | 0.0290 | — |
| all | Gitleaks extra | loose | generic-base64 | 61 | 0 | 15 | 1.0000 | [0.9408, 1.0000] | 0.8026 | [0.6996, 0.8766] | 0.8905 | — |
| all | Gitleaks extra | loose | generic-hex | 64 | 0 | 13 | 1.0000 | [0.9434, 1.0000] | 0.8312 | [0.7323, 0.8986] | 0.9078 | — |
| all | Gitleaks extra | loose | github | 80 | 0 | 4 | 1.0000 | [0.9542, 1.0000] | 0.9524 | [0.8839, 0.9813] | 0.9756 | — |
| all | Gitleaks extra | loose | gitlab | 66 | 0 | 3 | 1.0000 | [0.9450, 1.0000] | 0.9565 | [0.8798, 0.9851] | 0.9778 | — |
| all | Gitleaks extra | loose | google | 73 | 0 | 5 | 1.0000 | [0.9500, 1.0000] | 0.9359 | [0.8586, 0.9723] | 0.9669 | — |
| all | Gitleaks extra | loose | jwt | 48 | 0 | 27 | 1.0000 | [0.9259, 1.0000] | 0.6400 | [0.5270, 0.7394] | 0.7805 | — |
| all | Gitleaks extra | loose | low-entropy | 9 | 0 | 56 | 1.0000 | [0.7009, 1.0000] | 0.1385 | [0.0746, 0.2427] | 0.2432 | — |
| all | Gitleaks extra | loose | npm | 69 | 0 | 2 | 1.0000 | [0.9473, 1.0000] | 0.9718 | [0.9030, 0.9922] | 0.9857 | — |
| all | Gitleaks extra | loose | openai | 50 | 0 | 27 | 1.0000 | [0.9287, 1.0000] | 0.6494 | [0.5380, 0.7465] | 0.7874 | — |
| all | Gitleaks extra | loose | passphrase | 8 | 0 | 69 | 1.0000 | [0.6756, 1.0000] | 0.1039 | [0.0536, 0.1918] | 0.1882 | — |
| all | Gitleaks extra | loose | private-key | 0 | 0 | 57 | — | — | 0.0000 | [0.0000, 0.0631] | 0.0000 | — |
| all | Gitleaks extra | loose | pypi | 60 | 0 | 24 | 1.0000 | [0.9398, 1.0000] | 0.7143 | [0.6100, 0.7998] | 0.8333 | — |
| all | Gitleaks extra | loose | random-password | 1 | 0 | 72 | 1.0000 | [0.2065, 1.0000] | 0.0137 | [0.0024, 0.0736] | 0.0270 | — |
| all | Gitleaks extra | loose | rule:hashicorp-tf-password | 0 | 5 | 0 | 0.0000 | [0.0000, 0.4345] | — | — | 0.0000 | — |
| all | Gitleaks extra | loose | sendgrid | 80 | 0 | 8 | 1.0000 | [0.9542, 1.0000] | 0.9091 | [0.8307, 0.9532] | 0.9524 | — |
| all | Gitleaks extra | loose | slack | 66 | 0 | 18 | 1.0000 | [0.9450, 1.0000] | 0.7857 | [0.6865, 0.8599] | 0.8800 | — |
| all | Gitleaks extra | loose | stripe | 70 | 0 | 3 | 1.0000 | [0.9480, 1.0000] | 0.9589 | [0.8860, 0.9859] | 0.9790 | — |
| all | Gitleaks extra | loose | telegram | 67 | 0 | 4 | 1.0000 | [0.9458, 1.0000] | 0.9437 | [0.8639, 0.9779] | 0.9710 | — |
| all | Gitleaks extra | shared-strict | aws | 72 | 0 | 4 | 1.0000 | [0.9493, 1.0000] | 0.9474 | [0.8723, 0.9793] | 0.9730 | — |
| all | Gitleaks extra | shared-strict | generic-base64 | 61 | 0 | 15 | 1.0000 | [0.9408, 1.0000] | 0.8026 | [0.6996, 0.8766] | 0.8905 | — |
| all | Gitleaks extra | shared-strict | generic-hex | 64 | 0 | 13 | 1.0000 | [0.9434, 1.0000] | 0.8312 | [0.7323, 0.8986] | 0.9078 | — |
| all | Gitleaks extra | shared-strict | github | 80 | 0 | 4 | 1.0000 | [0.9542, 1.0000] | 0.9524 | [0.8839, 0.9813] | 0.9756 | — |
| all | Gitleaks extra | shared-strict | gitlab | 66 | 0 | 3 | 1.0000 | [0.9450, 1.0000] | 0.9565 | [0.8798, 0.9851] | 0.9778 | — |
| all | Gitleaks extra | shared-strict | google | 73 | 0 | 5 | 1.0000 | [0.9500, 1.0000] | 0.9359 | [0.8586, 0.9723] | 0.9669 | — |
| all | Gitleaks extra | shared-strict | jwt | 0 | 0 | 75 | — | — | 0.0000 | [0.0000, 0.0487] | 0.0000 | — |
| all | Gitleaks extra | shared-strict | low-entropy | 3 | 0 | 62 | 1.0000 | [0.4385, 1.0000] | 0.0462 | [0.0158, 0.1271] | 0.0882 | — |
| all | Gitleaks extra | shared-strict | npm | 69 | 0 | 2 | 1.0000 | [0.9473, 1.0000] | 0.9718 | [0.9030, 0.9922] | 0.9857 | — |
| all | Gitleaks extra | shared-strict | openai | 0 | 0 | 77 | — | — | 0.0000 | [0.0000, 0.0475] | 0.0000 | — |
| all | Gitleaks extra | shared-strict | passphrase | 5 | 0 | 72 | 1.0000 | [0.5655, 1.0000] | 0.0649 | [0.0281, 0.1432] | 0.1220 | — |
| all | Gitleaks extra | shared-strict | private-key | 0 | 0 | 57 | — | — | 0.0000 | [0.0000, 0.0631] | 0.0000 | — |
| all | Gitleaks extra | shared-strict | pypi | 0 | 0 | 84 | — | — | 0.0000 | [0.0000, 0.0437] | 0.0000 | — |
| all | Gitleaks extra | shared-strict | random-password | 1 | 0 | 72 | 1.0000 | [0.2065, 1.0000] | 0.0137 | [0.0024, 0.0736] | 0.0270 | — |
| all | Gitleaks extra | shared-strict | rule:generic-api-key | 0 | 192 | 0 | 0.0000 | [0.0000, 0.0196] | — | — | 0.0000 | — |
| all | Gitleaks extra | shared-strict | sendgrid | 80 | 0 | 8 | 1.0000 | [0.9542, 1.0000] | 0.9091 | [0.8307, 0.9532] | 0.9524 | — |
| all | Gitleaks extra | shared-strict | slack | 33 | 0 | 51 | 1.0000 | [0.8957, 1.0000] | 0.3929 | [0.2953, 0.4998] | 0.5641 | — |
| all | Gitleaks extra | shared-strict | stripe | 70 | 0 | 3 | 1.0000 | [0.9480, 1.0000] | 0.9589 | [0.8860, 0.9859] | 0.9790 | — |
| all | Gitleaks extra | shared-strict | telegram | 67 | 0 | 4 | 1.0000 | [0.9458, 1.0000] | 0.9437 | [0.8639, 0.9779] | 0.9710 | — |

## Unsupported by tool

| Tool | Type |
| --- | --- |
| Gitleaks default | anthropic |
| Gitleaks default | database |
| Gitleaks extra | anthropic |
| Gitleaks extra | database |
