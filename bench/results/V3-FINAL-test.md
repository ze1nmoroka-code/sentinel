# V3-FINAL-test

Seeds 9101, 9102, 9103, 9104, 9105. 10 runs per tool.

1500 labels and 3000 designated negative lines.

Python 3.12.14 · git version 2.56.1 · Linux-6.18.57-x86_64-with-glibc2.41

Gitleaks 8.24.3 (version checked before runs).

## Whole split runtime

| Tool | Median seconds |
| --- | --- |
| Sentinel | 0.8044 |
| Gitleaks default | 1.0015 |
| Gitleaks extra | 1.0003 |

## Aggregate and per-seed totals

| scope | tool | matching | type | TP | FP | FN | Precision | P Wilson 95% | Recall | R Wilson 95% | F1 | FP per 1000 negative lines |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| all | Sentinel | strict | TOTAL | 1500 | 0 | 0 | 1.0000 | [0.9974, 1.0000] | 1.0000 | [0.9974, 1.0000] | 1.0000 | 0.00 |
| all | Sentinel | loose | TOTAL | 1500 | 0 | 0 | 1.0000 | [0.9974, 1.0000] | 1.0000 | [0.9974, 1.0000] | 1.0000 | 0.00 |
| all | Sentinel | shared-strict | TOTAL | 1351 | 0 | 0 | 1.0000 | [0.9972, 1.0000] | 1.0000 | [0.9972, 1.0000] | 1.0000 | 0.00 |
| 9101 | Sentinel | strict | TOTAL | 300 | 0 | 0 | 1.0000 | [0.9874, 1.0000] | 1.0000 | [0.9874, 1.0000] | 1.0000 | 0.00 |
| 9101 | Sentinel | loose | TOTAL | 300 | 0 | 0 | 1.0000 | [0.9874, 1.0000] | 1.0000 | [0.9874, 1.0000] | 1.0000 | 0.00 |
| 9101 | Sentinel | shared-strict | TOTAL | 276 | 0 | 0 | 1.0000 | [0.9863, 1.0000] | 1.0000 | [0.9863, 1.0000] | 1.0000 | 0.00 |
| 9102 | Sentinel | strict | TOTAL | 300 | 0 | 0 | 1.0000 | [0.9874, 1.0000] | 1.0000 | [0.9874, 1.0000] | 1.0000 | 0.00 |
| 9102 | Sentinel | loose | TOTAL | 300 | 0 | 0 | 1.0000 | [0.9874, 1.0000] | 1.0000 | [0.9874, 1.0000] | 1.0000 | 0.00 |
| 9102 | Sentinel | shared-strict | TOTAL | 266 | 0 | 0 | 1.0000 | [0.9858, 1.0000] | 1.0000 | [0.9858, 1.0000] | 1.0000 | 0.00 |
| 9103 | Sentinel | strict | TOTAL | 300 | 0 | 0 | 1.0000 | [0.9874, 1.0000] | 1.0000 | [0.9874, 1.0000] | 1.0000 | 0.00 |
| 9103 | Sentinel | loose | TOTAL | 300 | 0 | 0 | 1.0000 | [0.9874, 1.0000] | 1.0000 | [0.9874, 1.0000] | 1.0000 | 0.00 |
| 9103 | Sentinel | shared-strict | TOTAL | 260 | 0 | 0 | 1.0000 | [0.9854, 1.0000] | 1.0000 | [0.9854, 1.0000] | 1.0000 | 0.00 |
| 9104 | Sentinel | strict | TOTAL | 300 | 0 | 0 | 1.0000 | [0.9874, 1.0000] | 1.0000 | [0.9874, 1.0000] | 1.0000 | 0.00 |
| 9104 | Sentinel | loose | TOTAL | 300 | 0 | 0 | 1.0000 | [0.9874, 1.0000] | 1.0000 | [0.9874, 1.0000] | 1.0000 | 0.00 |
| 9104 | Sentinel | shared-strict | TOTAL | 278 | 0 | 0 | 1.0000 | [0.9864, 1.0000] | 1.0000 | [0.9864, 1.0000] | 1.0000 | 0.00 |
| 9105 | Sentinel | strict | TOTAL | 300 | 0 | 0 | 1.0000 | [0.9874, 1.0000] | 1.0000 | [0.9874, 1.0000] | 1.0000 | 0.00 |
| 9105 | Sentinel | loose | TOTAL | 300 | 0 | 0 | 1.0000 | [0.9874, 1.0000] | 1.0000 | [0.9874, 1.0000] | 1.0000 | 0.00 |
| 9105 | Sentinel | shared-strict | TOTAL | 271 | 0 | 0 | 1.0000 | [0.9860, 1.0000] | 1.0000 | [0.9860, 1.0000] | 1.0000 | 0.00 |
| all | Gitleaks default | strict | TOTAL | 669 | 195 | 831 | 0.7743 | [0.7453, 0.8009] | 0.4460 | [0.4210, 0.4713] | 0.5660 | 0.00 |
| all | Gitleaks default | loose | TOTAL | 858 | 6 | 642 | 0.9931 | [0.9849, 0.9968] | 0.5720 | [0.5468, 0.5968] | 0.7259 | 0.00 |
| all | Gitleaks default | shared-strict | TOTAL | 669 | 179 | 682 | 0.7889 | [0.7602, 0.8150] | 0.4952 | [0.4686, 0.5218] | 0.6085 | 0.00 |
| 9101 | Gitleaks default | strict | TOTAL | 134 | 36 | 166 | 0.7882 | [0.7208, 0.8429] | 0.4467 | [0.3914, 0.5032] | 0.5702 | 0.00 |
| 9101 | Gitleaks default | loose | TOTAL | 167 | 3 | 133 | 0.9824 | [0.9494, 0.9940] | 0.5567 | [0.5001, 0.6118] | 0.7106 | 0.00 |
| 9101 | Gitleaks default | shared-strict | TOTAL | 134 | 31 | 142 | 0.8121 | [0.7457, 0.8644] | 0.4855 | [0.4271, 0.5443] | 0.6077 | 0.00 |
| 9102 | Gitleaks default | strict | TOTAL | 133 | 38 | 167 | 0.7778 | [0.7097, 0.8336] | 0.4433 | [0.3882, 0.4999] | 0.5648 | 0.00 |
| 9102 | Gitleaks default | loose | TOTAL | 170 | 1 | 130 | 0.9942 | [0.9676, 0.9990] | 0.5667 | [0.5101, 0.6215] | 0.7219 | 0.00 |
| 9102 | Gitleaks default | shared-strict | TOTAL | 133 | 33 | 133 | 0.8012 | [0.7340, 0.8548] | 0.5000 | [0.4403, 0.5597] | 0.6157 | 0.00 |
| 9103 | Gitleaks default | strict | TOTAL | 128 | 39 | 172 | 0.7665 | [0.6968, 0.8242] | 0.4267 | [0.3720, 0.4832] | 0.5482 | 0.00 |
| 9103 | Gitleaks default | loose | TOTAL | 167 | 0 | 133 | 1.0000 | [0.9775, 1.0000] | 0.5567 | [0.5001, 0.6118] | 0.7152 | 0.00 |
| 9103 | Gitleaks default | shared-strict | TOTAL | 128 | 39 | 132 | 0.7665 | [0.6968, 0.8242] | 0.4923 | [0.4321, 0.5527] | 0.5995 | 0.00 |
| 9104 | Gitleaks default | strict | TOTAL | 140 | 39 | 160 | 0.7821 | [0.7161, 0.8363] | 0.4667 | [0.4110, 0.5232] | 0.5846 | 0.00 |
| 9104 | Gitleaks default | loose | TOTAL | 178 | 1 | 122 | 0.9944 | [0.9690, 0.9990] | 0.5933 | [0.5369, 0.6474] | 0.7432 | 0.00 |
| 9104 | Gitleaks default | shared-strict | TOTAL | 140 | 35 | 138 | 0.8000 | [0.7346, 0.8525] | 0.5036 | [0.4452, 0.5619] | 0.6181 | 0.00 |
| 9105 | Gitleaks default | strict | TOTAL | 134 | 43 | 166 | 0.7571 | [0.6889, 0.8143] | 0.4467 | [0.3914, 0.5032] | 0.5618 | 0.00 |
| 9105 | Gitleaks default | loose | TOTAL | 176 | 1 | 124 | 0.9944 | [0.9687, 0.9990] | 0.5867 | [0.5302, 0.6410] | 0.7379 | 0.00 |
| 9105 | Gitleaks default | shared-strict | TOTAL | 134 | 41 | 137 | 0.7657 | [0.6977, 0.8223] | 0.4945 | [0.4354, 0.5537] | 0.6009 | 0.00 |
| all | Gitleaks extra | strict | TOTAL | 750 | 195 | 750 | 0.7937 | [0.7667, 0.8182] | 0.5000 | [0.4747, 0.5253] | 0.6135 | 0.00 |
| all | Gitleaks extra | loose | TOTAL | 939 | 6 | 561 | 0.9937 | [0.9862, 0.9971] | 0.6260 | [0.6012, 0.6501] | 0.7681 | 0.00 |
| all | Gitleaks extra | shared-strict | TOTAL | 750 | 179 | 601 | 0.8073 | [0.7807, 0.8314] | 0.5551 | [0.5285, 0.5815] | 0.6579 | 0.00 |
| 9101 | Gitleaks extra | strict | TOTAL | 147 | 36 | 153 | 0.8033 | [0.7397, 0.8544] | 0.4900 | [0.4339, 0.5463] | 0.6087 | 0.00 |
| 9101 | Gitleaks extra | loose | TOTAL | 180 | 3 | 120 | 0.9836 | [0.9529, 0.9944] | 0.6000 | [0.5436, 0.6538] | 0.7453 | 0.00 |
| 9101 | Gitleaks extra | shared-strict | TOTAL | 147 | 31 | 129 | 0.8258 | [0.7634, 0.8745] | 0.5326 | [0.4737, 0.5906] | 0.6476 | 0.00 |
| 9102 | Gitleaks extra | strict | TOTAL | 153 | 38 | 147 | 0.8010 | [0.7387, 0.8515] | 0.5100 | [0.4537, 0.5661] | 0.6232 | 0.00 |
| 9102 | Gitleaks extra | loose | TOTAL | 190 | 1 | 110 | 0.9948 | [0.9709, 0.9991] | 0.6333 | [0.5774, 0.6859] | 0.7739 | 0.00 |
| 9102 | Gitleaks extra | shared-strict | TOTAL | 153 | 33 | 113 | 0.8226 | [0.7613, 0.8708] | 0.5752 | [0.5151, 0.6331] | 0.6770 | 0.00 |
| 9103 | Gitleaks extra | strict | TOTAL | 147 | 39 | 153 | 0.7903 | [0.7262, 0.8427] | 0.4900 | [0.4339, 0.5463] | 0.6049 | 0.00 |
| 9103 | Gitleaks extra | loose | TOTAL | 186 | 0 | 114 | 1.0000 | [0.9798, 1.0000] | 0.6200 | [0.5639, 0.6731] | 0.7654 | 0.00 |
| 9103 | Gitleaks extra | shared-strict | TOTAL | 147 | 39 | 113 | 0.7903 | [0.7262, 0.8427] | 0.5654 | [0.5046, 0.6243] | 0.6592 | 0.00 |
| 9104 | Gitleaks extra | strict | TOTAL | 152 | 39 | 148 | 0.7958 | [0.7331, 0.8469] | 0.5067 | [0.4504, 0.5628] | 0.6191 | 0.00 |
| 9104 | Gitleaks extra | loose | TOTAL | 190 | 1 | 110 | 0.9948 | [0.9709, 0.9991] | 0.6333 | [0.5774, 0.6859] | 0.7739 | 0.00 |
| 9104 | Gitleaks extra | shared-strict | TOTAL | 152 | 35 | 126 | 0.8128 | [0.7508, 0.8622] | 0.5468 | [0.4880, 0.6042] | 0.6538 | 0.00 |
| 9105 | Gitleaks extra | strict | TOTAL | 151 | 43 | 149 | 0.7784 | [0.7148, 0.8311] | 0.5033 | [0.4471, 0.5595] | 0.6113 | 0.00 |
| 9105 | Gitleaks extra | loose | TOTAL | 193 | 1 | 107 | 0.9948 | [0.9714, 0.9991] | 0.6433 | [0.5876, 0.6954] | 0.7814 | 0.00 |
| 9105 | Gitleaks extra | shared-strict | TOTAL | 151 | 41 | 120 | 0.7865 | [0.7232, 0.8385] | 0.5572 | [0.4977, 0.6151] | 0.6523 | 0.00 |

## Aggregate per type

| scope | tool | matching | type | TP | FP | FN | Precision | P Wilson 95% | Recall | R Wilson 95% | F1 | FP per 1000 negative lines |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| all | Sentinel | strict | anthropic | 79 | 0 | 0 | 1.0000 | [0.9536, 1.0000] | 1.0000 | [0.9536, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | aws | 76 | 0 | 0 | 1.0000 | [0.9519, 1.0000] | 1.0000 | [0.9519, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | database | 70 | 0 | 0 | 1.0000 | [0.9480, 1.0000] | 1.0000 | [0.9480, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | generic-base64 | 77 | 0 | 0 | 1.0000 | [0.9525, 1.0000] | 1.0000 | [0.9525, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | generic-hex | 73 | 0 | 0 | 1.0000 | [0.9500, 1.0000] | 1.0000 | [0.9500, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | github | 71 | 0 | 0 | 1.0000 | [0.9487, 1.0000] | 1.0000 | [0.9487, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | gitlab | 91 | 0 | 0 | 1.0000 | [0.9595, 1.0000] | 1.0000 | [0.9595, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | google | 64 | 0 | 0 | 1.0000 | [0.9434, 1.0000] | 1.0000 | [0.9434, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | jwt | 80 | 0 | 0 | 1.0000 | [0.9542, 1.0000] | 1.0000 | [0.9542, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | low-entropy | 78 | 0 | 0 | 1.0000 | [0.9531, 1.0000] | 1.0000 | [0.9531, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | npm | 76 | 0 | 0 | 1.0000 | [0.9519, 1.0000] | 1.0000 | [0.9519, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | openai | 70 | 0 | 0 | 1.0000 | [0.9480, 1.0000] | 1.0000 | [0.9480, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | passphrase | 79 | 0 | 0 | 1.0000 | [0.9536, 1.0000] | 1.0000 | [0.9536, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | private-key | 70 | 0 | 0 | 1.0000 | [0.9480, 1.0000] | 1.0000 | [0.9480, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | pypi | 70 | 0 | 0 | 1.0000 | [0.9480, 1.0000] | 1.0000 | [0.9480, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | random-password | 74 | 0 | 0 | 1.0000 | [0.9507, 1.0000] | 1.0000 | [0.9507, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | sendgrid | 81 | 0 | 0 | 1.0000 | [0.9547, 1.0000] | 1.0000 | [0.9547, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | slack | 72 | 0 | 0 | 1.0000 | [0.9493, 1.0000] | 1.0000 | [0.9493, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | stripe | 61 | 0 | 0 | 1.0000 | [0.9408, 1.0000] | 1.0000 | [0.9408, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | telegram | 88 | 0 | 0 | 1.0000 | [0.9582, 1.0000] | 1.0000 | [0.9582, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | anthropic | 79 | 0 | 0 | 1.0000 | [0.9536, 1.0000] | 1.0000 | [0.9536, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | aws | 76 | 0 | 0 | 1.0000 | [0.9519, 1.0000] | 1.0000 | [0.9519, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | database | 70 | 0 | 0 | 1.0000 | [0.9480, 1.0000] | 1.0000 | [0.9480, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | generic-base64 | 77 | 0 | 0 | 1.0000 | [0.9525, 1.0000] | 1.0000 | [0.9525, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | generic-hex | 73 | 0 | 0 | 1.0000 | [0.9500, 1.0000] | 1.0000 | [0.9500, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | github | 71 | 0 | 0 | 1.0000 | [0.9487, 1.0000] | 1.0000 | [0.9487, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | gitlab | 91 | 0 | 0 | 1.0000 | [0.9595, 1.0000] | 1.0000 | [0.9595, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | google | 64 | 0 | 0 | 1.0000 | [0.9434, 1.0000] | 1.0000 | [0.9434, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | jwt | 80 | 0 | 0 | 1.0000 | [0.9542, 1.0000] | 1.0000 | [0.9542, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | low-entropy | 78 | 0 | 0 | 1.0000 | [0.9531, 1.0000] | 1.0000 | [0.9531, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | npm | 76 | 0 | 0 | 1.0000 | [0.9519, 1.0000] | 1.0000 | [0.9519, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | openai | 70 | 0 | 0 | 1.0000 | [0.9480, 1.0000] | 1.0000 | [0.9480, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | passphrase | 79 | 0 | 0 | 1.0000 | [0.9536, 1.0000] | 1.0000 | [0.9536, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | private-key | 70 | 0 | 0 | 1.0000 | [0.9480, 1.0000] | 1.0000 | [0.9480, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | pypi | 70 | 0 | 0 | 1.0000 | [0.9480, 1.0000] | 1.0000 | [0.9480, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | random-password | 74 | 0 | 0 | 1.0000 | [0.9507, 1.0000] | 1.0000 | [0.9507, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | sendgrid | 81 | 0 | 0 | 1.0000 | [0.9547, 1.0000] | 1.0000 | [0.9547, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | slack | 72 | 0 | 0 | 1.0000 | [0.9493, 1.0000] | 1.0000 | [0.9493, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | stripe | 61 | 0 | 0 | 1.0000 | [0.9408, 1.0000] | 1.0000 | [0.9408, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | telegram | 88 | 0 | 0 | 1.0000 | [0.9582, 1.0000] | 1.0000 | [0.9582, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | aws | 76 | 0 | 0 | 1.0000 | [0.9519, 1.0000] | 1.0000 | [0.9519, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | generic-base64 | 77 | 0 | 0 | 1.0000 | [0.9525, 1.0000] | 1.0000 | [0.9525, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | generic-hex | 73 | 0 | 0 | 1.0000 | [0.9500, 1.0000] | 1.0000 | [0.9500, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | github | 71 | 0 | 0 | 1.0000 | [0.9487, 1.0000] | 1.0000 | [0.9487, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | gitlab | 91 | 0 | 0 | 1.0000 | [0.9595, 1.0000] | 1.0000 | [0.9595, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | google | 64 | 0 | 0 | 1.0000 | [0.9434, 1.0000] | 1.0000 | [0.9434, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | jwt | 80 | 0 | 0 | 1.0000 | [0.9542, 1.0000] | 1.0000 | [0.9542, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | low-entropy | 78 | 0 | 0 | 1.0000 | [0.9531, 1.0000] | 1.0000 | [0.9531, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | npm | 76 | 0 | 0 | 1.0000 | [0.9519, 1.0000] | 1.0000 | [0.9519, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | openai | 70 | 0 | 0 | 1.0000 | [0.9480, 1.0000] | 1.0000 | [0.9480, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | passphrase | 79 | 0 | 0 | 1.0000 | [0.9536, 1.0000] | 1.0000 | [0.9536, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | private-key | 70 | 0 | 0 | 1.0000 | [0.9480, 1.0000] | 1.0000 | [0.9480, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | pypi | 70 | 0 | 0 | 1.0000 | [0.9480, 1.0000] | 1.0000 | [0.9480, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | random-password | 74 | 0 | 0 | 1.0000 | [0.9507, 1.0000] | 1.0000 | [0.9507, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | sendgrid | 81 | 0 | 0 | 1.0000 | [0.9547, 1.0000] | 1.0000 | [0.9547, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | slack | 72 | 0 | 0 | 1.0000 | [0.9493, 1.0000] | 1.0000 | [0.9493, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | stripe | 61 | 0 | 0 | 1.0000 | [0.9408, 1.0000] | 1.0000 | [0.9408, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | telegram | 88 | 0 | 0 | 1.0000 | [0.9582, 1.0000] | 1.0000 | [0.9582, 1.0000] | 1.0000 | — |
| all | Gitleaks default | strict | anthropic | 0 | 0 | 79 | — | — | 0.0000 | [0.0000, 0.0464] | 0.0000 | — |
| all | Gitleaks default | strict | aws | 71 | 0 | 5 | 1.0000 | [0.9487, 1.0000] | 0.9342 | [0.8551, 0.9716] | 0.9660 | — |
| all | Gitleaks default | strict | database | 0 | 0 | 70 | — | — | 0.0000 | [0.0000, 0.0520] | 0.0000 | — |
| all | Gitleaks default | strict | generic-base64 | 60 | 0 | 17 | 1.0000 | [0.9398, 1.0000] | 0.7792 | [0.6746, 0.8573] | 0.8759 | — |
| all | Gitleaks default | strict | generic-hex | 58 | 0 | 15 | 1.0000 | [0.9379, 1.0000] | 0.7945 | [0.6883, 0.8713] | 0.8855 | — |
| all | Gitleaks default | strict | github | 69 | 0 | 2 | 1.0000 | [0.9473, 1.0000] | 0.9718 | [0.9030, 0.9922] | 0.9857 | — |
| all | Gitleaks default | strict | gitlab | 84 | 0 | 7 | 1.0000 | [0.9563, 1.0000] | 0.9231 | [0.8496, 0.9622] | 0.9600 | — |
| all | Gitleaks default | strict | google | 61 | 0 | 3 | 1.0000 | [0.9408, 1.0000] | 0.9531 | [0.8710, 0.9839] | 0.9760 | — |
| all | Gitleaks default | strict | jwt | 0 | 0 | 80 | — | — | 0.0000 | [0.0000, 0.0458] | 0.0000 | — |
| all | Gitleaks default | strict | low-entropy | 5 | 0 | 73 | 1.0000 | [0.5655, 1.0000] | 0.0641 | [0.0277, 0.1414] | 0.1205 | — |
| all | Gitleaks default | strict | npm | 72 | 0 | 4 | 1.0000 | [0.9493, 1.0000] | 0.9474 | [0.8723, 0.9793] | 0.9730 | — |
| all | Gitleaks default | strict | openai | 0 | 0 | 70 | — | — | 0.0000 | [0.0000, 0.0520] | 0.0000 | — |
| all | Gitleaks default | strict | passphrase | 1 | 0 | 78 | 1.0000 | [0.2065, 1.0000] | 0.0127 | [0.0022, 0.0683] | 0.0250 | — |
| all | Gitleaks default | strict | private-key | 0 | 0 | 70 | — | — | 0.0000 | [0.0000, 0.0520] | 0.0000 | — |
| all | Gitleaks default | strict | pypi | 0 | 0 | 70 | — | — | 0.0000 | [0.0000, 0.0520] | 0.0000 | — |
| all | Gitleaks default | strict | random-password | 2 | 0 | 72 | 1.0000 | [0.3424, 1.0000] | 0.0270 | [0.0074, 0.0933] | 0.0526 | — |
| all | Gitleaks default | strict | rule:generic-api-key | 0 | 179 | 0 | 0.0000 | [0.0000, 0.0210] | — | — | 0.0000 | — |
| all | Gitleaks default | strict | rule:hashicorp-tf-password | 0 | 16 | 0 | 0.0000 | [0.0000, 0.1936] | — | — | 0.0000 | — |
| all | Gitleaks default | strict | sendgrid | 78 | 0 | 3 | 1.0000 | [0.9531, 1.0000] | 0.9630 | [0.8967, 0.9873] | 0.9811 | — |
| all | Gitleaks default | strict | slack | 49 | 0 | 23 | 1.0000 | [0.9273, 1.0000] | 0.6806 | [0.5661, 0.7767] | 0.8099 | — |
| all | Gitleaks default | strict | stripe | 59 | 0 | 2 | 1.0000 | [0.9389, 1.0000] | 0.9672 | [0.8881, 0.9910] | 0.9833 | — |
| all | Gitleaks default | strict | telegram | 0 | 0 | 88 | — | — | 0.0000 | [0.0000, 0.0418] | 0.0000 | — |
| all | Gitleaks default | loose | anthropic | 0 | 0 | 79 | — | — | 0.0000 | [0.0000, 0.0464] | 0.0000 | — |
| all | Gitleaks default | loose | aws | 71 | 0 | 5 | 1.0000 | [0.9487, 1.0000] | 0.9342 | [0.8551, 0.9716] | 0.9660 | — |
| all | Gitleaks default | loose | database | 1 | 0 | 69 | 1.0000 | [0.2065, 1.0000] | 0.0143 | [0.0025, 0.0766] | 0.0282 | — |
| all | Gitleaks default | loose | generic-base64 | 60 | 0 | 17 | 1.0000 | [0.9398, 1.0000] | 0.7792 | [0.6746, 0.8573] | 0.8759 | — |
| all | Gitleaks default | loose | generic-hex | 58 | 0 | 15 | 1.0000 | [0.9379, 1.0000] | 0.7945 | [0.6883, 0.8713] | 0.8855 | — |
| all | Gitleaks default | loose | github | 69 | 0 | 2 | 1.0000 | [0.9473, 1.0000] | 0.9718 | [0.9030, 0.9922] | 0.9857 | — |
| all | Gitleaks default | loose | gitlab | 84 | 0 | 7 | 1.0000 | [0.9563, 1.0000] | 0.9231 | [0.8496, 0.9622] | 0.9600 | — |
| all | Gitleaks default | loose | google | 61 | 0 | 3 | 1.0000 | [0.9408, 1.0000] | 0.9531 | [0.8710, 0.9839] | 0.9760 | — |
| all | Gitleaks default | loose | jwt | 54 | 0 | 26 | 1.0000 | [0.9336, 1.0000] | 0.6750 | [0.5664, 0.7676] | 0.8060 | — |
| all | Gitleaks default | loose | low-entropy | 8 | 0 | 70 | 1.0000 | [0.6756, 1.0000] | 0.1026 | [0.0529, 0.1895] | 0.1860 | — |
| all | Gitleaks default | loose | npm | 72 | 0 | 4 | 1.0000 | [0.9493, 1.0000] | 0.9474 | [0.8723, 0.9793] | 0.9730 | — |
| all | Gitleaks default | loose | openai | 50 | 0 | 20 | 1.0000 | [0.9287, 1.0000] | 0.7143 | [0.5995, 0.8068] | 0.8333 | — |
| all | Gitleaks default | loose | passphrase | 8 | 0 | 71 | 1.0000 | [0.6756, 1.0000] | 0.1013 | [0.0522, 0.1873] | 0.1839 | — |
| all | Gitleaks default | loose | private-key | 0 | 0 | 70 | — | — | 0.0000 | [0.0000, 0.0520] | 0.0000 | — |
| all | Gitleaks default | loose | pypi | 55 | 0 | 15 | 1.0000 | [0.9347, 1.0000] | 0.7857 | [0.6761, 0.8656] | 0.8800 | — |
| all | Gitleaks default | loose | random-password | 2 | 0 | 72 | 1.0000 | [0.3424, 1.0000] | 0.0270 | [0.0074, 0.0933] | 0.0526 | — |
| all | Gitleaks default | loose | rule:hashicorp-tf-password | 0 | 6 | 0 | 0.0000 | [0.0000, 0.3903] | — | — | 0.0000 | — |
| all | Gitleaks default | loose | sendgrid | 78 | 0 | 3 | 1.0000 | [0.9531, 1.0000] | 0.9630 | [0.8967, 0.9873] | 0.9811 | — |
| all | Gitleaks default | loose | slack | 67 | 0 | 5 | 1.0000 | [0.9458, 1.0000] | 0.9306 | [0.8475, 0.9700] | 0.9640 | — |
| all | Gitleaks default | loose | stripe | 59 | 0 | 2 | 1.0000 | [0.9389, 1.0000] | 0.9672 | [0.8881, 0.9910] | 0.9833 | — |
| all | Gitleaks default | loose | telegram | 1 | 0 | 87 | 1.0000 | [0.2065, 1.0000] | 0.0114 | [0.0020, 0.0616] | 0.0225 | — |
| all | Gitleaks default | shared-strict | aws | 71 | 0 | 5 | 1.0000 | [0.9487, 1.0000] | 0.9342 | [0.8551, 0.9716] | 0.9660 | — |
| all | Gitleaks default | shared-strict | generic-base64 | 60 | 0 | 17 | 1.0000 | [0.9398, 1.0000] | 0.7792 | [0.6746, 0.8573] | 0.8759 | — |
| all | Gitleaks default | shared-strict | generic-hex | 58 | 0 | 15 | 1.0000 | [0.9379, 1.0000] | 0.7945 | [0.6883, 0.8713] | 0.8855 | — |
| all | Gitleaks default | shared-strict | github | 69 | 0 | 2 | 1.0000 | [0.9473, 1.0000] | 0.9718 | [0.9030, 0.9922] | 0.9857 | — |
| all | Gitleaks default | shared-strict | gitlab | 84 | 0 | 7 | 1.0000 | [0.9563, 1.0000] | 0.9231 | [0.8496, 0.9622] | 0.9600 | — |
| all | Gitleaks default | shared-strict | google | 61 | 0 | 3 | 1.0000 | [0.9408, 1.0000] | 0.9531 | [0.8710, 0.9839] | 0.9760 | — |
| all | Gitleaks default | shared-strict | jwt | 0 | 0 | 80 | — | — | 0.0000 | [0.0000, 0.0458] | 0.0000 | — |
| all | Gitleaks default | shared-strict | low-entropy | 5 | 0 | 73 | 1.0000 | [0.5655, 1.0000] | 0.0641 | [0.0277, 0.1414] | 0.1205 | — |
| all | Gitleaks default | shared-strict | npm | 72 | 0 | 4 | 1.0000 | [0.9493, 1.0000] | 0.9474 | [0.8723, 0.9793] | 0.9730 | — |
| all | Gitleaks default | shared-strict | openai | 0 | 0 | 70 | — | — | 0.0000 | [0.0000, 0.0520] | 0.0000 | — |
| all | Gitleaks default | shared-strict | passphrase | 1 | 0 | 78 | 1.0000 | [0.2065, 1.0000] | 0.0127 | [0.0022, 0.0683] | 0.0250 | — |
| all | Gitleaks default | shared-strict | private-key | 0 | 0 | 70 | — | — | 0.0000 | [0.0000, 0.0520] | 0.0000 | — |
| all | Gitleaks default | shared-strict | pypi | 0 | 0 | 70 | — | — | 0.0000 | [0.0000, 0.0520] | 0.0000 | — |
| all | Gitleaks default | shared-strict | random-password | 2 | 0 | 72 | 1.0000 | [0.3424, 1.0000] | 0.0270 | [0.0074, 0.0933] | 0.0526 | — |
| all | Gitleaks default | shared-strict | rule:generic-api-key | 0 | 179 | 0 | 0.0000 | [0.0000, 0.0210] | — | — | 0.0000 | — |
| all | Gitleaks default | shared-strict | sendgrid | 78 | 0 | 3 | 1.0000 | [0.9531, 1.0000] | 0.9630 | [0.8967, 0.9873] | 0.9811 | — |
| all | Gitleaks default | shared-strict | slack | 49 | 0 | 23 | 1.0000 | [0.9273, 1.0000] | 0.6806 | [0.5661, 0.7767] | 0.8099 | — |
| all | Gitleaks default | shared-strict | stripe | 59 | 0 | 2 | 1.0000 | [0.9389, 1.0000] | 0.9672 | [0.8881, 0.9910] | 0.9833 | — |
| all | Gitleaks default | shared-strict | telegram | 0 | 0 | 88 | — | — | 0.0000 | [0.0000, 0.0418] | 0.0000 | — |
| all | Gitleaks extra | strict | anthropic | 0 | 0 | 79 | — | — | 0.0000 | [0.0000, 0.0464] | 0.0000 | — |
| all | Gitleaks extra | strict | aws | 71 | 0 | 5 | 1.0000 | [0.9487, 1.0000] | 0.9342 | [0.8551, 0.9716] | 0.9660 | — |
| all | Gitleaks extra | strict | database | 0 | 0 | 70 | — | — | 0.0000 | [0.0000, 0.0520] | 0.0000 | — |
| all | Gitleaks extra | strict | generic-base64 | 60 | 0 | 17 | 1.0000 | [0.9398, 1.0000] | 0.7792 | [0.6746, 0.8573] | 0.8759 | — |
| all | Gitleaks extra | strict | generic-hex | 61 | 0 | 12 | 1.0000 | [0.9408, 1.0000] | 0.8356 | [0.7343, 0.9034] | 0.9104 | — |
| all | Gitleaks extra | strict | github | 69 | 0 | 2 | 1.0000 | [0.9473, 1.0000] | 0.9718 | [0.9030, 0.9922] | 0.9857 | — |
| all | Gitleaks extra | strict | gitlab | 84 | 0 | 7 | 1.0000 | [0.9563, 1.0000] | 0.9231 | [0.8496, 0.9622] | 0.9600 | — |
| all | Gitleaks extra | strict | google | 61 | 0 | 3 | 1.0000 | [0.9408, 1.0000] | 0.9531 | [0.8710, 0.9839] | 0.9760 | — |
| all | Gitleaks extra | strict | jwt | 0 | 0 | 80 | — | — | 0.0000 | [0.0000, 0.0458] | 0.0000 | — |
| all | Gitleaks extra | strict | low-entropy | 5 | 0 | 73 | 1.0000 | [0.5655, 1.0000] | 0.0641 | [0.0277, 0.1414] | 0.1205 | — |
| all | Gitleaks extra | strict | npm | 72 | 0 | 4 | 1.0000 | [0.9493, 1.0000] | 0.9474 | [0.8723, 0.9793] | 0.9730 | — |
| all | Gitleaks extra | strict | openai | 0 | 0 | 70 | — | — | 0.0000 | [0.0000, 0.0520] | 0.0000 | — |
| all | Gitleaks extra | strict | passphrase | 1 | 0 | 78 | 1.0000 | [0.2065, 1.0000] | 0.0127 | [0.0022, 0.0683] | 0.0250 | — |
| all | Gitleaks extra | strict | private-key | 0 | 0 | 70 | — | — | 0.0000 | [0.0000, 0.0520] | 0.0000 | — |
| all | Gitleaks extra | strict | pypi | 0 | 0 | 70 | — | — | 0.0000 | [0.0000, 0.0520] | 0.0000 | — |
| all | Gitleaks extra | strict | random-password | 2 | 0 | 72 | 1.0000 | [0.3424, 1.0000] | 0.0270 | [0.0074, 0.0933] | 0.0526 | — |
| all | Gitleaks extra | strict | rule:generic-api-key | 0 | 179 | 0 | 0.0000 | [0.0000, 0.0210] | — | — | 0.0000 | — |
| all | Gitleaks extra | strict | rule:hashicorp-tf-password | 0 | 16 | 0 | 0.0000 | [0.0000, 0.1936] | — | — | 0.0000 | — |
| all | Gitleaks extra | strict | sendgrid | 78 | 0 | 3 | 1.0000 | [0.9531, 1.0000] | 0.9630 | [0.8967, 0.9873] | 0.9811 | — |
| all | Gitleaks extra | strict | slack | 49 | 0 | 23 | 1.0000 | [0.9273, 1.0000] | 0.6806 | [0.5661, 0.7767] | 0.8099 | — |
| all | Gitleaks extra | strict | stripe | 59 | 0 | 2 | 1.0000 | [0.9389, 1.0000] | 0.9672 | [0.8881, 0.9910] | 0.9833 | — |
| all | Gitleaks extra | strict | telegram | 78 | 0 | 10 | 1.0000 | [0.9531, 1.0000] | 0.8864 | [0.8033, 0.9371] | 0.9398 | — |
| all | Gitleaks extra | loose | anthropic | 0 | 0 | 79 | — | — | 0.0000 | [0.0000, 0.0464] | 0.0000 | — |
| all | Gitleaks extra | loose | aws | 71 | 0 | 5 | 1.0000 | [0.9487, 1.0000] | 0.9342 | [0.8551, 0.9716] | 0.9660 | — |
| all | Gitleaks extra | loose | database | 1 | 0 | 69 | 1.0000 | [0.2065, 1.0000] | 0.0143 | [0.0025, 0.0766] | 0.0282 | — |
| all | Gitleaks extra | loose | generic-base64 | 60 | 0 | 17 | 1.0000 | [0.9398, 1.0000] | 0.7792 | [0.6746, 0.8573] | 0.8759 | — |
| all | Gitleaks extra | loose | generic-hex | 61 | 0 | 12 | 1.0000 | [0.9408, 1.0000] | 0.8356 | [0.7343, 0.9034] | 0.9104 | — |
| all | Gitleaks extra | loose | github | 69 | 0 | 2 | 1.0000 | [0.9473, 1.0000] | 0.9718 | [0.9030, 0.9922] | 0.9857 | — |
| all | Gitleaks extra | loose | gitlab | 84 | 0 | 7 | 1.0000 | [0.9563, 1.0000] | 0.9231 | [0.8496, 0.9622] | 0.9600 | — |
| all | Gitleaks extra | loose | google | 61 | 0 | 3 | 1.0000 | [0.9408, 1.0000] | 0.9531 | [0.8710, 0.9839] | 0.9760 | — |
| all | Gitleaks extra | loose | jwt | 55 | 0 | 25 | 1.0000 | [0.9347, 1.0000] | 0.6875 | [0.5793, 0.7785] | 0.8148 | — |
| all | Gitleaks extra | loose | low-entropy | 8 | 0 | 70 | 1.0000 | [0.6756, 1.0000] | 0.1026 | [0.0529, 0.1895] | 0.1860 | — |
| all | Gitleaks extra | loose | npm | 72 | 0 | 4 | 1.0000 | [0.9493, 1.0000] | 0.9474 | [0.8723, 0.9793] | 0.9730 | — |
| all | Gitleaks extra | loose | openai | 50 | 0 | 20 | 1.0000 | [0.9287, 1.0000] | 0.7143 | [0.5995, 0.8068] | 0.8333 | — |
| all | Gitleaks extra | loose | passphrase | 8 | 0 | 71 | 1.0000 | [0.6756, 1.0000] | 0.1013 | [0.0522, 0.1873] | 0.1839 | — |
| all | Gitleaks extra | loose | private-key | 0 | 0 | 70 | — | — | 0.0000 | [0.0000, 0.0520] | 0.0000 | — |
| all | Gitleaks extra | loose | pypi | 55 | 0 | 15 | 1.0000 | [0.9347, 1.0000] | 0.7857 | [0.6761, 0.8656] | 0.8800 | — |
| all | Gitleaks extra | loose | random-password | 2 | 0 | 72 | 1.0000 | [0.3424, 1.0000] | 0.0270 | [0.0074, 0.0933] | 0.0526 | — |
| all | Gitleaks extra | loose | rule:hashicorp-tf-password | 0 | 6 | 0 | 0.0000 | [0.0000, 0.3903] | — | — | 0.0000 | — |
| all | Gitleaks extra | loose | sendgrid | 78 | 0 | 3 | 1.0000 | [0.9531, 1.0000] | 0.9630 | [0.8967, 0.9873] | 0.9811 | — |
| all | Gitleaks extra | loose | slack | 67 | 0 | 5 | 1.0000 | [0.9458, 1.0000] | 0.9306 | [0.8475, 0.9700] | 0.9640 | — |
| all | Gitleaks extra | loose | stripe | 59 | 0 | 2 | 1.0000 | [0.9389, 1.0000] | 0.9672 | [0.8881, 0.9910] | 0.9833 | — |
| all | Gitleaks extra | loose | telegram | 78 | 0 | 10 | 1.0000 | [0.9531, 1.0000] | 0.8864 | [0.8033, 0.9371] | 0.9398 | — |
| all | Gitleaks extra | shared-strict | aws | 71 | 0 | 5 | 1.0000 | [0.9487, 1.0000] | 0.9342 | [0.8551, 0.9716] | 0.9660 | — |
| all | Gitleaks extra | shared-strict | generic-base64 | 60 | 0 | 17 | 1.0000 | [0.9398, 1.0000] | 0.7792 | [0.6746, 0.8573] | 0.8759 | — |
| all | Gitleaks extra | shared-strict | generic-hex | 61 | 0 | 12 | 1.0000 | [0.9408, 1.0000] | 0.8356 | [0.7343, 0.9034] | 0.9104 | — |
| all | Gitleaks extra | shared-strict | github | 69 | 0 | 2 | 1.0000 | [0.9473, 1.0000] | 0.9718 | [0.9030, 0.9922] | 0.9857 | — |
| all | Gitleaks extra | shared-strict | gitlab | 84 | 0 | 7 | 1.0000 | [0.9563, 1.0000] | 0.9231 | [0.8496, 0.9622] | 0.9600 | — |
| all | Gitleaks extra | shared-strict | google | 61 | 0 | 3 | 1.0000 | [0.9408, 1.0000] | 0.9531 | [0.8710, 0.9839] | 0.9760 | — |
| all | Gitleaks extra | shared-strict | jwt | 0 | 0 | 80 | — | — | 0.0000 | [0.0000, 0.0458] | 0.0000 | — |
| all | Gitleaks extra | shared-strict | low-entropy | 5 | 0 | 73 | 1.0000 | [0.5655, 1.0000] | 0.0641 | [0.0277, 0.1414] | 0.1205 | — |
| all | Gitleaks extra | shared-strict | npm | 72 | 0 | 4 | 1.0000 | [0.9493, 1.0000] | 0.9474 | [0.8723, 0.9793] | 0.9730 | — |
| all | Gitleaks extra | shared-strict | openai | 0 | 0 | 70 | — | — | 0.0000 | [0.0000, 0.0520] | 0.0000 | — |
| all | Gitleaks extra | shared-strict | passphrase | 1 | 0 | 78 | 1.0000 | [0.2065, 1.0000] | 0.0127 | [0.0022, 0.0683] | 0.0250 | — |
| all | Gitleaks extra | shared-strict | private-key | 0 | 0 | 70 | — | — | 0.0000 | [0.0000, 0.0520] | 0.0000 | — |
| all | Gitleaks extra | shared-strict | pypi | 0 | 0 | 70 | — | — | 0.0000 | [0.0000, 0.0520] | 0.0000 | — |
| all | Gitleaks extra | shared-strict | random-password | 2 | 0 | 72 | 1.0000 | [0.3424, 1.0000] | 0.0270 | [0.0074, 0.0933] | 0.0526 | — |
| all | Gitleaks extra | shared-strict | rule:generic-api-key | 0 | 179 | 0 | 0.0000 | [0.0000, 0.0210] | — | — | 0.0000 | — |
| all | Gitleaks extra | shared-strict | sendgrid | 78 | 0 | 3 | 1.0000 | [0.9531, 1.0000] | 0.9630 | [0.8967, 0.9873] | 0.9811 | — |
| all | Gitleaks extra | shared-strict | slack | 49 | 0 | 23 | 1.0000 | [0.9273, 1.0000] | 0.6806 | [0.5661, 0.7767] | 0.8099 | — |
| all | Gitleaks extra | shared-strict | stripe | 59 | 0 | 2 | 1.0000 | [0.9389, 1.0000] | 0.9672 | [0.8881, 0.9910] | 0.9833 | — |
| all | Gitleaks extra | shared-strict | telegram | 78 | 0 | 10 | 1.0000 | [0.9531, 1.0000] | 0.8864 | [0.8033, 0.9371] | 0.9398 | — |

## Unsupported by tool

| Tool | Type |
| --- | --- |
| Gitleaks default | anthropic |
| Gitleaks default | database |
| Gitleaks extra | anthropic |
| Gitleaks extra | database |
