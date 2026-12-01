# BASELINE-test

Seeds 9001, 9002, 9003, 9004, 9005. 10 runs per tool.

1500 labels and 3000 designated negative lines.

Python 3.12.14 · git version 2.56.1 · Linux-6.18.57-x86_64-with-glibc2.41

Gitleaks 8.24.3 (version checked before runs).

## Whole split runtime

| Tool | Median seconds |
| --- | --- |
| Sentinel | 0.8348 |
| Gitleaks default | 1.2466 |

## Aggregate and per-seed totals

| scope | tool | matching | type | TP | FP | FN | Precision | P Wilson 95% | Recall | R Wilson 95% | F1 | FP per 1000 negative lines |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| all | Sentinel | strict | TOTAL | 945 | 247 | 555 | 0.7928 | [0.7689, 0.8148] | 0.6300 | [0.6053, 0.6541] | 0.7021 | 0.00 |
| all | Sentinel | loose | TOTAL | 1192 | 0 | 308 | 1.0000 | [0.9968, 1.0000] | 0.7947 | [0.7735, 0.8143] | 0.8856 | 0.00 |
| all | Sentinel | shared-strict | TOTAL | 791 | 27 | 257 | 0.9670 | [0.9524, 0.9772] | 0.7548 | [0.7278, 0.7799] | 0.8478 | 0.00 |
| 9001 | Sentinel | strict | TOTAL | 189 | 42 | 111 | 0.8182 | [0.7634, 0.8626] | 0.6300 | [0.5740, 0.6827] | 0.7119 | 0.00 |
| 9001 | Sentinel | loose | TOTAL | 231 | 0 | 69 | 1.0000 | [0.9836, 1.0000] | 0.7700 | [0.7191, 0.8140] | 0.8701 | 0.00 |
| 9001 | Sentinel | shared-strict | TOTAL | 161 | 4 | 62 | 0.9758 | [0.9393, 0.9905] | 0.7220 | [0.6598, 0.7766] | 0.8299 | 0.00 |
| 9002 | Sentinel | strict | TOTAL | 189 | 52 | 111 | 0.7842 | [0.7281, 0.8315] | 0.6300 | [0.5740, 0.6827] | 0.6987 | 0.00 |
| 9002 | Sentinel | loose | TOTAL | 241 | 0 | 59 | 1.0000 | [0.9843, 1.0000] | 0.8033 | [0.7546, 0.8444] | 0.8909 | 0.00 |
| 9002 | Sentinel | shared-strict | TOTAL | 166 | 5 | 48 | 0.9708 | [0.9334, 0.9874] | 0.7757 | [0.7152, 0.8264] | 0.8623 | 0.00 |
| 9003 | Sentinel | strict | TOTAL | 193 | 54 | 107 | 0.7814 | [0.7257, 0.8284] | 0.6433 | [0.5876, 0.6954] | 0.7057 | 0.00 |
| 9003 | Sentinel | loose | TOTAL | 247 | 0 | 53 | 1.0000 | [0.9847, 1.0000] | 0.8233 | [0.7762, 0.8623] | 0.9031 | 0.00 |
| 9003 | Sentinel | shared-strict | TOTAL | 168 | 3 | 43 | 0.9825 | [0.9497, 0.9940] | 0.7962 | [0.7368, 0.8450] | 0.8796 | 0.00 |
| 9004 | Sentinel | strict | TOTAL | 189 | 41 | 111 | 0.8217 | [0.7671, 0.8658] | 0.6300 | [0.5740, 0.6827] | 0.7132 | 0.00 |
| 9004 | Sentinel | loose | TOTAL | 230 | 0 | 70 | 1.0000 | [0.9836, 1.0000] | 0.7667 | [0.7156, 0.8110] | 0.8679 | 0.00 |
| 9004 | Sentinel | shared-strict | TOTAL | 150 | 5 | 55 | 0.9677 | [0.9267, 0.9861] | 0.7317 | [0.6672, 0.7877] | 0.8333 | 0.00 |
| 9005 | Sentinel | strict | TOTAL | 185 | 58 | 115 | 0.7613 | [0.7039, 0.8106] | 0.6167 | [0.5605, 0.6699] | 0.6814 | 0.00 |
| 9005 | Sentinel | loose | TOTAL | 243 | 0 | 57 | 1.0000 | [0.9844, 1.0000] | 0.8100 | [0.7618, 0.8504] | 0.8950 | 0.00 |
| 9005 | Sentinel | shared-strict | TOTAL | 146 | 10 | 49 | 0.9359 | [0.8860, 0.9648] | 0.7487 | [0.6834, 0.8044] | 0.8319 | 0.00 |
| all | Gitleaks default | strict | TOTAL | 621 | 199 | 879 | 0.7573 | [0.7268, 0.7854] | 0.4140 | [0.3893, 0.4391] | 0.5353 | 0.00 |
| all | Gitleaks default | loose | TOTAL | 814 | 6 | 686 | 0.9927 | [0.9841, 0.9966] | 0.5427 | [0.5174, 0.5677] | 0.7017 | 0.00 |
| all | Gitleaks default | shared-strict | TOTAL | 458 | 111 | 590 | 0.8049 | [0.7704, 0.8354] | 0.4370 | [0.4073, 0.4672] | 0.5665 | 0.00 |
| 9001 | Gitleaks default | strict | TOTAL | 135 | 37 | 165 | 0.7849 | [0.7176, 0.8397] | 0.4500 | [0.3947, 0.5066] | 0.5720 | 0.00 |
| 9001 | Gitleaks default | loose | TOTAL | 170 | 2 | 130 | 0.9884 | [0.9586, 0.9968] | 0.5667 | [0.5101, 0.6215] | 0.7203 | 0.00 |
| 9001 | Gitleaks default | shared-strict | TOTAL | 110 | 17 | 113 | 0.8661 | [0.7961, 0.9147] | 0.4933 | [0.4283, 0.5584] | 0.6286 | 0.00 |
| 9002 | Gitleaks default | strict | TOTAL | 131 | 41 | 169 | 0.7616 | [0.6927, 0.8191] | 0.4367 | [0.3817, 0.4932] | 0.5551 | 0.00 |
| 9002 | Gitleaks default | loose | TOTAL | 170 | 2 | 130 | 0.9884 | [0.9586, 0.9968] | 0.5667 | [0.5101, 0.6215] | 0.7203 | 0.00 |
| 9002 | Gitleaks default | shared-strict | TOTAL | 93 | 24 | 121 | 0.7949 | [0.7129, 0.8581] | 0.4346 | [0.3699, 0.5016] | 0.5619 | 0.00 |
| 9003 | Gitleaks default | strict | TOTAL | 112 | 51 | 188 | 0.6871 | [0.6123, 0.7533] | 0.3733 | [0.3205, 0.4293] | 0.4838 | 0.00 |
| 9003 | Gitleaks default | loose | TOTAL | 163 | 0 | 137 | 1.0000 | [0.9770, 1.0000] | 0.5433 | [0.4868, 0.5988] | 0.7041 | 0.00 |
| 9003 | Gitleaks default | shared-strict | TOTAL | 82 | 28 | 129 | 0.7455 | [0.6567, 0.8176] | 0.3886 | [0.3254, 0.4558] | 0.5109 | 0.00 |
| 9004 | Gitleaks default | strict | TOTAL | 122 | 34 | 178 | 0.7821 | [0.7109, 0.8396] | 0.4067 | [0.3526, 0.4631] | 0.5351 | 0.00 |
| 9004 | Gitleaks default | loose | TOTAL | 155 | 1 | 145 | 0.9936 | [0.9646, 0.9989] | 0.5167 | [0.4603, 0.5726] | 0.6798 | 0.00 |
| 9004 | Gitleaks default | shared-strict | TOTAL | 93 | 19 | 112 | 0.8304 | [0.7502, 0.8886] | 0.4537 | [0.3870, 0.5220] | 0.5868 | 0.00 |
| 9005 | Gitleaks default | strict | TOTAL | 121 | 36 | 179 | 0.7707 | [0.6989, 0.8295] | 0.4033 | [0.3494, 0.4597] | 0.5295 | 0.00 |
| 9005 | Gitleaks default | loose | TOTAL | 156 | 1 | 144 | 0.9936 | [0.9648, 0.9989] | 0.5200 | [0.4636, 0.5759] | 0.6827 | 0.00 |
| 9005 | Gitleaks default | shared-strict | TOTAL | 80 | 23 | 115 | 0.7767 | [0.6872, 0.8463] | 0.4103 | [0.3436, 0.4804] | 0.5369 | 0.00 |

## Aggregate per type

| scope | tool | matching | type | TP | FP | FN | Precision | P Wilson 95% | Recall | R Wilson 95% | F1 | FP per 1000 negative lines |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| all | Sentinel | strict | anthropic | 82 | 0 | 0 | 1.0000 | [0.9552, 1.0000] | 1.0000 | [0.9552, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | aws | 84 | 0 | 0 | 1.0000 | [0.9563, 1.0000] | 1.0000 | [0.9563, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | database | 72 | 0 | 0 | 1.0000 | [0.9493, 1.0000] | 1.0000 | [0.9493, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | generic-base64 | 83 | 0 | 8 | 1.0000 | [0.9558, 1.0000] | 0.9121 | [0.8360, 0.9548] | 0.9540 | — |
| all | Sentinel | strict | generic-hex | 5 | 0 | 61 | 1.0000 | [0.5655, 1.0000] | 0.0758 | [0.0328, 0.1654] | 0.1408 | — |
| all | Sentinel | strict | github | 40 | 0 | 17 | 1.0000 | [0.9124, 1.0000] | 0.7018 | [0.5734, 0.8047] | 0.8247 | — |
| all | Sentinel | strict | gitlab | 77 | 0 | 1 | 1.0000 | [0.9525, 1.0000] | 0.9872 | [0.9309, 0.9977] | 0.9935 | — |
| all | Sentinel | strict | google | 65 | 0 | 1 | 1.0000 | [0.9442, 1.0000] | 0.9848 | [0.9190, 0.9973] | 0.9924 | — |
| all | Sentinel | strict | jwt | 77 | 0 | 0 | 1.0000 | [0.9525, 1.0000] | 1.0000 | [0.9525, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | low-entropy | 0 | 0 | 74 | — | — | 0.0000 | [0.0000, 0.0493] | 0.0000 | — |
| all | Sentinel | strict | npm | 0 | 0 | 72 | — | — | 0.0000 | [0.0000, 0.0507] | 0.0000 | — |
| all | Sentinel | strict | openai | 73 | 0 | 0 | 1.0000 | [0.9500, 1.0000] | 1.0000 | [0.9500, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | passphrase | 4 | 0 | 86 | 1.0000 | [0.5101, 1.0000] | 0.0444 | [0.0174, 0.1088] | 0.0851 | — |
| all | Sentinel | strict | private-key | 62 | 0 | 0 | 1.0000 | [0.9417, 1.0000] | 1.0000 | [0.9417, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | pypi | 0 | 0 | 71 | — | — | 0.0000 | [0.0000, 0.0513] | 0.0000 | — |
| all | Sentinel | strict | random-password | 69 | 0 | 9 | 1.0000 | [0.9473, 1.0000] | 0.8846 | [0.7950, 0.9381] | 0.9388 | — |
| all | Sentinel | strict | rule:hardcoded-credential | 0 | 247 | 0 | 0.0000 | [0.0000, 0.0153] | — | — | 0.0000 | — |
| all | Sentinel | strict | sendgrid | 0 | 0 | 74 | — | — | 0.0000 | [0.0000, 0.0493] | 0.0000 | — |
| all | Sentinel | strict | slack | 0 | 0 | 81 | — | — | 0.0000 | [0.0000, 0.0453] | 0.0000 | — |
| all | Sentinel | strict | stripe | 73 | 0 | 0 | 1.0000 | [0.9500, 1.0000] | 1.0000 | [0.9500, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | telegram | 79 | 0 | 0 | 1.0000 | [0.9536, 1.0000] | 1.0000 | [0.9536, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | anthropic | 82 | 0 | 0 | 1.0000 | [0.9552, 1.0000] | 1.0000 | [0.9552, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | aws | 84 | 0 | 0 | 1.0000 | [0.9563, 1.0000] | 1.0000 | [0.9563, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | database | 72 | 0 | 0 | 1.0000 | [0.9493, 1.0000] | 1.0000 | [0.9493, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | generic-base64 | 83 | 0 | 8 | 1.0000 | [0.9558, 1.0000] | 0.9121 | [0.8360, 0.9548] | 0.9540 | — |
| all | Sentinel | loose | generic-hex | 5 | 0 | 61 | 1.0000 | [0.5655, 1.0000] | 0.0758 | [0.0328, 0.1654] | 0.1408 | — |
| all | Sentinel | loose | github | 54 | 0 | 3 | 1.0000 | [0.9336, 1.0000] | 0.9474 | [0.8563, 0.9819] | 0.9730 | — |
| all | Sentinel | loose | gitlab | 77 | 0 | 1 | 1.0000 | [0.9525, 1.0000] | 0.9872 | [0.9309, 0.9977] | 0.9935 | — |
| all | Sentinel | loose | google | 66 | 0 | 0 | 1.0000 | [0.9450, 1.0000] | 1.0000 | [0.9450, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | jwt | 77 | 0 | 0 | 1.0000 | [0.9525, 1.0000] | 1.0000 | [0.9525, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | low-entropy | 0 | 0 | 74 | — | — | 0.0000 | [0.0000, 0.0493] | 0.0000 | — |
| all | Sentinel | loose | npm | 62 | 0 | 10 | 1.0000 | [0.9417, 1.0000] | 0.8611 | [0.7629, 0.9228] | 0.9254 | — |
| all | Sentinel | loose | openai | 73 | 0 | 0 | 1.0000 | [0.9500, 1.0000] | 1.0000 | [0.9500, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | passphrase | 4 | 0 | 86 | 1.0000 | [0.5101, 1.0000] | 0.0444 | [0.0174, 0.1088] | 0.0851 | — |
| all | Sentinel | loose | private-key | 62 | 0 | 0 | 1.0000 | [0.9417, 1.0000] | 1.0000 | [0.9417, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | pypi | 55 | 0 | 16 | 1.0000 | [0.9347, 1.0000] | 0.7746 | [0.6648, 0.8563] | 0.8730 | — |
| all | Sentinel | loose | random-password | 69 | 0 | 9 | 1.0000 | [0.9473, 1.0000] | 0.8846 | [0.7950, 0.9381] | 0.9388 | — |
| all | Sentinel | loose | sendgrid | 51 | 0 | 23 | 1.0000 | [0.9300, 1.0000] | 0.6892 | [0.5766, 0.7831] | 0.8160 | — |
| all | Sentinel | loose | slack | 64 | 0 | 17 | 1.0000 | [0.9434, 1.0000] | 0.7901 | [0.6893, 0.8646] | 0.8828 | — |
| all | Sentinel | loose | stripe | 73 | 0 | 0 | 1.0000 | [0.9500, 1.0000] | 1.0000 | [0.9500, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | telegram | 79 | 0 | 0 | 1.0000 | [0.9536, 1.0000] | 1.0000 | [0.9536, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | aws | 84 | 0 | 0 | 1.0000 | [0.9563, 1.0000] | 1.0000 | [0.9563, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | generic-base64 | 83 | 0 | 8 | 1.0000 | [0.9558, 1.0000] | 0.9121 | [0.8360, 0.9548] | 0.9540 | — |
| all | Sentinel | shared-strict | generic-hex | 5 | 0 | 61 | 1.0000 | [0.5655, 1.0000] | 0.0758 | [0.0328, 0.1654] | 0.1408 | — |
| all | Sentinel | shared-strict | github | 40 | 0 | 17 | 1.0000 | [0.9124, 1.0000] | 0.7018 | [0.5734, 0.8047] | 0.8247 | — |
| all | Sentinel | shared-strict | gitlab | 77 | 0 | 1 | 1.0000 | [0.9525, 1.0000] | 0.9872 | [0.9309, 0.9977] | 0.9935 | — |
| all | Sentinel | shared-strict | google | 65 | 0 | 1 | 1.0000 | [0.9442, 1.0000] | 0.9848 | [0.9190, 0.9973] | 0.9924 | — |
| all | Sentinel | shared-strict | jwt | 77 | 0 | 0 | 1.0000 | [0.9525, 1.0000] | 1.0000 | [0.9525, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | low-entropy | 0 | 0 | 74 | — | — | 0.0000 | [0.0000, 0.0493] | 0.0000 | — |
| all | Sentinel | shared-strict | openai | 73 | 0 | 0 | 1.0000 | [0.9500, 1.0000] | 1.0000 | [0.9500, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | passphrase | 4 | 0 | 86 | 1.0000 | [0.5101, 1.0000] | 0.0444 | [0.0174, 0.1088] | 0.0851 | — |
| all | Sentinel | shared-strict | private-key | 62 | 0 | 0 | 1.0000 | [0.9417, 1.0000] | 1.0000 | [0.9417, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | random-password | 69 | 0 | 9 | 1.0000 | [0.9473, 1.0000] | 0.8846 | [0.7950, 0.9381] | 0.9388 | — |
| all | Sentinel | shared-strict | rule:hardcoded-credential | 0 | 27 | 0 | 0.0000 | [0.0000, 0.1246] | — | — | 0.0000 | — |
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
| all | Gitleaks default | shared-strict | openai | 0 | 0 | 73 | — | — | 0.0000 | [0.0000, 0.0500] | 0.0000 | — |
| all | Gitleaks default | shared-strict | passphrase | 4 | 0 | 86 | 1.0000 | [0.5101, 1.0000] | 0.0444 | [0.0174, 0.1088] | 0.0851 | — |
| all | Gitleaks default | shared-strict | private-key | 0 | 0 | 62 | — | — | 0.0000 | [0.0000, 0.0583] | 0.0000 | — |
| all | Gitleaks default | shared-strict | random-password | 2 | 0 | 76 | 1.0000 | [0.3424, 1.0000] | 0.0256 | [0.0071, 0.0888] | 0.0500 | — |
| all | Gitleaks default | shared-strict | rule:generic-api-key | 0 | 111 | 0 | 0.0000 | [0.0000, 0.0335] | — | — | 0.0000 | — |
| all | Gitleaks default | shared-strict | stripe | 69 | 0 | 4 | 1.0000 | [0.9473, 1.0000] | 0.9452 | [0.8674, 0.9785] | 0.9718 | — |
| all | Gitleaks default | shared-strict | telegram | 0 | 0 | 79 | — | — | 0.0000 | [0.0000, 0.0464] | 0.0000 | — |

## Unsupported by tool

| Tool | Type |
| --- | --- |
| Sentinel | slack |
| Sentinel | sendgrid |
| Sentinel | npm |
| Sentinel | pypi |
| Gitleaks default | anthropic |
| Gitleaks default | database |
