# BASELINE-dev

Seeds 1001, 1002, 1003, 1004, 1005. 10 runs per tool.

Python 3.12.14 · git version 2.56.1 · Linux-6.18.57-x86_64-with-glibc2.41

Gitleaks 8.24.3 (version checked before runs).

## Whole split runtime

| Tool | Median seconds |
| --- | --- |
| Sentinel | 0.7870 |
| Gitleaks default | 1.2613 |

## Aggregate and per-seed totals

| scope | tool | matching | type | TP | FP | FN | Precision | P Wilson 95% | Recall | R Wilson 95% | F1 | FP per 1000 negative lines |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| all | Sentinel | strict | TOTAL | 917 | 258 | 583 | 0.7804 | [0.7559, 0.8032] | 0.6113 | [0.5864, 0.6357] | 0.6856 | 0.00 |
| all | Sentinel | loose | TOTAL | 1175 | 0 | 325 | 1.0000 | [0.9967, 1.0000] | 0.7833 | [0.7618, 0.8034] | 0.8785 | 0.00 |
| all | Sentinel | shared-strict | TOTAL | 700 | 26 | 250 | 0.9642 | [0.9480, 0.9754] | 0.7368 | [0.7079, 0.7638] | 0.8353 | 0.00 |
| 1001 | Sentinel | strict | TOTAL | 178 | 62 | 122 | 0.7417 | [0.6828, 0.7929] | 0.5933 | [0.5369, 0.6474] | 0.6593 | 0.00 |
| 1001 | Sentinel | loose | TOTAL | 240 | 0 | 60 | 1.0000 | [0.9842, 1.0000] | 0.8000 | [0.7511, 0.8413] | 0.8889 | 0.00 |
| 1001 | Sentinel | shared-strict | TOTAL | 133 | 6 | 47 | 0.9568 | [0.9090, 0.9801] | 0.7389 | [0.6702, 0.7976] | 0.8339 | 0.00 |
| 1002 | Sentinel | strict | TOTAL | 185 | 51 | 115 | 0.7839 | [0.7271, 0.8316] | 0.6167 | [0.5605, 0.6699] | 0.6903 | 0.00 |
| 1002 | Sentinel | loose | TOTAL | 236 | 0 | 64 | 1.0000 | [0.9840, 1.0000] | 0.7867 | [0.7368, 0.8292] | 0.8806 | 0.00 |
| 1002 | Sentinel | shared-strict | TOTAL | 144 | 9 | 48 | 0.9412 | [0.8920, 0.9687] | 0.7500 | [0.6843, 0.8059] | 0.8348 | 0.00 |
| 1003 | Sentinel | strict | TOTAL | 188 | 45 | 112 | 0.8069 | [0.7514, 0.8524] | 0.6267 | [0.5707, 0.6795] | 0.7054 | 0.00 |
| 1003 | Sentinel | loose | TOTAL | 233 | 0 | 67 | 1.0000 | [0.9838, 1.0000] | 0.7767 | [0.7262, 0.8201] | 0.8743 | 0.00 |
| 1003 | Sentinel | shared-strict | TOTAL | 141 | 1 | 54 | 0.9930 | [0.9612, 0.9988] | 0.7231 | [0.6564, 0.7811] | 0.8368 | 0.00 |
| 1004 | Sentinel | strict | TOTAL | 187 | 41 | 113 | 0.8202 | [0.7652, 0.8646] | 0.6233 | [0.5673, 0.6763] | 0.7083 | 0.00 |
| 1004 | Sentinel | loose | TOTAL | 228 | 0 | 72 | 1.0000 | [0.9834, 1.0000] | 0.7600 | [0.7086, 0.8048] | 0.8636 | 0.00 |
| 1004 | Sentinel | shared-strict | TOTAL | 147 | 4 | 54 | 0.9735 | [0.9339, 0.9897] | 0.7313 | [0.6661, 0.7879] | 0.8352 | 0.00 |
| 1005 | Sentinel | strict | TOTAL | 179 | 59 | 121 | 0.7521 | [0.6935, 0.8027] | 0.5967 | [0.5403, 0.6506] | 0.6654 | 0.00 |
| 1005 | Sentinel | loose | TOTAL | 238 | 0 | 62 | 1.0000 | [0.9841, 1.0000] | 0.7933 | [0.7439, 0.8353] | 0.8848 | 0.00 |
| 1005 | Sentinel | shared-strict | TOTAL | 135 | 6 | 47 | 0.9574 | [0.9103, 0.9804] | 0.7418 | [0.6736, 0.7999] | 0.8359 | 0.00 |
| all | Gitleaks default | strict | TOTAL | 570 | 273 | 930 | 0.6762 | [0.6438, 0.7069] | 0.3800 | [0.3558, 0.4048] | 0.4866 | 0.00 |
| all | Gitleaks default | loose | TOTAL | 839 | 4 | 661 | 0.9953 | [0.9879, 0.9982] | 0.5593 | [0.5341, 0.5843] | 0.7162 | 0.00 |
| all | Gitleaks default | shared-strict | TOTAL | 374 | 108 | 576 | 0.7759 | [0.7366, 0.8109] | 0.3937 | [0.3631, 0.4251] | 0.5223 | 0.00 |
| 1001 | Gitleaks default | strict | TOTAL | 114 | 58 | 186 | 0.6628 | [0.5893, 0.7292] | 0.3800 | [0.3269, 0.4361] | 0.4831 | 0.00 |
| 1001 | Gitleaks default | loose | TOTAL | 172 | 0 | 128 | 1.0000 | [0.9782, 1.0000] | 0.5733 | [0.5168, 0.6280] | 0.7288 | 0.00 |
| 1001 | Gitleaks default | shared-strict | TOTAL | 69 | 23 | 111 | 0.7500 | [0.6527, 0.8272] | 0.3833 | [0.3154, 0.4561] | 0.5074 | 0.00 |
| 1002 | Gitleaks default | strict | TOTAL | 111 | 56 | 189 | 0.6647 | [0.5901, 0.7319] | 0.3700 | [0.3173, 0.4260] | 0.4754 | 0.00 |
| 1002 | Gitleaks default | loose | TOTAL | 165 | 2 | 135 | 0.9880 | [0.9574, 0.9967] | 0.5500 | [0.4934, 0.6053] | 0.7066 | 0.00 |
| 1002 | Gitleaks default | shared-strict | TOTAL | 66 | 26 | 126 | 0.7174 | [0.6181, 0.7992] | 0.3438 | [0.2802, 0.4134] | 0.4648 | 0.00 |
| 1003 | Gitleaks default | strict | TOTAL | 103 | 53 | 197 | 0.6603 | [0.5829, 0.7299] | 0.3433 | [0.2919, 0.3987] | 0.4518 | 0.00 |
| 1003 | Gitleaks default | loose | TOTAL | 155 | 1 | 145 | 0.9936 | [0.9646, 0.9989] | 0.5167 | [0.4603, 0.5726] | 0.6798 | 0.00 |
| 1003 | Gitleaks default | shared-strict | TOTAL | 67 | 23 | 128 | 0.7444 | [0.6456, 0.8233] | 0.3436 | [0.2805, 0.4127] | 0.4702 | 0.00 |
| 1004 | Gitleaks default | strict | TOTAL | 122 | 46 | 178 | 0.7262 | [0.6543, 0.7880] | 0.4067 | [0.3526, 0.4631] | 0.5214 | 0.00 |
| 1004 | Gitleaks default | loose | TOTAL | 167 | 1 | 133 | 0.9940 | [0.9671, 0.9989] | 0.5567 | [0.5001, 0.6118] | 0.7137 | 0.00 |
| 1004 | Gitleaks default | shared-strict | TOTAL | 89 | 17 | 112 | 0.8396 | [0.7581, 0.8974] | 0.4428 | [0.3758, 0.5119] | 0.5798 | 0.00 |
| 1005 | Gitleaks default | strict | TOTAL | 120 | 60 | 180 | 0.6667 | [0.5950, 0.7314] | 0.4000 | [0.3462, 0.4564] | 0.5000 | 0.00 |
| 1005 | Gitleaks default | loose | TOTAL | 180 | 0 | 120 | 1.0000 | [0.9791, 1.0000] | 0.6000 | [0.5436, 0.6538] | 0.7500 | 0.00 |
| 1005 | Gitleaks default | shared-strict | TOTAL | 83 | 19 | 99 | 0.8137 | [0.7273, 0.8774] | 0.4560 | [0.3853, 0.5286] | 0.5845 | 0.00 |

## Aggregate per type

| scope | tool | matching | type | TP | FP | FN | Precision | P Wilson 95% | Recall | R Wilson 95% | F1 | FP per 1000 negative lines |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| all | Sentinel | strict | anthropic | 73 | 0 | 0 | 1.0000 | [0.9500, 1.0000] | 1.0000 | [0.9500, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | aws | 61 | 0 | 0 | 1.0000 | [0.9408, 1.0000] | 1.0000 | [0.9408, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | database | 71 | 0 | 0 | 1.0000 | [0.9487, 1.0000] | 1.0000 | [0.9487, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | generic-base64 | 66 | 0 | 5 | 1.0000 | [0.9450, 1.0000] | 0.9296 | [0.8455, 0.9695] | 0.9635 | — |
| all | Sentinel | strict | generic-hex | 2 | 0 | 87 | 1.0000 | [0.3424, 1.0000] | 0.0225 | [0.0062, 0.0783] | 0.0440 | — |
| all | Sentinel | strict | github | 57 | 0 | 18 | 1.0000 | [0.9369, 1.0000] | 0.7600 | [0.6522, 0.8425] | 0.8636 | — |
| all | Sentinel | strict | gitlab | 62 | 0 | 1 | 1.0000 | [0.9417, 1.0000] | 0.9841 | [0.9154, 0.9972] | 0.9920 | — |
| all | Sentinel | strict | google | 73 | 0 | 1 | 1.0000 | [0.9500, 1.0000] | 0.9865 | [0.9273, 0.9976] | 0.9932 | — |
| all | Sentinel | strict | jwt | 68 | 0 | 0 | 1.0000 | [0.9465, 1.0000] | 1.0000 | [0.9465, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | low-entropy | 4 | 0 | 67 | 1.0000 | [0.5101, 1.0000] | 0.0563 | [0.0221, 0.1361] | 0.1067 | — |
| all | Sentinel | strict | npm | 0 | 0 | 81 | — | — | 0.0000 | [0.0000, 0.0453] | 0.0000 | — |
| all | Sentinel | strict | openai | 72 | 0 | 0 | 1.0000 | [0.9493, 1.0000] | 1.0000 | [0.9493, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | passphrase | 1 | 0 | 68 | 1.0000 | [0.2065, 1.0000] | 0.0145 | [0.0026, 0.0776] | 0.0286 | — |
| all | Sentinel | strict | private-key | 79 | 0 | 0 | 1.0000 | [0.9536, 1.0000] | 1.0000 | [0.9536, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | pypi | 0 | 0 | 87 | — | — | 0.0000 | [0.0000, 0.0423] | 0.0000 | — |
| all | Sentinel | strict | random-password | 66 | 0 | 4 | 1.0000 | [0.9450, 1.0000] | 0.9429 | [0.8621, 0.9776] | 0.9706 | — |
| all | Sentinel | strict | rule:hardcoded-credential | 0 | 258 | 0 | 0.0000 | [0.0000, 0.0147] | — | — | 0.0000 | — |
| all | Sentinel | strict | sendgrid | 0 | 0 | 88 | — | — | 0.0000 | [0.0000, 0.0418] | 0.0000 | — |
| all | Sentinel | strict | slack | 0 | 0 | 76 | — | — | 0.0000 | [0.0000, 0.0481] | 0.0000 | — |
| all | Sentinel | strict | stripe | 84 | 0 | 0 | 1.0000 | [0.9563, 1.0000] | 1.0000 | [0.9563, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | telegram | 78 | 0 | 0 | 1.0000 | [0.9531, 1.0000] | 1.0000 | [0.9531, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | anthropic | 73 | 0 | 0 | 1.0000 | [0.9500, 1.0000] | 1.0000 | [0.9500, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | aws | 61 | 0 | 0 | 1.0000 | [0.9408, 1.0000] | 1.0000 | [0.9408, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | database | 71 | 0 | 0 | 1.0000 | [0.9487, 1.0000] | 1.0000 | [0.9487, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | generic-base64 | 66 | 0 | 5 | 1.0000 | [0.9450, 1.0000] | 0.9296 | [0.8455, 0.9695] | 0.9635 | — |
| all | Sentinel | loose | generic-hex | 2 | 0 | 87 | 1.0000 | [0.3424, 1.0000] | 0.0225 | [0.0062, 0.0783] | 0.0440 | — |
| all | Sentinel | loose | github | 71 | 0 | 4 | 1.0000 | [0.9487, 1.0000] | 0.9467 | [0.8707, 0.9791] | 0.9726 | — |
| all | Sentinel | loose | gitlab | 62 | 0 | 1 | 1.0000 | [0.9417, 1.0000] | 0.9841 | [0.9154, 0.9972] | 0.9920 | — |
| all | Sentinel | loose | google | 74 | 0 | 0 | 1.0000 | [0.9507, 1.0000] | 1.0000 | [0.9507, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | jwt | 68 | 0 | 0 | 1.0000 | [0.9465, 1.0000] | 1.0000 | [0.9465, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | low-entropy | 4 | 0 | 67 | 1.0000 | [0.5101, 1.0000] | 0.0563 | [0.0221, 0.1361] | 0.1067 | — |
| all | Sentinel | loose | npm | 63 | 0 | 18 | 1.0000 | [0.9425, 1.0000] | 0.7778 | [0.6758, 0.8546] | 0.8750 | — |
| all | Sentinel | loose | openai | 72 | 0 | 0 | 1.0000 | [0.9493, 1.0000] | 1.0000 | [0.9493, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | passphrase | 1 | 0 | 68 | 1.0000 | [0.2065, 1.0000] | 0.0145 | [0.0026, 0.0776] | 0.0286 | — |
| all | Sentinel | loose | private-key | 79 | 0 | 0 | 1.0000 | [0.9536, 1.0000] | 1.0000 | [0.9536, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | pypi | 74 | 0 | 13 | 1.0000 | [0.9507, 1.0000] | 0.8506 | [0.7610, 0.9105] | 0.9193 | — |
| all | Sentinel | loose | random-password | 66 | 0 | 4 | 1.0000 | [0.9450, 1.0000] | 0.9429 | [0.8621, 0.9776] | 0.9706 | — |
| all | Sentinel | loose | sendgrid | 52 | 0 | 36 | 1.0000 | [0.9312, 1.0000] | 0.5909 | [0.4865, 0.6877] | 0.7429 | — |
| all | Sentinel | loose | slack | 54 | 0 | 22 | 1.0000 | [0.9336, 1.0000] | 0.7105 | [0.6004, 0.8004] | 0.8308 | — |
| all | Sentinel | loose | stripe | 84 | 0 | 0 | 1.0000 | [0.9563, 1.0000] | 1.0000 | [0.9563, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | telegram | 78 | 0 | 0 | 1.0000 | [0.9531, 1.0000] | 1.0000 | [0.9531, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | aws | 61 | 0 | 0 | 1.0000 | [0.9408, 1.0000] | 1.0000 | [0.9408, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | generic-base64 | 66 | 0 | 5 | 1.0000 | [0.9450, 1.0000] | 0.9296 | [0.8455, 0.9695] | 0.9635 | — |
| all | Sentinel | shared-strict | generic-hex | 2 | 0 | 87 | 1.0000 | [0.3424, 1.0000] | 0.0225 | [0.0062, 0.0783] | 0.0440 | — |
| all | Sentinel | shared-strict | github | 57 | 0 | 18 | 1.0000 | [0.9369, 1.0000] | 0.7600 | [0.6522, 0.8425] | 0.8636 | — |
| all | Sentinel | shared-strict | gitlab | 62 | 0 | 1 | 1.0000 | [0.9417, 1.0000] | 0.9841 | [0.9154, 0.9972] | 0.9920 | — |
| all | Sentinel | shared-strict | jwt | 68 | 0 | 0 | 1.0000 | [0.9465, 1.0000] | 1.0000 | [0.9465, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | low-entropy | 4 | 0 | 67 | 1.0000 | [0.5101, 1.0000] | 0.0563 | [0.0221, 0.1361] | 0.1067 | — |
| all | Sentinel | shared-strict | openai | 72 | 0 | 0 | 1.0000 | [0.9493, 1.0000] | 1.0000 | [0.9493, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | passphrase | 1 | 0 | 68 | 1.0000 | [0.2065, 1.0000] | 0.0145 | [0.0026, 0.0776] | 0.0286 | — |
| all | Sentinel | shared-strict | private-key | 79 | 0 | 0 | 1.0000 | [0.9536, 1.0000] | 1.0000 | [0.9536, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | random-password | 66 | 0 | 4 | 1.0000 | [0.9450, 1.0000] | 0.9429 | [0.8621, 0.9776] | 0.9706 | — |
| all | Sentinel | shared-strict | rule:hardcoded-credential | 0 | 26 | 0 | 0.0000 | [0.0000, 0.1287] | — | — | 0.0000 | — |
| all | Sentinel | shared-strict | stripe | 84 | 0 | 0 | 1.0000 | [0.9563, 1.0000] | 1.0000 | [0.9563, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | telegram | 78 | 0 | 0 | 1.0000 | [0.9531, 1.0000] | 1.0000 | [0.9531, 1.0000] | 1.0000 | — |
| all | Gitleaks default | strict | anthropic | 0 | 0 | 73 | — | — | 0.0000 | [0.0000, 0.0500] | 0.0000 | — |
| all | Gitleaks default | strict | aws | 58 | 0 | 3 | 1.0000 | [0.9379, 1.0000] | 0.9508 | [0.8651, 0.9831] | 0.9748 | — |
| all | Gitleaks default | strict | database | 0 | 0 | 71 | — | — | 0.0000 | [0.0000, 0.0513] | 0.0000 | — |
| all | Gitleaks default | strict | generic-base64 | 53 | 0 | 18 | 1.0000 | [0.9324, 1.0000] | 0.7465 | [0.6345, 0.8332] | 0.8548 | — |
| all | Gitleaks default | strict | generic-hex | 76 | 0 | 13 | 1.0000 | [0.9519, 1.0000] | 0.8539 | [0.7660, 0.9126] | 0.9212 | — |
| all | Gitleaks default | strict | github | 50 | 0 | 25 | 1.0000 | [0.9287, 1.0000] | 0.6667 | [0.5542, 0.7629] | 0.8000 | — |
| all | Gitleaks default | strict | gitlab | 57 | 0 | 6 | 1.0000 | [0.9369, 1.0000] | 0.9048 | [0.8074, 0.9556] | 0.9500 | — |
| all | Gitleaks default | strict | google | 0 | 0 | 74 | — | — | 0.0000 | [0.0000, 0.0493] | 0.0000 | — |
| all | Gitleaks default | strict | jwt | 0 | 0 | 68 | — | — | 0.0000 | [0.0000, 0.0535] | 0.0000 | — |
| all | Gitleaks default | strict | low-entropy | 1 | 0 | 70 | 1.0000 | [0.2065, 1.0000] | 0.0141 | [0.0025, 0.0756] | 0.0278 | — |
| all | Gitleaks default | strict | npm | 80 | 0 | 1 | 1.0000 | [0.9542, 1.0000] | 0.9877 | [0.9333, 0.9978] | 0.9938 | — |
| all | Gitleaks default | strict | openai | 0 | 0 | 72 | — | — | 0.0000 | [0.0000, 0.0507] | 0.0000 | — |
| all | Gitleaks default | strict | passphrase | 1 | 0 | 68 | 1.0000 | [0.2065, 1.0000] | 0.0145 | [0.0026, 0.0776] | 0.0286 | — |
| all | Gitleaks default | strict | private-key | 0 | 0 | 79 | — | — | 0.0000 | [0.0000, 0.0464] | 0.0000 | — |
| all | Gitleaks default | strict | pypi | 0 | 0 | 87 | — | — | 0.0000 | [0.0000, 0.0423] | 0.0000 | — |
| all | Gitleaks default | strict | random-password | 0 | 0 | 70 | — | — | 0.0000 | [0.0000, 0.0520] | 0.0000 | — |
| all | Gitleaks default | strict | rule:gcp-api-key | 0 | 70 | 0 | 0.0000 | [0.0000, 0.0520] | — | — | 0.0000 | — |
| all | Gitleaks default | strict | rule:generic-api-key | 0 | 192 | 0 | 0.0000 | [0.0000, 0.0196] | — | — | 0.0000 | — |
| all | Gitleaks default | strict | rule:hashicorp-tf-password | 0 | 11 | 0 | 0.0000 | [0.0000, 0.2588] | — | — | 0.0000 | — |
| all | Gitleaks default | strict | sendgrid | 84 | 0 | 4 | 1.0000 | [0.9563, 1.0000] | 0.9545 | [0.8889, 0.9822] | 0.9767 | — |
| all | Gitleaks default | strict | slack | 32 | 0 | 44 | 1.0000 | [0.8928, 1.0000] | 0.4211 | [0.3165, 0.5332] | 0.5926 | — |
| all | Gitleaks default | strict | stripe | 78 | 0 | 6 | 1.0000 | [0.9531, 1.0000] | 0.9286 | [0.8528, 0.9669] | 0.9630 | — |
| all | Gitleaks default | strict | telegram | 0 | 0 | 78 | — | — | 0.0000 | [0.0000, 0.0469] | 0.0000 | — |
| all | Gitleaks default | loose | anthropic | 2 | 0 | 71 | 1.0000 | [0.3424, 1.0000] | 0.0274 | [0.0075, 0.0945] | 0.0533 | — |
| all | Gitleaks default | loose | aws | 58 | 0 | 3 | 1.0000 | [0.9379, 1.0000] | 0.9508 | [0.8651, 0.9831] | 0.9748 | — |
| all | Gitleaks default | loose | database | 1 | 0 | 70 | 1.0000 | [0.2065, 1.0000] | 0.0141 | [0.0025, 0.0756] | 0.0278 | — |
| all | Gitleaks default | loose | generic-base64 | 53 | 0 | 18 | 1.0000 | [0.9324, 1.0000] | 0.7465 | [0.6345, 0.8332] | 0.8548 | — |
| all | Gitleaks default | loose | generic-hex | 76 | 0 | 13 | 1.0000 | [0.9519, 1.0000] | 0.8539 | [0.7660, 0.9126] | 0.9212 | — |
| all | Gitleaks default | loose | github | 50 | 0 | 25 | 1.0000 | [0.9287, 1.0000] | 0.6667 | [0.5542, 0.7629] | 0.8000 | — |
| all | Gitleaks default | loose | gitlab | 57 | 0 | 6 | 1.0000 | [0.9369, 1.0000] | 0.9048 | [0.8074, 0.9556] | 0.9500 | — |
| all | Gitleaks default | loose | google | 69 | 0 | 5 | 1.0000 | [0.9473, 1.0000] | 0.9324 | [0.8514, 0.9708] | 0.9650 | — |
| all | Gitleaks default | loose | jwt | 46 | 0 | 22 | 1.0000 | [0.9229, 1.0000] | 0.6765 | [0.5584, 0.7756] | 0.8070 | — |
| all | Gitleaks default | loose | low-entropy | 5 | 0 | 66 | 1.0000 | [0.5655, 1.0000] | 0.0704 | [0.0305, 0.1545] | 0.1316 | — |
| all | Gitleaks default | loose | npm | 80 | 0 | 1 | 1.0000 | [0.9542, 1.0000] | 0.9877 | [0.9333, 0.9978] | 0.9938 | — |
| all | Gitleaks default | loose | openai | 57 | 0 | 15 | 1.0000 | [0.9369, 1.0000] | 0.7917 | [0.6843, 0.8695] | 0.8837 | — |
| all | Gitleaks default | loose | passphrase | 4 | 0 | 65 | 1.0000 | [0.5101, 1.0000] | 0.0580 | [0.0228, 0.1398] | 0.1096 | — |
| all | Gitleaks default | loose | private-key | 0 | 0 | 79 | — | — | 0.0000 | [0.0000, 0.0464] | 0.0000 | — |
| all | Gitleaks default | loose | pypi | 64 | 0 | 23 | 1.0000 | [0.9434, 1.0000] | 0.7356 | [0.6344, 0.8169] | 0.8477 | — |
| all | Gitleaks default | loose | random-password | 0 | 0 | 70 | — | — | 0.0000 | [0.0000, 0.0520] | 0.0000 | — |
| all | Gitleaks default | loose | rule:hashicorp-tf-password | 0 | 4 | 0 | 0.0000 | [0.0000, 0.4899] | — | — | 0.0000 | — |
| all | Gitleaks default | loose | sendgrid | 84 | 0 | 4 | 1.0000 | [0.9563, 1.0000] | 0.9545 | [0.8889, 0.9822] | 0.9767 | — |
| all | Gitleaks default | loose | slack | 54 | 0 | 22 | 1.0000 | [0.9336, 1.0000] | 0.7105 | [0.6004, 0.8004] | 0.8308 | — |
| all | Gitleaks default | loose | stripe | 78 | 0 | 6 | 1.0000 | [0.9531, 1.0000] | 0.9286 | [0.8528, 0.9669] | 0.9630 | — |
| all | Gitleaks default | loose | telegram | 1 | 0 | 77 | 1.0000 | [0.2065, 1.0000] | 0.0128 | [0.0023, 0.0691] | 0.0253 | — |
| all | Gitleaks default | shared-strict | aws | 58 | 0 | 3 | 1.0000 | [0.9379, 1.0000] | 0.9508 | [0.8651, 0.9831] | 0.9748 | — |
| all | Gitleaks default | shared-strict | generic-base64 | 53 | 0 | 18 | 1.0000 | [0.9324, 1.0000] | 0.7465 | [0.6345, 0.8332] | 0.8548 | — |
| all | Gitleaks default | shared-strict | generic-hex | 76 | 0 | 13 | 1.0000 | [0.9519, 1.0000] | 0.8539 | [0.7660, 0.9126] | 0.9212 | — |
| all | Gitleaks default | shared-strict | github | 50 | 0 | 25 | 1.0000 | [0.9287, 1.0000] | 0.6667 | [0.5542, 0.7629] | 0.8000 | — |
| all | Gitleaks default | shared-strict | gitlab | 57 | 0 | 6 | 1.0000 | [0.9369, 1.0000] | 0.9048 | [0.8074, 0.9556] | 0.9500 | — |
| all | Gitleaks default | shared-strict | jwt | 0 | 0 | 68 | — | — | 0.0000 | [0.0000, 0.0535] | 0.0000 | — |
| all | Gitleaks default | shared-strict | low-entropy | 1 | 0 | 70 | 1.0000 | [0.2065, 1.0000] | 0.0141 | [0.0025, 0.0756] | 0.0278 | — |
| all | Gitleaks default | shared-strict | openai | 0 | 0 | 72 | — | — | 0.0000 | [0.0000, 0.0507] | 0.0000 | — |
| all | Gitleaks default | shared-strict | passphrase | 1 | 0 | 68 | 1.0000 | [0.2065, 1.0000] | 0.0145 | [0.0026, 0.0776] | 0.0286 | — |
| all | Gitleaks default | shared-strict | private-key | 0 | 0 | 79 | — | — | 0.0000 | [0.0000, 0.0464] | 0.0000 | — |
| all | Gitleaks default | shared-strict | random-password | 0 | 0 | 70 | — | — | 0.0000 | [0.0000, 0.0520] | 0.0000 | — |
| all | Gitleaks default | shared-strict | rule:generic-api-key | 0 | 108 | 0 | 0.0000 | [0.0000, 0.0343] | — | — | 0.0000 | — |
| all | Gitleaks default | shared-strict | stripe | 78 | 0 | 6 | 1.0000 | [0.9531, 1.0000] | 0.9286 | [0.8528, 0.9669] | 0.9630 | — |
| all | Gitleaks default | shared-strict | telegram | 0 | 0 | 78 | — | — | 0.0000 | [0.0000, 0.0469] | 0.0000 | — |

## Unsupported by tool

| Tool | Type |
| --- | --- |
| Sentinel | slack |
| Sentinel | sendgrid |
| Sentinel | npm |
| Sentinel | pypi |
| Gitleaks default | google |
| Gitleaks default | anthropic |
| Gitleaks default | database |
