# FINAL-dev

Seeds 1001, 1002, 1003, 1004, 1005. 10 runs per tool.

1500 labels and 3000 designated negative lines.

Python 3.12.14 · git version 2.56.1 · Linux-6.18.57-x86_64-with-glibc2.41

Gitleaks 8.24.3 (version checked before runs).

## Whole split runtime

| Tool | Median seconds |
| --- | --- |
| Sentinel | 0.9084 |
| Gitleaks default | 0.9847 |
| Gitleaks extra | 1.0429 |

## Aggregate and per-seed totals

| scope | tool | matching | type | TP | FP | FN | Precision | P Wilson 95% | Recall | R Wilson 95% | F1 | FP per 1000 negative lines |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| all | Sentinel | strict | TOTAL | 1477 | 18 | 23 | 0.9880 | [0.9810, 0.9924] | 0.9847 | [0.9771, 0.9898] | 0.9863 | 0.00 |
| all | Sentinel | loose | TOTAL | 1495 | 0 | 5 | 1.0000 | [0.9974, 1.0000] | 0.9967 | [0.9922, 0.9986] | 0.9983 | 0.00 |
| all | Sentinel | shared-strict | TOTAL | 1333 | 18 | 23 | 0.9867 | [0.9790, 0.9916] | 0.9830 | [0.9747, 0.9887] | 0.9849 | 0.00 |
| 1001 | Sentinel | strict | TOTAL | 295 | 3 | 5 | 0.9899 | [0.9708, 0.9966] | 0.9833 | [0.9616, 0.9929] | 0.9866 | 0.00 |
| 1001 | Sentinel | loose | TOTAL | 298 | 0 | 2 | 1.0000 | [0.9873, 1.0000] | 0.9933 | [0.9760, 0.9982] | 0.9967 | 0.00 |
| 1001 | Sentinel | shared-strict | TOTAL | 266 | 3 | 5 | 0.9888 | [0.9677, 0.9962] | 0.9815 | [0.9575, 0.9921] | 0.9852 | 0.00 |
| 1002 | Sentinel | strict | TOTAL | 294 | 5 | 6 | 0.9833 | [0.9615, 0.9928] | 0.9800 | [0.9571, 0.9908] | 0.9816 | 0.00 |
| 1002 | Sentinel | loose | TOTAL | 299 | 0 | 1 | 1.0000 | [0.9873, 1.0000] | 0.9967 | [0.9814, 0.9994] | 0.9983 | 0.00 |
| 1002 | Sentinel | shared-strict | TOTAL | 269 | 5 | 6 | 0.9818 | [0.9580, 0.9922] | 0.9782 | [0.9532, 0.9900] | 0.9800 | 0.00 |
| 1003 | Sentinel | strict | TOTAL | 297 | 2 | 3 | 0.9933 | [0.9759, 0.9982] | 0.9900 | [0.9710, 0.9966] | 0.9917 | 0.00 |
| 1003 | Sentinel | loose | TOTAL | 299 | 0 | 1 | 1.0000 | [0.9873, 1.0000] | 0.9967 | [0.9814, 0.9994] | 0.9983 | 0.00 |
| 1003 | Sentinel | shared-strict | TOTAL | 264 | 2 | 3 | 0.9925 | [0.9730, 0.9979] | 0.9888 | [0.9675, 0.9962] | 0.9906 | 0.00 |
| 1004 | Sentinel | strict | TOTAL | 298 | 2 | 2 | 0.9933 | [0.9760, 0.9982] | 0.9933 | [0.9760, 0.9982] | 0.9933 | 0.00 |
| 1004 | Sentinel | loose | TOTAL | 300 | 0 | 0 | 1.0000 | [0.9874, 1.0000] | 1.0000 | [0.9874, 1.0000] | 1.0000 | 0.00 |
| 1004 | Sentinel | shared-strict | TOTAL | 270 | 2 | 2 | 0.9926 | [0.9736, 0.9980] | 0.9926 | [0.9736, 0.9980] | 0.9926 | 0.00 |
| 1005 | Sentinel | strict | TOTAL | 293 | 6 | 7 | 0.9799 | [0.9569, 0.9908] | 0.9767 | [0.9526, 0.9887] | 0.9783 | 0.00 |
| 1005 | Sentinel | loose | TOTAL | 299 | 0 | 1 | 1.0000 | [0.9873, 1.0000] | 0.9967 | [0.9814, 0.9994] | 0.9983 | 0.00 |
| 1005 | Sentinel | shared-strict | TOTAL | 264 | 6 | 7 | 0.9778 | [0.9524, 0.9898] | 0.9742 | [0.9477, 0.9874] | 0.9760 | 0.00 |
| all | Gitleaks default | strict | TOTAL | 640 | 203 | 860 | 0.7592 | [0.7292, 0.7868] | 0.4267 | [0.4019, 0.4519] | 0.5463 | 0.00 |
| all | Gitleaks default | loose | TOTAL | 839 | 4 | 661 | 0.9953 | [0.9879, 0.9982] | 0.5593 | [0.5341, 0.5843] | 0.7162 | 0.00 |
| all | Gitleaks default | shared-strict | TOTAL | 640 | 192 | 716 | 0.7692 | [0.7394, 0.7966] | 0.4720 | [0.4455, 0.4986] | 0.5850 | 0.00 |
| 1001 | Gitleaks default | strict | TOTAL | 129 | 43 | 171 | 0.7500 | [0.6803, 0.8088] | 0.4300 | [0.3752, 0.4866] | 0.5466 | 0.00 |
| 1001 | Gitleaks default | loose | TOTAL | 172 | 0 | 128 | 1.0000 | [0.9782, 1.0000] | 0.5733 | [0.5168, 0.6280] | 0.7288 | 0.00 |
| 1001 | Gitleaks default | shared-strict | TOTAL | 129 | 41 | 142 | 0.7588 | [0.6893, 0.8170] | 0.4760 | [0.4173, 0.5354] | 0.5850 | 0.00 |
| 1002 | Gitleaks default | strict | TOTAL | 126 | 41 | 174 | 0.7545 | [0.6840, 0.8136] | 0.4200 | [0.3655, 0.4765] | 0.5396 | 0.00 |
| 1002 | Gitleaks default | loose | TOTAL | 165 | 2 | 135 | 0.9880 | [0.9574, 0.9967] | 0.5500 | [0.4934, 0.6053] | 0.7066 | 0.00 |
| 1002 | Gitleaks default | shared-strict | TOTAL | 126 | 38 | 149 | 0.7683 | [0.6980, 0.8263] | 0.4582 | [0.4003, 0.5172] | 0.5740 | 0.00 |
| 1003 | Gitleaks default | strict | TOTAL | 117 | 39 | 183 | 0.7500 | [0.6766, 0.8114] | 0.3900 | [0.3365, 0.4463] | 0.5132 | 0.00 |
| 1003 | Gitleaks default | loose | TOTAL | 155 | 1 | 145 | 0.9936 | [0.9646, 0.9989] | 0.5167 | [0.4603, 0.5726] | 0.6798 | 0.00 |
| 1003 | Gitleaks default | shared-strict | TOTAL | 117 | 35 | 150 | 0.7697 | [0.6967, 0.8295] | 0.4382 | [0.3800, 0.4982] | 0.5585 | 0.00 |
| 1004 | Gitleaks default | strict | TOTAL | 133 | 35 | 167 | 0.7917 | [0.7241, 0.8462] | 0.4433 | [0.3882, 0.4999] | 0.5684 | 0.00 |
| 1004 | Gitleaks default | loose | TOTAL | 167 | 1 | 133 | 0.9940 | [0.9671, 0.9989] | 0.5567 | [0.5001, 0.6118] | 0.7137 | 0.00 |
| 1004 | Gitleaks default | shared-strict | TOTAL | 133 | 33 | 139 | 0.8012 | [0.7340, 0.8548] | 0.4890 | [0.4301, 0.5481] | 0.6073 | 0.00 |
| 1005 | Gitleaks default | strict | TOTAL | 135 | 45 | 165 | 0.7500 | [0.6820, 0.8076] | 0.4500 | [0.3947, 0.5066] | 0.5625 | 0.00 |
| 1005 | Gitleaks default | loose | TOTAL | 180 | 0 | 120 | 1.0000 | [0.9791, 1.0000] | 0.6000 | [0.5436, 0.6538] | 0.7500 | 0.00 |
| 1005 | Gitleaks default | shared-strict | TOTAL | 135 | 45 | 136 | 0.7500 | [0.6820, 0.8076] | 0.4982 | [0.4391, 0.5573] | 0.5987 | 0.00 |
| all | Gitleaks extra | strict | TOTAL | 720 | 203 | 780 | 0.7801 | [0.7522, 0.8056] | 0.4800 | [0.4548, 0.5053] | 0.5943 | 0.00 |
| all | Gitleaks extra | loose | TOTAL | 919 | 4 | 581 | 0.9957 | [0.9889, 0.9983] | 0.6127 | [0.5878, 0.6370] | 0.7586 | 0.00 |
| all | Gitleaks extra | shared-strict | TOTAL | 720 | 192 | 636 | 0.7895 | [0.7618, 0.8147] | 0.5310 | [0.5044, 0.5574] | 0.6349 | 0.00 |
| 1001 | Gitleaks extra | strict | TOTAL | 149 | 43 | 151 | 0.7760 | [0.7120, 0.8293] | 0.4967 | [0.4405, 0.5529] | 0.6057 | 0.00 |
| 1001 | Gitleaks extra | loose | TOTAL | 192 | 0 | 108 | 1.0000 | [0.9804, 1.0000] | 0.6400 | [0.5842, 0.6922] | 0.7805 | 0.00 |
| 1001 | Gitleaks extra | shared-strict | TOTAL | 149 | 41 | 122 | 0.7842 | [0.7204, 0.8368] | 0.5498 | [0.4903, 0.6079] | 0.6464 | 0.00 |
| 1002 | Gitleaks extra | strict | TOTAL | 138 | 41 | 162 | 0.7709 | [0.7041, 0.8264] | 0.4600 | [0.4045, 0.5165] | 0.5762 | 0.00 |
| 1002 | Gitleaks extra | loose | TOTAL | 177 | 2 | 123 | 0.9888 | [0.9602, 0.9969] | 0.5900 | [0.5335, 0.6442] | 0.7390 | 0.00 |
| 1002 | Gitleaks extra | shared-strict | TOTAL | 138 | 38 | 137 | 0.7841 | [0.7176, 0.8385] | 0.5018 | [0.4431, 0.5605] | 0.6120 | 0.00 |
| 1003 | Gitleaks extra | strict | TOTAL | 136 | 39 | 164 | 0.7771 | [0.7099, 0.8325] | 0.4533 | [0.3979, 0.5099] | 0.5726 | 0.00 |
| 1003 | Gitleaks extra | loose | TOTAL | 174 | 1 | 126 | 0.9943 | [0.9683, 0.9990] | 0.5800 | [0.5235, 0.6345] | 0.7326 | 0.00 |
| 1003 | Gitleaks extra | shared-strict | TOTAL | 136 | 35 | 131 | 0.7953 | [0.7287, 0.8490] | 0.5094 | [0.4497, 0.5688] | 0.6210 | 0.00 |
| 1004 | Gitleaks extra | strict | TOTAL | 151 | 35 | 149 | 0.8118 | [0.7496, 0.8615] | 0.5033 | [0.4471, 0.5595] | 0.6214 | 0.00 |
| 1004 | Gitleaks extra | loose | TOTAL | 185 | 1 | 115 | 0.9946 | [0.9702, 0.9991] | 0.6167 | [0.5605, 0.6699] | 0.7613 | 0.00 |
| 1004 | Gitleaks extra | shared-strict | TOTAL | 151 | 33 | 121 | 0.8207 | [0.7588, 0.8693] | 0.5551 | [0.4957, 0.6130] | 0.6623 | 0.00 |
| 1005 | Gitleaks extra | strict | TOTAL | 146 | 45 | 154 | 0.7644 | [0.6994, 0.8190] | 0.4867 | [0.4306, 0.5430] | 0.5947 | 0.00 |
| 1005 | Gitleaks extra | loose | TOTAL | 191 | 0 | 109 | 1.0000 | [0.9803, 1.0000] | 0.6367 | [0.5808, 0.6890] | 0.7780 | 0.00 |
| 1005 | Gitleaks extra | shared-strict | TOTAL | 146 | 45 | 125 | 0.7644 | [0.6994, 0.8190] | 0.5387 | [0.4793, 0.5971] | 0.6320 | 0.00 |

## Aggregate per type

| scope | tool | matching | type | TP | FP | FN | Precision | P Wilson 95% | Recall | R Wilson 95% | F1 | FP per 1000 negative lines |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| all | Sentinel | strict | anthropic | 73 | 0 | 0 | 1.0000 | [0.9500, 1.0000] | 1.0000 | [0.9500, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | aws | 61 | 0 | 0 | 1.0000 | [0.9408, 1.0000] | 1.0000 | [0.9408, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | database | 71 | 0 | 0 | 1.0000 | [0.9487, 1.0000] | 1.0000 | [0.9487, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | generic-base64 | 71 | 0 | 0 | 1.0000 | [0.9487, 1.0000] | 1.0000 | [0.9487, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | generic-hex | 89 | 0 | 0 | 1.0000 | [0.9586, 1.0000] | 1.0000 | [0.9586, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | github | 57 | 0 | 18 | 1.0000 | [0.9369, 1.0000] | 0.7600 | [0.6522, 0.8425] | 0.8636 | — |
| all | Sentinel | strict | gitlab | 63 | 0 | 0 | 1.0000 | [0.9425, 1.0000] | 1.0000 | [0.9425, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | google | 74 | 0 | 0 | 1.0000 | [0.9507, 1.0000] | 1.0000 | [0.9507, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | jwt | 68 | 0 | 0 | 1.0000 | [0.9465, 1.0000] | 1.0000 | [0.9465, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | low-entropy | 67 | 0 | 4 | 1.0000 | [0.9458, 1.0000] | 0.9437 | [0.8639, 0.9779] | 0.9710 | — |
| all | Sentinel | strict | npm | 81 | 0 | 0 | 1.0000 | [0.9547, 1.0000] | 1.0000 | [0.9547, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | openai | 72 | 0 | 0 | 1.0000 | [0.9493, 1.0000] | 1.0000 | [0.9493, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | passphrase | 69 | 0 | 0 | 1.0000 | [0.9473, 1.0000] | 1.0000 | [0.9473, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | private-key | 79 | 0 | 0 | 1.0000 | [0.9536, 1.0000] | 1.0000 | [0.9536, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | pypi | 87 | 0 | 0 | 1.0000 | [0.9577, 1.0000] | 1.0000 | [0.9577, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | random-password | 69 | 0 | 1 | 1.0000 | [0.9473, 1.0000] | 0.9857 | [0.9234, 0.9975] | 0.9928 | — |
| all | Sentinel | strict | rule:hardcoded-credential | 0 | 18 | 0 | 0.0000 | [0.0000, 0.1759] | — | — | 0.0000 | — |
| all | Sentinel | strict | sendgrid | 88 | 0 | 0 | 1.0000 | [0.9582, 1.0000] | 1.0000 | [0.9582, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | slack | 76 | 0 | 0 | 1.0000 | [0.9519, 1.0000] | 1.0000 | [0.9519, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | stripe | 84 | 0 | 0 | 1.0000 | [0.9563, 1.0000] | 1.0000 | [0.9563, 1.0000] | 1.0000 | — |
| all | Sentinel | strict | telegram | 78 | 0 | 0 | 1.0000 | [0.9531, 1.0000] | 1.0000 | [0.9531, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | anthropic | 73 | 0 | 0 | 1.0000 | [0.9500, 1.0000] | 1.0000 | [0.9500, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | aws | 61 | 0 | 0 | 1.0000 | [0.9408, 1.0000] | 1.0000 | [0.9408, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | database | 71 | 0 | 0 | 1.0000 | [0.9487, 1.0000] | 1.0000 | [0.9487, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | generic-base64 | 71 | 0 | 0 | 1.0000 | [0.9487, 1.0000] | 1.0000 | [0.9487, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | generic-hex | 89 | 0 | 0 | 1.0000 | [0.9586, 1.0000] | 1.0000 | [0.9586, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | github | 75 | 0 | 0 | 1.0000 | [0.9513, 1.0000] | 1.0000 | [0.9513, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | gitlab | 63 | 0 | 0 | 1.0000 | [0.9425, 1.0000] | 1.0000 | [0.9425, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | google | 74 | 0 | 0 | 1.0000 | [0.9507, 1.0000] | 1.0000 | [0.9507, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | jwt | 68 | 0 | 0 | 1.0000 | [0.9465, 1.0000] | 1.0000 | [0.9465, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | low-entropy | 67 | 0 | 4 | 1.0000 | [0.9458, 1.0000] | 0.9437 | [0.8639, 0.9779] | 0.9710 | — |
| all | Sentinel | loose | npm | 81 | 0 | 0 | 1.0000 | [0.9547, 1.0000] | 1.0000 | [0.9547, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | openai | 72 | 0 | 0 | 1.0000 | [0.9493, 1.0000] | 1.0000 | [0.9493, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | passphrase | 69 | 0 | 0 | 1.0000 | [0.9473, 1.0000] | 1.0000 | [0.9473, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | private-key | 79 | 0 | 0 | 1.0000 | [0.9536, 1.0000] | 1.0000 | [0.9536, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | pypi | 87 | 0 | 0 | 1.0000 | [0.9577, 1.0000] | 1.0000 | [0.9577, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | random-password | 69 | 0 | 1 | 1.0000 | [0.9473, 1.0000] | 0.9857 | [0.9234, 0.9975] | 0.9928 | — |
| all | Sentinel | loose | sendgrid | 88 | 0 | 0 | 1.0000 | [0.9582, 1.0000] | 1.0000 | [0.9582, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | slack | 76 | 0 | 0 | 1.0000 | [0.9519, 1.0000] | 1.0000 | [0.9519, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | stripe | 84 | 0 | 0 | 1.0000 | [0.9563, 1.0000] | 1.0000 | [0.9563, 1.0000] | 1.0000 | — |
| all | Sentinel | loose | telegram | 78 | 0 | 0 | 1.0000 | [0.9531, 1.0000] | 1.0000 | [0.9531, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | aws | 61 | 0 | 0 | 1.0000 | [0.9408, 1.0000] | 1.0000 | [0.9408, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | generic-base64 | 71 | 0 | 0 | 1.0000 | [0.9487, 1.0000] | 1.0000 | [0.9487, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | generic-hex | 89 | 0 | 0 | 1.0000 | [0.9586, 1.0000] | 1.0000 | [0.9586, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | github | 57 | 0 | 18 | 1.0000 | [0.9369, 1.0000] | 0.7600 | [0.6522, 0.8425] | 0.8636 | — |
| all | Sentinel | shared-strict | gitlab | 63 | 0 | 0 | 1.0000 | [0.9425, 1.0000] | 1.0000 | [0.9425, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | google | 74 | 0 | 0 | 1.0000 | [0.9507, 1.0000] | 1.0000 | [0.9507, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | jwt | 68 | 0 | 0 | 1.0000 | [0.9465, 1.0000] | 1.0000 | [0.9465, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | low-entropy | 67 | 0 | 4 | 1.0000 | [0.9458, 1.0000] | 0.9437 | [0.8639, 0.9779] | 0.9710 | — |
| all | Sentinel | shared-strict | npm | 81 | 0 | 0 | 1.0000 | [0.9547, 1.0000] | 1.0000 | [0.9547, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | openai | 72 | 0 | 0 | 1.0000 | [0.9493, 1.0000] | 1.0000 | [0.9493, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | passphrase | 69 | 0 | 0 | 1.0000 | [0.9473, 1.0000] | 1.0000 | [0.9473, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | private-key | 79 | 0 | 0 | 1.0000 | [0.9536, 1.0000] | 1.0000 | [0.9536, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | pypi | 87 | 0 | 0 | 1.0000 | [0.9577, 1.0000] | 1.0000 | [0.9577, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | random-password | 69 | 0 | 1 | 1.0000 | [0.9473, 1.0000] | 0.9857 | [0.9234, 0.9975] | 0.9928 | — |
| all | Sentinel | shared-strict | rule:hardcoded-credential | 0 | 18 | 0 | 0.0000 | [0.0000, 0.1759] | — | — | 0.0000 | — |
| all | Sentinel | shared-strict | sendgrid | 88 | 0 | 0 | 1.0000 | [0.9582, 1.0000] | 1.0000 | [0.9582, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | slack | 76 | 0 | 0 | 1.0000 | [0.9519, 1.0000] | 1.0000 | [0.9519, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | stripe | 84 | 0 | 0 | 1.0000 | [0.9563, 1.0000] | 1.0000 | [0.9563, 1.0000] | 1.0000 | — |
| all | Sentinel | shared-strict | telegram | 78 | 0 | 0 | 1.0000 | [0.9531, 1.0000] | 1.0000 | [0.9531, 1.0000] | 1.0000 | — |
| all | Gitleaks default | strict | anthropic | 0 | 0 | 73 | — | — | 0.0000 | [0.0000, 0.0500] | 0.0000 | — |
| all | Gitleaks default | strict | aws | 58 | 0 | 3 | 1.0000 | [0.9379, 1.0000] | 0.9508 | [0.8651, 0.9831] | 0.9748 | — |
| all | Gitleaks default | strict | database | 0 | 0 | 71 | — | — | 0.0000 | [0.0000, 0.0513] | 0.0000 | — |
| all | Gitleaks default | strict | generic-base64 | 53 | 0 | 18 | 1.0000 | [0.9324, 1.0000] | 0.7465 | [0.6345, 0.8332] | 0.8548 | — |
| all | Gitleaks default | strict | generic-hex | 76 | 0 | 13 | 1.0000 | [0.9519, 1.0000] | 0.8539 | [0.7660, 0.9126] | 0.9212 | — |
| all | Gitleaks default | strict | github | 50 | 0 | 25 | 1.0000 | [0.9287, 1.0000] | 0.6667 | [0.5542, 0.7629] | 0.8000 | — |
| all | Gitleaks default | strict | gitlab | 57 | 0 | 6 | 1.0000 | [0.9369, 1.0000] | 0.9048 | [0.8074, 0.9556] | 0.9500 | — |
| all | Gitleaks default | strict | google | 70 | 0 | 4 | 1.0000 | [0.9480, 1.0000] | 0.9459 | [0.8691, 0.9788] | 0.9722 | — |
| all | Gitleaks default | strict | jwt | 0 | 0 | 68 | — | — | 0.0000 | [0.0000, 0.0535] | 0.0000 | — |
| all | Gitleaks default | strict | low-entropy | 1 | 0 | 70 | 1.0000 | [0.2065, 1.0000] | 0.0141 | [0.0025, 0.0756] | 0.0278 | — |
| all | Gitleaks default | strict | npm | 80 | 0 | 1 | 1.0000 | [0.9542, 1.0000] | 0.9877 | [0.9333, 0.9978] | 0.9938 | — |
| all | Gitleaks default | strict | openai | 0 | 0 | 72 | — | — | 0.0000 | [0.0000, 0.0507] | 0.0000 | — |
| all | Gitleaks default | strict | passphrase | 1 | 0 | 68 | 1.0000 | [0.2065, 1.0000] | 0.0145 | [0.0026, 0.0776] | 0.0286 | — |
| all | Gitleaks default | strict | private-key | 0 | 0 | 79 | — | — | 0.0000 | [0.0000, 0.0464] | 0.0000 | — |
| all | Gitleaks default | strict | pypi | 0 | 0 | 87 | — | — | 0.0000 | [0.0000, 0.0423] | 0.0000 | — |
| all | Gitleaks default | strict | random-password | 0 | 0 | 70 | — | — | 0.0000 | [0.0000, 0.0520] | 0.0000 | — |
| all | Gitleaks default | strict | rule:generic-api-key | 0 | 192 | 0 | 0.0000 | [0.0000, 0.0196] | — | — | 0.0000 | — |
| all | Gitleaks default | strict | rule:hashicorp-tf-password | 0 | 11 | 0 | 0.0000 | [0.0000, 0.2588] | — | — | 0.0000 | — |
| all | Gitleaks default | strict | sendgrid | 84 | 0 | 4 | 1.0000 | [0.9563, 1.0000] | 0.9545 | [0.8889, 0.9822] | 0.9767 | — |
| all | Gitleaks default | strict | slack | 32 | 0 | 44 | 1.0000 | [0.8928, 1.0000] | 0.4211 | [0.3165, 0.5332] | 0.5926 | — |
| all | Gitleaks default | strict | stripe | 78 | 0 | 6 | 1.0000 | [0.9531, 1.0000] | 0.9286 | [0.8528, 0.9669] | 0.9630 | — |
| all | Gitleaks default | strict | telegram | 0 | 0 | 78 | — | — | 0.0000 | [0.0000, 0.0469] | 0.0000 | — |
| all | Gitleaks default | loose | anthropic | 2 | 0 | 71 | 1.0000 | [0.3424, 1.0000] | 0.0274 | [0.0075, 0.0945] | 0.0533 | — |
| all | Gitleaks default | loose | aws | 58 | 0 | 3 | 1.0000 | [0.9379, 1.0000] | 0.9508 | [0.8651, 0.9831] | 0.9748 | — |
| all | Gitleaks default | loose | database | 0 | 0 | 71 | — | — | 0.0000 | [0.0000, 0.0513] | 0.0000 | — |
| all | Gitleaks default | loose | generic-base64 | 53 | 0 | 18 | 1.0000 | [0.9324, 1.0000] | 0.7465 | [0.6345, 0.8332] | 0.8548 | — |
| all | Gitleaks default | loose | generic-hex | 76 | 0 | 13 | 1.0000 | [0.9519, 1.0000] | 0.8539 | [0.7660, 0.9126] | 0.9212 | — |
| all | Gitleaks default | loose | github | 50 | 0 | 25 | 1.0000 | [0.9287, 1.0000] | 0.6667 | [0.5542, 0.7629] | 0.8000 | — |
| all | Gitleaks default | loose | gitlab | 57 | 0 | 6 | 1.0000 | [0.9369, 1.0000] | 0.9048 | [0.8074, 0.9556] | 0.9500 | — |
| all | Gitleaks default | loose | google | 70 | 0 | 4 | 1.0000 | [0.9480, 1.0000] | 0.9459 | [0.8691, 0.9788] | 0.9722 | — |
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
| all | Gitleaks default | shared-strict | google | 70 | 0 | 4 | 1.0000 | [0.9480, 1.0000] | 0.9459 | [0.8691, 0.9788] | 0.9722 | — |
| all | Gitleaks default | shared-strict | jwt | 0 | 0 | 68 | — | — | 0.0000 | [0.0000, 0.0535] | 0.0000 | — |
| all | Gitleaks default | shared-strict | low-entropy | 1 | 0 | 70 | 1.0000 | [0.2065, 1.0000] | 0.0141 | [0.0025, 0.0756] | 0.0278 | — |
| all | Gitleaks default | shared-strict | npm | 80 | 0 | 1 | 1.0000 | [0.9542, 1.0000] | 0.9877 | [0.9333, 0.9978] | 0.9938 | — |
| all | Gitleaks default | shared-strict | openai | 0 | 0 | 72 | — | — | 0.0000 | [0.0000, 0.0507] | 0.0000 | — |
| all | Gitleaks default | shared-strict | passphrase | 1 | 0 | 68 | 1.0000 | [0.2065, 1.0000] | 0.0145 | [0.0026, 0.0776] | 0.0286 | — |
| all | Gitleaks default | shared-strict | private-key | 0 | 0 | 79 | — | — | 0.0000 | [0.0000, 0.0464] | 0.0000 | — |
| all | Gitleaks default | shared-strict | pypi | 0 | 0 | 87 | — | — | 0.0000 | [0.0000, 0.0423] | 0.0000 | — |
| all | Gitleaks default | shared-strict | random-password | 0 | 0 | 70 | — | — | 0.0000 | [0.0000, 0.0520] | 0.0000 | — |
| all | Gitleaks default | shared-strict | rule:generic-api-key | 0 | 192 | 0 | 0.0000 | [0.0000, 0.0196] | — | — | 0.0000 | — |
| all | Gitleaks default | shared-strict | sendgrid | 84 | 0 | 4 | 1.0000 | [0.9563, 1.0000] | 0.9545 | [0.8889, 0.9822] | 0.9767 | — |
| all | Gitleaks default | shared-strict | slack | 32 | 0 | 44 | 1.0000 | [0.8928, 1.0000] | 0.4211 | [0.3165, 0.5332] | 0.5926 | — |
| all | Gitleaks default | shared-strict | stripe | 78 | 0 | 6 | 1.0000 | [0.9531, 1.0000] | 0.9286 | [0.8528, 0.9669] | 0.9630 | — |
| all | Gitleaks default | shared-strict | telegram | 0 | 0 | 78 | — | — | 0.0000 | [0.0000, 0.0469] | 0.0000 | — |
| all | Gitleaks extra | strict | anthropic | 0 | 0 | 73 | — | — | 0.0000 | [0.0000, 0.0500] | 0.0000 | — |
| all | Gitleaks extra | strict | aws | 58 | 0 | 3 | 1.0000 | [0.9379, 1.0000] | 0.9508 | [0.8651, 0.9831] | 0.9748 | — |
| all | Gitleaks extra | strict | database | 0 | 0 | 71 | — | — | 0.0000 | [0.0000, 0.0513] | 0.0000 | — |
| all | Gitleaks extra | strict | generic-base64 | 53 | 0 | 18 | 1.0000 | [0.9324, 1.0000] | 0.7465 | [0.6345, 0.8332] | 0.8548 | — |
| all | Gitleaks extra | strict | generic-hex | 82 | 0 | 7 | 1.0000 | [0.9552, 1.0000] | 0.9213 | [0.8464, 0.9614] | 0.9591 | — |
| all | Gitleaks extra | strict | github | 50 | 0 | 25 | 1.0000 | [0.9287, 1.0000] | 0.6667 | [0.5542, 0.7629] | 0.8000 | — |
| all | Gitleaks extra | strict | gitlab | 57 | 0 | 6 | 1.0000 | [0.9369, 1.0000] | 0.9048 | [0.8074, 0.9556] | 0.9500 | — |
| all | Gitleaks extra | strict | google | 70 | 0 | 4 | 1.0000 | [0.9480, 1.0000] | 0.9459 | [0.8691, 0.9788] | 0.9722 | — |
| all | Gitleaks extra | strict | jwt | 0 | 0 | 68 | — | — | 0.0000 | [0.0000, 0.0535] | 0.0000 | — |
| all | Gitleaks extra | strict | low-entropy | 1 | 0 | 70 | 1.0000 | [0.2065, 1.0000] | 0.0141 | [0.0025, 0.0756] | 0.0278 | — |
| all | Gitleaks extra | strict | npm | 80 | 0 | 1 | 1.0000 | [0.9542, 1.0000] | 0.9877 | [0.9333, 0.9978] | 0.9938 | — |
| all | Gitleaks extra | strict | openai | 0 | 0 | 72 | — | — | 0.0000 | [0.0000, 0.0507] | 0.0000 | — |
| all | Gitleaks extra | strict | passphrase | 1 | 0 | 68 | 1.0000 | [0.2065, 1.0000] | 0.0145 | [0.0026, 0.0776] | 0.0286 | — |
| all | Gitleaks extra | strict | private-key | 0 | 0 | 79 | — | — | 0.0000 | [0.0000, 0.0464] | 0.0000 | — |
| all | Gitleaks extra | strict | pypi | 0 | 0 | 87 | — | — | 0.0000 | [0.0000, 0.0423] | 0.0000 | — |
| all | Gitleaks extra | strict | random-password | 0 | 0 | 70 | — | — | 0.0000 | [0.0000, 0.0520] | 0.0000 | — |
| all | Gitleaks extra | strict | rule:generic-api-key | 0 | 192 | 0 | 0.0000 | [0.0000, 0.0196] | — | — | 0.0000 | — |
| all | Gitleaks extra | strict | rule:hashicorp-tf-password | 0 | 11 | 0 | 0.0000 | [0.0000, 0.2588] | — | — | 0.0000 | — |
| all | Gitleaks extra | strict | sendgrid | 84 | 0 | 4 | 1.0000 | [0.9563, 1.0000] | 0.9545 | [0.8889, 0.9822] | 0.9767 | — |
| all | Gitleaks extra | strict | slack | 32 | 0 | 44 | 1.0000 | [0.8928, 1.0000] | 0.4211 | [0.3165, 0.5332] | 0.5926 | — |
| all | Gitleaks extra | strict | stripe | 78 | 0 | 6 | 1.0000 | [0.9531, 1.0000] | 0.9286 | [0.8528, 0.9669] | 0.9630 | — |
| all | Gitleaks extra | strict | telegram | 74 | 0 | 4 | 1.0000 | [0.9507, 1.0000] | 0.9487 | [0.8754, 0.9799] | 0.9737 | — |
| all | Gitleaks extra | loose | anthropic | 2 | 0 | 71 | 1.0000 | [0.3424, 1.0000] | 0.0274 | [0.0075, 0.0945] | 0.0533 | — |
| all | Gitleaks extra | loose | aws | 58 | 0 | 3 | 1.0000 | [0.9379, 1.0000] | 0.9508 | [0.8651, 0.9831] | 0.9748 | — |
| all | Gitleaks extra | loose | database | 0 | 0 | 71 | — | — | 0.0000 | [0.0000, 0.0513] | 0.0000 | — |
| all | Gitleaks extra | loose | generic-base64 | 53 | 0 | 18 | 1.0000 | [0.9324, 1.0000] | 0.7465 | [0.6345, 0.8332] | 0.8548 | — |
| all | Gitleaks extra | loose | generic-hex | 82 | 0 | 7 | 1.0000 | [0.9552, 1.0000] | 0.9213 | [0.8464, 0.9614] | 0.9591 | — |
| all | Gitleaks extra | loose | github | 50 | 0 | 25 | 1.0000 | [0.9287, 1.0000] | 0.6667 | [0.5542, 0.7629] | 0.8000 | — |
| all | Gitleaks extra | loose | gitlab | 57 | 0 | 6 | 1.0000 | [0.9369, 1.0000] | 0.9048 | [0.8074, 0.9556] | 0.9500 | — |
| all | Gitleaks extra | loose | google | 70 | 0 | 4 | 1.0000 | [0.9480, 1.0000] | 0.9459 | [0.8691, 0.9788] | 0.9722 | — |
| all | Gitleaks extra | loose | jwt | 47 | 0 | 21 | 1.0000 | [0.9244, 1.0000] | 0.6912 | [0.5736, 0.7883] | 0.8174 | — |
| all | Gitleaks extra | loose | low-entropy | 5 | 0 | 66 | 1.0000 | [0.5655, 1.0000] | 0.0704 | [0.0305, 0.1545] | 0.1316 | — |
| all | Gitleaks extra | loose | npm | 80 | 0 | 1 | 1.0000 | [0.9542, 1.0000] | 0.9877 | [0.9333, 0.9978] | 0.9938 | — |
| all | Gitleaks extra | loose | openai | 57 | 0 | 15 | 1.0000 | [0.9369, 1.0000] | 0.7917 | [0.6843, 0.8695] | 0.8837 | — |
| all | Gitleaks extra | loose | passphrase | 4 | 0 | 65 | 1.0000 | [0.5101, 1.0000] | 0.0580 | [0.0228, 0.1398] | 0.1096 | — |
| all | Gitleaks extra | loose | private-key | 0 | 0 | 79 | — | — | 0.0000 | [0.0000, 0.0464] | 0.0000 | — |
| all | Gitleaks extra | loose | pypi | 64 | 0 | 23 | 1.0000 | [0.9434, 1.0000] | 0.7356 | [0.6344, 0.8169] | 0.8477 | — |
| all | Gitleaks extra | loose | random-password | 0 | 0 | 70 | — | — | 0.0000 | [0.0000, 0.0520] | 0.0000 | — |
| all | Gitleaks extra | loose | rule:hashicorp-tf-password | 0 | 4 | 0 | 0.0000 | [0.0000, 0.4899] | — | — | 0.0000 | — |
| all | Gitleaks extra | loose | sendgrid | 84 | 0 | 4 | 1.0000 | [0.9563, 1.0000] | 0.9545 | [0.8889, 0.9822] | 0.9767 | — |
| all | Gitleaks extra | loose | slack | 54 | 0 | 22 | 1.0000 | [0.9336, 1.0000] | 0.7105 | [0.6004, 0.8004] | 0.8308 | — |
| all | Gitleaks extra | loose | stripe | 78 | 0 | 6 | 1.0000 | [0.9531, 1.0000] | 0.9286 | [0.8528, 0.9669] | 0.9630 | — |
| all | Gitleaks extra | loose | telegram | 74 | 0 | 4 | 1.0000 | [0.9507, 1.0000] | 0.9487 | [0.8754, 0.9799] | 0.9737 | — |
| all | Gitleaks extra | shared-strict | aws | 58 | 0 | 3 | 1.0000 | [0.9379, 1.0000] | 0.9508 | [0.8651, 0.9831] | 0.9748 | — |
| all | Gitleaks extra | shared-strict | generic-base64 | 53 | 0 | 18 | 1.0000 | [0.9324, 1.0000] | 0.7465 | [0.6345, 0.8332] | 0.8548 | — |
| all | Gitleaks extra | shared-strict | generic-hex | 82 | 0 | 7 | 1.0000 | [0.9552, 1.0000] | 0.9213 | [0.8464, 0.9614] | 0.9591 | — |
| all | Gitleaks extra | shared-strict | github | 50 | 0 | 25 | 1.0000 | [0.9287, 1.0000] | 0.6667 | [0.5542, 0.7629] | 0.8000 | — |
| all | Gitleaks extra | shared-strict | gitlab | 57 | 0 | 6 | 1.0000 | [0.9369, 1.0000] | 0.9048 | [0.8074, 0.9556] | 0.9500 | — |
| all | Gitleaks extra | shared-strict | google | 70 | 0 | 4 | 1.0000 | [0.9480, 1.0000] | 0.9459 | [0.8691, 0.9788] | 0.9722 | — |
| all | Gitleaks extra | shared-strict | jwt | 0 | 0 | 68 | — | — | 0.0000 | [0.0000, 0.0535] | 0.0000 | — |
| all | Gitleaks extra | shared-strict | low-entropy | 1 | 0 | 70 | 1.0000 | [0.2065, 1.0000] | 0.0141 | [0.0025, 0.0756] | 0.0278 | — |
| all | Gitleaks extra | shared-strict | npm | 80 | 0 | 1 | 1.0000 | [0.9542, 1.0000] | 0.9877 | [0.9333, 0.9978] | 0.9938 | — |
| all | Gitleaks extra | shared-strict | openai | 0 | 0 | 72 | — | — | 0.0000 | [0.0000, 0.0507] | 0.0000 | — |
| all | Gitleaks extra | shared-strict | passphrase | 1 | 0 | 68 | 1.0000 | [0.2065, 1.0000] | 0.0145 | [0.0026, 0.0776] | 0.0286 | — |
| all | Gitleaks extra | shared-strict | private-key | 0 | 0 | 79 | — | — | 0.0000 | [0.0000, 0.0464] | 0.0000 | — |
| all | Gitleaks extra | shared-strict | pypi | 0 | 0 | 87 | — | — | 0.0000 | [0.0000, 0.0423] | 0.0000 | — |
| all | Gitleaks extra | shared-strict | random-password | 0 | 0 | 70 | — | — | 0.0000 | [0.0000, 0.0520] | 0.0000 | — |
| all | Gitleaks extra | shared-strict | rule:generic-api-key | 0 | 192 | 0 | 0.0000 | [0.0000, 0.0196] | — | — | 0.0000 | — |
| all | Gitleaks extra | shared-strict | sendgrid | 84 | 0 | 4 | 1.0000 | [0.9563, 1.0000] | 0.9545 | [0.8889, 0.9822] | 0.9767 | — |
| all | Gitleaks extra | shared-strict | slack | 32 | 0 | 44 | 1.0000 | [0.8928, 1.0000] | 0.4211 | [0.3165, 0.5332] | 0.5926 | — |
| all | Gitleaks extra | shared-strict | stripe | 78 | 0 | 6 | 1.0000 | [0.9531, 1.0000] | 0.9286 | [0.8528, 0.9669] | 0.9630 | — |
| all | Gitleaks extra | shared-strict | telegram | 74 | 0 | 4 | 1.0000 | [0.9507, 1.0000] | 0.9487 | [0.8754, 0.9799] | 0.9737 | — |

## Unsupported by tool

| Tool | Type |
| --- | --- |
| Gitleaks default | anthropic |
| Gitleaks default | database |
| Gitleaks extra | anthropic |
| Gitleaks extra | database |
