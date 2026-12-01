# Strict matching errors

| Tool | Error | File | Line | Type | Category | Cause |
| --- | --- | --- | --- | --- | --- | --- |
| Sentinel | FN | 1001/sample-0002/record.json | 4 | slack | same-line |  |
| Sentinel | FP | 1001/sample-0002/record.json | 4 | rule:hardcoded-credential | same-line |  |
| Sentinel | FN | 1001/sample-0003/record.ts | 2 | low-entropy | javascript |  |
| Sentinel | FN | 1001/sample-0007/record.properties | 4 | pypi | ini |  |
| Sentinel | FP | 1001/sample-0007/record.properties | 4 | rule:hardcoded-credential | ini |  |
| Sentinel | FN | 1001/sample-0009/record.txt | 4 | pypi | plain |  |
| Sentinel | FN | 1001/sample-0010/record.yaml | 1 | sendgrid | yaml |  |
| Sentinel | FP | 1001/sample-0010/record.yaml | 1 | rule:hardcoded-credential | yaml |  |
| Sentinel | FN | 1001/sample-0012/Dockerfile | 4 | passphrase | docker |  |
| Sentinel | FN | 1001/sample-0013/record.json | 1 | github | json |  |
| Sentinel | FP | 1001/sample-0013/record.json | 1 | rule:hardcoded-credential | json |  |
| Sentinel | FN | 1001/sample-0015/record.txt | 2 | sendgrid | plain |  |
| Sentinel | FN | 1001/sample-0016/record.ini | 2 | pypi | crlf |  |
| Sentinel | FP | 1001/sample-0016/record.ini | 2 | rule:hardcoded-credential | crlf |  |
| Sentinel | FN | 1001/sample-0019/record.py | 1 | sendgrid | typed |  |
| Sentinel | FP | 1001/sample-0019/record.py | 1 | rule:hardcoded-credential | typed |  |
| Sentinel | FN | 1001/sample-0020/record.json | 2 | npm | same-line |  |
| Sentinel | FP | 1001/sample-0020/record.json | 2 | rule:hardcoded-credential | same-line |  |
| Sentinel | FN | 1001/sample-0023/record.properties | 3 | passphrase | ini |  |
| Sentinel | FN | 1001/sample-0025/Dockerfile | 2 | passphrase | docker |  |
| Sentinel | FN | 1001/sample-0029/record.yaml | 4 | generic-hex | compose |  |
| Sentinel | FN | 1001/sample-0031/record.yaml | 4 | low-entropy | yaml |  |
| Sentinel | FN | 1001/sample-0032/record.py | 2 | sendgrid | typed |  |
| Sentinel | FP | 1001/sample-0032/record.py | 2 | rule:hardcoded-credential | typed |  |
| Sentinel | FN | 1001/sample-0033/record.sh | 3 | slack | shell |  |
| Sentinel | FP | 1001/sample-0033/record.sh | 3 | rule:hardcoded-credential | shell |  |
| Sentinel | FN | 1001/sample-0036/record.cfg | 3 | sendgrid | ini |  |
| Sentinel | FP | 1001/sample-0036/record.cfg | 3 | rule:hardcoded-credential | ini |  |
| Sentinel | FN | 1001/sample-0037/record.tf | 4 | slack | terraform |  |
| Sentinel | FP | 1001/sample-0037/record.tf | 4 | rule:hardcoded-credential | terraform |  |
| Sentinel | FN | 1001/sample-0039/Dockerfile | 4 | pypi | docker |  |
| Sentinel | FN | 1001/sample-0040/record.json | 3 | low-entropy | same-line |  |
| Sentinel | FN | 1001/sample-0045/Dockerfile | 2 | pypi | docker |  |
| Sentinel | FP | 1001/sample-0045/Dockerfile | 2 | rule:hardcoded-credential | docker |  |
| Sentinel | FN | 1001/sample-0050/record.yaml | 4 | low-entropy | compose |  |
| Sentinel | FN | 1001/sample-0052/record.ts | 3 | pypi | javascript |  |
| Sentinel | FP | 1001/sample-0052/record.ts | 3 | rule:hardcoded-credential | javascript |  |
| Sentinel | FN | 1001/sample-0055/record.json | 1 | sendgrid | same-line |  |
| Sentinel | FN | 1001/sample-0055/record.json | 1 | slack | same-line |  |
| Sentinel | FP | 1001/sample-0055/record.json | 1 | rule:hardcoded-credential | same-line |  |
| Sentinel | FP | 1001/sample-0055/record.json | 1 | rule:hardcoded-credential | same-line |  |
| Sentinel | FN | 1001/sample-0058/record.ts | 1 | sendgrid | javascript |  |
| Sentinel | FP | 1001/sample-0058/record.ts | 1 | rule:hardcoded-credential | javascript |  |
| Sentinel | FN | 1001/sample-0065/record.py | 3 | pypi | comment |  |
| Sentinel | FN | 1001/sample-0067/record.env | 4 | pypi | env |  |
| Sentinel | FP | 1001/sample-0067/record.env | 4 | rule:hardcoded-credential | env |  |
| Sentinel | FN | 1001/sample-0071/record.env | 4 | pypi | cp1251 |  |
| Sentinel | FP | 1001/sample-0071/record.env | 4 | rule:hardcoded-credential | cp1251 |  |
| Sentinel | FN | 1001/sample-0073/record.yaml | 4 | low-entropy | kubernetes |  |
| Sentinel | FN | 1001/sample-0075/record.tf | 2 | low-entropy | terraform |  |
| Sentinel | FN | 1001/sample-0076/Dockerfile | 2 | passphrase | docker |  |
| Sentinel | FN | 1001/sample-0080/record.ini | 2 | sendgrid | crlf |  |
| Sentinel | FP | 1001/sample-0080/record.ini | 2 | rule:hardcoded-credential | crlf |  |
| Sentinel | FN | 1001/sample-0081/record.py | 1 | pypi | typed |  |
| Sentinel | FP | 1001/sample-0081/record.py | 1 | rule:hardcoded-credential | typed |  |
| Sentinel | FN | 1001/sample-0083/record.py | 4 | slack | comment |  |
| Sentinel | FN | 1001/sample-0087/record.env | 3 | passphrase | cp1251 |  |
| Sentinel | FN | 1001/sample-0088/record.yaml | 4 | generic-base64 | compose |  |
| Sentinel | FN | 1001/sample-0089/record.env | 4 | sendgrid | cp1251 |  |
| Sentinel | FP | 1001/sample-0089/record.env | 4 | rule:hardcoded-credential | cp1251 |  |
| Sentinel | FN | 1001/sample-0099/record.env | 3 | passphrase | utf16 |  |
| Sentinel | FN | 1001/sample-0100/record.js | 2 | low-entropy | javascript |  |
| Sentinel | FN | 1001/sample-0101/record.ini | 4 | pypi | ini |  |
| Sentinel | FP | 1001/sample-0101/record.ini | 4 | rule:hardcoded-credential | ini |  |
| Sentinel | FN | 1001/sample-0102/record.tf | 4 | low-entropy | terraform |  |
| Sentinel | FN | 1001/sample-0105/record.json | 4 | generic-hex | same-line |  |
| Sentinel | FN | 1001/sample-0107/record.env | 2 | google | cp1251 |  |
| Sentinel | FP | 1001/sample-0107/record.env | 2 | rule:hardcoded-credential | cp1251 |  |
| Sentinel | FN | 1001/sample-0109/record.env | 1 | slack | cp1251 |  |
| Sentinel | FP | 1001/sample-0109/record.env | 1 | rule:hardcoded-credential | cp1251 |  |
| Sentinel | FN | 1001/sample-0110/record.py | 3 | passphrase | typed |  |
| Sentinel | FN | 1001/sample-0111/Dockerfile | 4 | random-password | docker |  |
| Sentinel | FN | 1001/sample-0112/record.ts | 2 | passphrase | javascript |  |
| Sentinel | FN | 1001/sample-0115/record.txt | 1 | pypi | plain |  |
| Sentinel | FN | 1001/sample-0117/record.tf | 1 | github | terraform |  |
| Sentinel | FP | 1001/sample-0117/record.tf | 1 | rule:hardcoded-credential | terraform |  |
| Sentinel | FN | 1001/sample-0121/record.sh | 3 | generic-hex | shell |  |
| Sentinel | FN | 1001/sample-0124/record.env | 4 | sendgrid | cp1251 |  |
| Sentinel | FN | 1001/sample-0125/Dockerfile | 4 | pypi | docker |  |
| Sentinel | FP | 1001/sample-0125/Dockerfile | 4 | rule:hardcoded-credential | docker |  |
| Sentinel | FN | 1001/sample-0126/record.ini | 4 | generic-hex | crlf |  |
| Sentinel | FN | 1001/sample-0127/record.ini | 1 | pypi | crlf |  |
| Sentinel | FP | 1001/sample-0127/record.ini | 1 | rule:hardcoded-credential | crlf |  |
| Sentinel | FN | 1001/sample-0128/record.txt | 3 | sendgrid | plain |  |
| Sentinel | FN | 1001/sample-0129/record.ini | 2 | npm | crlf |  |
| Sentinel | FP | 1001/sample-0129/record.ini | 2 | rule:hardcoded-credential | crlf |  |
| Sentinel | FN | 1001/sample-0130/record.ts | 2 | npm | javascript |  |
| Sentinel | FP | 1001/sample-0130/record.ts | 2 | rule:hardcoded-credential | javascript |  |
| Sentinel | FN | 1001/sample-0132/record.yaml | 4 | passphrase | compose |  |
| Sentinel | FN | 1001/sample-0133/record.json | 2 | generic-hex | json |  |
| Sentinel | FN | 1001/sample-0135/record.py | 2 | slack | comment |  |
| Sentinel | FN | 1001/sample-0138/record.sh | 4 | sendgrid | shell |  |
| Sentinel | FP | 1001/sample-0138/record.sh | 4 | rule:hardcoded-credential | shell |  |
| Sentinel | FN | 1001/sample-0140/record.env | 3 | low-entropy | env |  |
| Sentinel | FN | 1001/sample-0144/record.tf | 3 | slack | terraform |  |
| Sentinel | FP | 1001/sample-0144/record.tf | 3 | rule:hardcoded-credential | terraform |  |
| Sentinel | FN | 1001/sample-0145/record.sh | 2 | low-entropy | shell |  |
| Sentinel | FN | 1001/sample-0146/record.sh | 4 | sendgrid | shell |  |
| Sentinel | FP | 1001/sample-0146/record.sh | 4 | rule:hardcoded-credential | shell |  |
| Sentinel | FN | 1001/sample-0148/Dockerfile | 4 | slack | docker |  |
| Sentinel | FP | 1001/sample-0148/Dockerfile | 4 | rule:hardcoded-credential | docker |  |
| Sentinel | FN | 1001/sample-0150/record.txt | 4 | npm | plain |  |
| Sentinel | FN | 1001/sample-0151/record.yaml | 3 | slack | yaml |  |
| Sentinel | FP | 1001/sample-0151/record.yaml | 3 | rule:hardcoded-credential | yaml |  |
| Sentinel | FN | 1001/sample-0153/record.env | 3 | passphrase | env |  |
| Sentinel | FN | 1001/sample-0154/record.sh | 1 | npm | shell |  |
| Sentinel | FP | 1001/sample-0154/record.sh | 1 | rule:hardcoded-credential | shell |  |
| Sentinel | FN | 1001/sample-0155/record.yaml | 4 | generic-hex | kubernetes |  |
| Sentinel | FN | 1001/sample-0164/record.yaml | 4 | generic-hex | kubernetes |  |
| Sentinel | FN | 1001/sample-0165/record.json | 2 | npm | same-line |  |
| Sentinel | FP | 1001/sample-0165/record.json | 2 | rule:hardcoded-credential | same-line |  |
| Sentinel | FN | 1001/sample-0167/record.tf | 3 | npm | terraform |  |
| Sentinel | FP | 1001/sample-0167/record.tf | 3 | rule:hardcoded-credential | terraform |  |
| Sentinel | FN | 1001/sample-0170/record.sh | 2 | generic-hex | shell |  |
| Sentinel | FN | 1001/sample-0176/record.json | 4 | generic-hex | json |  |
| Sentinel | FN | 1001/sample-0179/record.yaml | 1 | generic-hex | yaml |  |
| Sentinel | FN | 1001/sample-0180/record.yaml | 3 | pypi | yaml |  |
| Sentinel | FP | 1001/sample-0180/record.yaml | 3 | rule:hardcoded-credential | yaml |  |
| Sentinel | FN | 1001/sample-0182/record.json | 2 | sendgrid | same-line |  |
| Sentinel | FP | 1001/sample-0182/record.json | 2 | rule:hardcoded-credential | same-line |  |
| Sentinel | FN | 1001/sample-0183/record.json | 1 | sendgrid | same-line |  |
| Sentinel | FN | 1001/sample-0183/record.json | 1 | generic-hex | same-line |  |
| Sentinel | FN | 1001/sample-0188/Dockerfile | 1 | passphrase | docker |  |
| Sentinel | FN | 1001/sample-0190/record.yaml | 2 | sendgrid | yaml |  |
| Sentinel | FP | 1001/sample-0190/record.yaml | 2 | rule:hardcoded-credential | yaml |  |
| Sentinel | FN | 1001/sample-0192/record.json | 4 | sendgrid | same-line |  |
| Sentinel | FN | 1001/sample-0197/record.ini | 4 | npm | crlf |  |
| Sentinel | FP | 1001/sample-0197/record.ini | 4 | rule:hardcoded-credential | crlf |  |
| Sentinel | FN | 1001/sample-0198/record.py | 2 | sendgrid | comment |  |
| Sentinel | FN | 1001/sample-0208/record.sh | 1 | passphrase | shell |  |
| Sentinel | FN | 1001/sample-0210/record.ini | 2 | low-entropy | crlf |  |
| Sentinel | FN | 1001/sample-0212/record.yaml | 4 | generic-hex | compose |  |
| Sentinel | FN | 1001/sample-0213/record.yaml | 4 | slack | kubernetes |  |
| Sentinel | FP | 1001/sample-0213/record.yaml | 4 | rule:hardcoded-credential | kubernetes |  |
| Sentinel | FN | 1001/sample-0214/record.yaml | 4 | sendgrid | compose |  |
| Sentinel | FN | 1001/sample-0216/record.yaml | 4 | npm | kubernetes |  |
| Sentinel | FP | 1001/sample-0216/record.yaml | 4 | rule:hardcoded-credential | kubernetes |  |
| Sentinel | FN | 1001/sample-0217/record.env | 2 | pypi | utf16 |  |
| Sentinel | FP | 1001/sample-0217/record.env | 2 | rule:hardcoded-credential | utf16 |  |
| Sentinel | FN | 1001/sample-0219/record.yaml | 2 | npm | yaml |  |
| Sentinel | FP | 1001/sample-0219/record.yaml | 2 | rule:hardcoded-credential | yaml |  |
| Sentinel | FN | 1001/sample-0223/record.yaml | 3 | sendgrid | yaml |  |
| Sentinel | FN | 1001/sample-0230/record.cfg | 2 | pypi | ini |  |
| Sentinel | FP | 1001/sample-0230/record.cfg | 2 | rule:hardcoded-credential | ini |  |
| Sentinel | FN | 1001/sample-0231/record.py | 1 | github | typed |  |
| Sentinel | FP | 1001/sample-0231/record.py | 1 | rule:hardcoded-credential | typed |  |
| Sentinel | FN | 1001/sample-0233/record.yaml | 4 | pypi | kubernetes |  |
| Sentinel | FP | 1001/sample-0233/record.yaml | 4 | rule:hardcoded-credential | kubernetes |  |
| Sentinel | FN | 1001/sample-0234/record.json | 1 | slack | json |  |
| Sentinel | FP | 1001/sample-0234/record.json | 1 | rule:hardcoded-credential | json |  |
| Sentinel | FN | 1001/sample-0235/record.yaml | 1 | generic-hex | yaml |  |
| Sentinel | FN | 1001/sample-0238/record.conf | 4 | npm | ini |  |
| Sentinel | FP | 1001/sample-0238/record.conf | 4 | rule:hardcoded-credential | ini |  |
| Sentinel | FN | 1001/sample-0243/record.ts | 2 | pypi | javascript |  |
| Sentinel | FP | 1001/sample-0243/record.ts | 2 | rule:hardcoded-credential | javascript |  |
| Sentinel | FN | 1001/sample-0244/record.yaml | 4 | low-entropy | kubernetes |  |
| Sentinel | FN | 1001/sample-0246/record.env | 1 | slack | utf16 |  |
| Sentinel | FP | 1001/sample-0246/record.env | 1 | rule:hardcoded-credential | utf16 |  |
| Sentinel | FN | 1001/sample-0249/record.conf | 1 | npm | ini |  |
| Sentinel | FP | 1001/sample-0249/record.conf | 1 | rule:hardcoded-credential | ini |  |
| Sentinel | FN | 1001/sample-0250/record.conf | 2 | generic-hex | ini |  |
| Sentinel | FN | 1001/sample-0251/record.json | 1 | slack | same-line |  |
| Sentinel | FN | 1001/sample-0253/record.env | 4 | pypi | env |  |
| Sentinel | FP | 1001/sample-0253/record.env | 4 | rule:hardcoded-credential | env |  |
| Sentinel | FN | 1001/sample-0255/record.env | 1 | passphrase | cp1251 |  |
| Sentinel | FN | 1001/sample-0256/record.py | 1 | sendgrid | typed |  |
| Sentinel | FP | 1001/sample-0256/record.py | 1 | rule:hardcoded-credential | typed |  |
| Sentinel | FN | 1001/sample-0257/Dockerfile | 4 | npm | docker |  |
| Sentinel | FP | 1001/sample-0257/Dockerfile | 4 | rule:hardcoded-credential | docker |  |
| Sentinel | FN | 1001/sample-0262/record.json | 2 | low-entropy | same-line |  |
| Sentinel | FN | 1001/sample-0263/record.json | 3 | npm | json |  |
| Sentinel | FP | 1001/sample-0263/record.json | 3 | rule:hardcoded-credential | json |  |
| Sentinel | FN | 1001/sample-0267/record.py | 1 | low-entropy | typed |  |
| Sentinel | FN | 1001/sample-0269/record.env | 3 | sendgrid | env |  |
| Sentinel | FP | 1001/sample-0269/record.env | 3 | rule:hardcoded-credential | env |  |
| Sentinel | FN | 1001/sample-0271/record.tf | 4 | sendgrid | terraform |  |
| Sentinel | FP | 1001/sample-0271/record.tf | 4 | rule:hardcoded-credential | terraform |  |
| Sentinel | FN | 1001/sample-0276/record.env | 1 | pypi | utf16 |  |
| Sentinel | FP | 1001/sample-0276/record.env | 1 | rule:hardcoded-credential | utf16 |  |
| Sentinel | FN | 1001/sample-0278/record.py | 2 | generic-hex | typed |  |
| Sentinel | FN | 1001/sample-0279/record.env | 3 | slack | utf16 |  |
| Sentinel | FP | 1001/sample-0279/record.env | 3 | rule:hardcoded-credential | utf16 |  |
| Sentinel | FN | 1001/sample-0280/record.sh | 1 | slack | shell |  |
| Sentinel | FP | 1001/sample-0280/record.sh | 1 | rule:hardcoded-credential | shell |  |
| Sentinel | FN | 1002/sample-0001/record.ini | 4 | sendgrid | ini |  |
| Sentinel | FP | 1002/sample-0001/record.ini | 4 | rule:hardcoded-credential | ini |  |
| Sentinel | FN | 1002/sample-0006/record.yaml | 2 | npm | yaml |  |
| Sentinel | FP | 1002/sample-0006/record.yaml | 2 | rule:hardcoded-credential | yaml |  |
| Sentinel | FN | 1002/sample-0007/Dockerfile | 3 | npm | docker |  |
| Sentinel | FN | 1002/sample-0010/record.tf | 1 | npm | terraform |  |
| Sentinel | FP | 1002/sample-0010/record.tf | 1 | rule:hardcoded-credential | terraform |  |
| Sentinel | FN | 1002/sample-0013/record.json | 4 | slack | same-line |  |
| Sentinel | FP | 1002/sample-0013/record.json | 4 | rule:hardcoded-credential | same-line |  |
| Sentinel | FN | 1002/sample-0014/record.tf | 3 | sendgrid | terraform |  |
| Sentinel | FP | 1002/sample-0014/record.tf | 3 | rule:hardcoded-credential | terraform |  |
| Sentinel | FN | 1002/sample-0015/record.py | 2 | sendgrid | typed |  |
| Sentinel | FP | 1002/sample-0015/record.py | 2 | rule:hardcoded-credential | typed |  |
| Sentinel | FN | 1002/sample-0019/record.sh | 2 | passphrase | shell |  |
| Sentinel | FN | 1002/sample-0020/record.json | 3 | npm | same-line |  |
| Sentinel | FP | 1002/sample-0020/record.json | 3 | rule:hardcoded-credential | same-line |  |
| Sentinel | FN | 1002/sample-0021/record.env | 4 | sendgrid | cp1251 |  |
| Sentinel | FP | 1002/sample-0021/record.env | 4 | rule:hardcoded-credential | cp1251 |  |
| Sentinel | FN | 1002/sample-0024/record.py | 4 | generic-hex | typed |  |
| Sentinel | FN | 1002/sample-0026/record.py | 3 | npm | comment |  |
| Sentinel | FN | 1002/sample-0028/record.yaml | 4 | passphrase | yaml |  |
| Sentinel | FN | 1002/sample-0030/record.yaml | 4 | low-entropy | kubernetes |  |
| Sentinel | FN | 1002/sample-0032/record.json | 2 | random-password | same-line |  |
| Sentinel | FN | 1002/sample-0034/record.json | 3 | sendgrid | same-line |  |
| Sentinel | FP | 1002/sample-0034/record.json | 3 | rule:hardcoded-credential | same-line |  |
| Sentinel | FN | 1002/sample-0036/record.yaml | 4 | npm | compose |  |
| Sentinel | FN | 1002/sample-0038/record.yaml | 4 | npm | kubernetes |  |
| Sentinel | FP | 1002/sample-0038/record.yaml | 4 | rule:hardcoded-credential | kubernetes |  |
| Sentinel | FN | 1002/sample-0041/record.yaml | 4 | sendgrid | kubernetes |  |
| Sentinel | FP | 1002/sample-0041/record.yaml | 4 | rule:hardcoded-credential | kubernetes |  |
| Sentinel | FN | 1002/sample-0042/record.json | 3 | passphrase | json |  |
| Sentinel | FN | 1002/sample-0043/record.env | 4 | sendgrid | cp1251 |  |
| Sentinel | FP | 1002/sample-0043/record.env | 4 | rule:hardcoded-credential | cp1251 |  |
| Sentinel | FN | 1002/sample-0045/record.txt | 1 | pypi | plain |  |
| Sentinel | FN | 1002/sample-0048/record.cfg | 4 | pypi | ini |  |
| Sentinel | FP | 1002/sample-0048/record.cfg | 4 | rule:hardcoded-credential | ini |  |
| Sentinel | FN | 1002/sample-0050/record.tf | 1 | low-entropy | terraform |  |
| Sentinel | FN | 1002/sample-0053/record.py | 3 | slack | comment |  |
| Sentinel | FN | 1002/sample-0056/record.conf | 3 | sendgrid | ini |  |
| Sentinel | FP | 1002/sample-0056/record.conf | 3 | rule:hardcoded-credential | ini |  |
| Sentinel | FN | 1002/sample-0058/Dockerfile | 4 | pypi | docker |  |
| Sentinel | FP | 1002/sample-0058/Dockerfile | 4 | rule:hardcoded-credential | docker |  |
| Sentinel | FN | 1002/sample-0059/Dockerfile | 3 | npm | docker |  |
| Sentinel | FN | 1002/sample-0062/record.json | 3 | npm | same-line |  |
| Sentinel | FP | 1002/sample-0062/record.json | 3 | rule:hardcoded-credential | same-line |  |
| Sentinel | FN | 1002/sample-0064/record.json | 1 | npm | same-line |  |
| Sentinel | FP | 1002/sample-0064/record.json | 1 | rule:hardcoded-credential | same-line |  |
| Sentinel | FN | 1002/sample-0068/record.sh | 4 | passphrase | shell |  |
| Sentinel | FN | 1002/sample-0070/record.json | 3 | low-entropy | same-line |  |
| Sentinel | FN | 1002/sample-0072/record.yaml | 4 | sendgrid | compose |  |
| Sentinel | FN | 1002/sample-0073/record.txt | 2 | sendgrid | plain |  |
| Sentinel | FN | 1002/sample-0074/record.txt | 3 | npm | plain |  |
| Sentinel | FN | 1002/sample-0076/record.sh | 1 | generic-hex | shell |  |
| Sentinel | FN | 1002/sample-0077/record.env | 2 | sendgrid | env |  |
| Sentinel | FN | 1002/sample-0078/Dockerfile | 3 | slack | docker |  |
| Sentinel | FN | 1002/sample-0080/record.sh | 4 | npm | shell |  |
| Sentinel | FP | 1002/sample-0080/record.sh | 4 | rule:hardcoded-credential | shell |  |
| Sentinel | FN | 1002/sample-0085/record.env | 4 | slack | utf16 |  |
| Sentinel | FP | 1002/sample-0085/record.env | 4 | rule:hardcoded-credential | utf16 |  |
| Sentinel | FN | 1002/sample-0087/record.yaml | 2 | low-entropy | yaml |  |
| Sentinel | FN | 1002/sample-0089/record.json | 1 | generic-hex | json |  |
| Sentinel | FN | 1002/sample-0090/record.yaml | 4 | slack | compose |  |
| Sentinel | FN | 1002/sample-0092/record.ini | 2 | low-entropy | crlf |  |
| Sentinel | FN | 1002/sample-0096/record.yaml | 3 | generic-hex | yaml |  |
| Sentinel | FN | 1002/sample-0097/record.tf | 3 | pypi | terraform |  |
| Sentinel | FP | 1002/sample-0097/record.tf | 3 | rule:hardcoded-credential | terraform |  |
| Sentinel | FN | 1002/sample-0098/record.yaml | 4 | passphrase | kubernetes |  |
| Sentinel | FN | 1002/sample-0100/record.sh | 3 | generic-hex | shell |  |
| Sentinel | FN | 1002/sample-0105/record.json | 4 | pypi | json |  |
| Sentinel | FP | 1002/sample-0105/record.json | 4 | rule:hardcoded-credential | json |  |
| Sentinel | FN | 1002/sample-0109/record.ini | 2 | generic-hex | ini |  |
| Sentinel | FN | 1002/sample-0112/record.env | 3 | sendgrid | env |  |
| Sentinel | FN | 1002/sample-0113/record.py | 4 | passphrase | typed |  |
| Sentinel | FN | 1002/sample-0114/record.js | 1 | slack | javascript |  |
| Sentinel | FP | 1002/sample-0114/record.js | 1 | rule:hardcoded-credential | javascript |  |
| Sentinel | FN | 1002/sample-0117/record.env | 1 | slack | cp1251 |  |
| Sentinel | FP | 1002/sample-0117/record.env | 1 | rule:hardcoded-credential | cp1251 |  |
| Sentinel | FN | 1002/sample-0119/record.ini | 2 | npm | crlf |  |
| Sentinel | FP | 1002/sample-0119/record.ini | 2 | rule:hardcoded-credential | crlf |  |
| Sentinel | FN | 1002/sample-0121/record.sh | 1 | github | shell |  |
| Sentinel | FP | 1002/sample-0121/record.sh | 1 | rule:hardcoded-credential | shell |  |
| Sentinel | FN | 1002/sample-0123/record.txt | 3 | slack | plain |  |
| Sentinel | FN | 1002/sample-0126/record.sh | 1 | pypi | shell |  |
| Sentinel | FP | 1002/sample-0126/record.sh | 1 | rule:hardcoded-credential | shell |  |
| Sentinel | FN | 1002/sample-0129/record.py | 4 | low-entropy | typed |  |
| Sentinel | FN | 1002/sample-0131/record.env | 1 | pypi | utf16 |  |
| Sentinel | FP | 1002/sample-0131/record.env | 1 | rule:hardcoded-credential | utf16 |  |
| Sentinel | FN | 1002/sample-0132/Dockerfile | 1 | generic-hex | docker |  |
| Sentinel | FN | 1002/sample-0137/record.ini | 2 | passphrase | crlf |  |
| Sentinel | FN | 1002/sample-0138/record.ts | 1 | pypi | javascript |  |
| Sentinel | FP | 1002/sample-0138/record.ts | 1 | rule:hardcoded-credential | javascript |  |
| Sentinel | FN | 1002/sample-0139/Dockerfile | 4 | github | docker |  |
| Sentinel | FN | 1002/sample-0141/record.json | 1 | npm | json |  |
| Sentinel | FP | 1002/sample-0141/record.json | 1 | rule:hardcoded-credential | json |  |
| Sentinel | FN | 1002/sample-0142/record.conf | 3 | low-entropy | ini |  |
| Sentinel | FN | 1002/sample-0146/record.env | 2 | passphrase | utf16 |  |
| Sentinel | FN | 1002/sample-0148/record.yaml | 4 | generic-hex | kubernetes |  |
| Sentinel | FN | 1002/sample-0151/record.sh | 4 | generic-hex | shell |  |
| Sentinel | FN | 1002/sample-0153/record.yaml | 4 | passphrase | kubernetes |  |
| Sentinel | FN | 1002/sample-0159/record.json | 4 | passphrase | same-line |  |
| Sentinel | FN | 1002/sample-0160/record.cfg | 1 | low-entropy | ini |  |
| Sentinel | FN | 1002/sample-0162/record.txt | 1 | npm | plain |  |
| Sentinel | FN | 1002/sample-0163/record.env | 1 | npm | utf16 |  |
| Sentinel | FP | 1002/sample-0163/record.env | 1 | rule:hardcoded-credential | utf16 |  |
| Sentinel | FN | 1002/sample-0165/Dockerfile | 1 | generic-base64 | docker |  |
| Sentinel | FN | 1002/sample-0170/Dockerfile | 3 | generic-hex | docker |  |
| Sentinel | FN | 1002/sample-0174/record.yaml | 4 | passphrase | compose |  |
| Sentinel | FN | 1002/sample-0175/record.json | 1 | github | json |  |
| Sentinel | FP | 1002/sample-0175/record.json | 1 | rule:hardcoded-credential | json |  |
| Sentinel | FN | 1002/sample-0179/record.js | 3 | npm | javascript |  |
| Sentinel | FP | 1002/sample-0179/record.js | 3 | rule:hardcoded-credential | javascript |  |
| Sentinel | FN | 1002/sample-0180/record.txt | 4 | sendgrid | plain |  |
| Sentinel | FN | 1002/sample-0187/record.ts | 4 | sendgrid | javascript |  |
| Sentinel | FP | 1002/sample-0187/record.ts | 4 | rule:hardcoded-credential | javascript |  |
| Sentinel | FN | 1002/sample-0189/record.env | 4 | slack | cp1251 |  |
| Sentinel | FP | 1002/sample-0189/record.env | 4 | rule:hardcoded-credential | cp1251 |  |
| Sentinel | FN | 1002/sample-0190/record.json | 1 | npm | json |  |
| Sentinel | FP | 1002/sample-0190/record.json | 1 | rule:hardcoded-credential | json |  |
| Sentinel | FN | 1002/sample-0192/record.txt | 3 | slack | plain |  |
| Sentinel | FN | 1002/sample-0194/record.env | 4 | low-entropy | env |  |
| Sentinel | FN | 1002/sample-0197/record.txt | 2 | slack | plain |  |
| Sentinel | FN | 1002/sample-0199/record.ini | 4 | low-entropy | crlf |  |
| Sentinel | FN | 1002/sample-0200/record.yaml | 4 | github | kubernetes |  |
| Sentinel | FP | 1002/sample-0200/record.yaml | 4 | rule:hardcoded-credential | kubernetes |  |
| Sentinel | FN | 1002/sample-0201/record.tf | 4 | sendgrid | terraform |  |
| Sentinel | FP | 1002/sample-0201/record.tf | 4 | rule:hardcoded-credential | terraform |  |
| Sentinel | FN | 1002/sample-0205/record.yaml | 1 | pypi | yaml |  |
| Sentinel | FP | 1002/sample-0205/record.yaml | 1 | rule:hardcoded-credential | yaml |  |
| Sentinel | FN | 1002/sample-0211/record.json | 4 | pypi | same-line |  |
| Sentinel | FP | 1002/sample-0211/record.json | 4 | rule:hardcoded-credential | same-line |  |
| Sentinel | FN | 1002/sample-0212/record.json | 4 | sendgrid | same-line |  |
| Sentinel | FN | 1002/sample-0214/record.yaml | 4 | sendgrid | kubernetes |  |
| Sentinel | FP | 1002/sample-0214/record.yaml | 4 | rule:hardcoded-credential | kubernetes |  |
| Sentinel | FN | 1002/sample-0217/record.ini | 3 | npm | crlf |  |
| Sentinel | FP | 1002/sample-0217/record.ini | 3 | rule:hardcoded-credential | crlf |  |
| Sentinel | FN | 1002/sample-0220/Dockerfile | 1 | slack | docker |  |
| Sentinel | FP | 1002/sample-0220/Dockerfile | 1 | rule:hardcoded-credential | docker |  |
| Sentinel | FN | 1002/sample-0224/record.yaml | 4 | github | kubernetes |  |
| Sentinel | FP | 1002/sample-0224/record.yaml | 4 | rule:hardcoded-credential | kubernetes |  |
| Sentinel | FN | 1002/sample-0228/record.yaml | 4 | npm | compose |  |
| Sentinel | FN | 1002/sample-0232/record.tf | 1 | generic-hex | terraform |  |
| Sentinel | FN | 1002/sample-0234/record.json | 1 | sendgrid | json |  |
| Sentinel | FP | 1002/sample-0234/record.json | 1 | rule:hardcoded-credential | json |  |
| Sentinel | FN | 1002/sample-0235/record.yaml | 2 | passphrase | yaml |  |
| Sentinel | FN | 1002/sample-0240/record.py | 2 | slack | typed |  |
| Sentinel | FP | 1002/sample-0240/record.py | 2 | rule:hardcoded-credential | typed |  |
| Sentinel | FN | 1002/sample-0241/Dockerfile | 1 | passphrase | docker |  |
| Sentinel | FN | 1002/sample-0242/record.env | 3 | generic-hex | cp1251 |  |
| Sentinel | FN | 1002/sample-0248/record.sh | 2 | passphrase | shell |  |
| Sentinel | FN | 1002/sample-0256/record.env | 3 | low-entropy | cp1251 |  |
| Sentinel | FN | 1002/sample-0257/record.py | 2 | npm | typed |  |
| Sentinel | FP | 1002/sample-0257/record.py | 2 | rule:hardcoded-credential | typed |  |
| Sentinel | FN | 1002/sample-0261/record.yaml | 4 | npm | kubernetes |  |
| Sentinel | FP | 1002/sample-0261/record.yaml | 4 | rule:hardcoded-credential | kubernetes |  |
| Sentinel | FN | 1002/sample-0265/record.tf | 3 | generic-hex | terraform |  |
| Sentinel | FN | 1002/sample-0266/record.py | 2 | pypi | typed |  |
| Sentinel | FP | 1002/sample-0266/record.py | 2 | rule:hardcoded-credential | typed |  |
| Sentinel | FN | 1002/sample-0269/record.env | 1 | passphrase | cp1251 |  |
| Sentinel | FN | 1002/sample-0271/Dockerfile | 2 | low-entropy | docker |  |
| Sentinel | FN | 1002/sample-0275/record.yaml | 4 | sendgrid | kubernetes |  |
| Sentinel | FP | 1002/sample-0275/record.yaml | 4 | rule:hardcoded-credential | kubernetes |  |
| Sentinel | FN | 1002/sample-0276/record.env | 1 | pypi | env |  |
| Sentinel | FP | 1002/sample-0276/record.env | 1 | rule:hardcoded-credential | env |  |
| Sentinel | FN | 1002/sample-0278/record.yaml | 4 | generic-hex | kubernetes |  |
| Sentinel | FN | 1002/sample-0280/record.yaml | 4 | pypi | kubernetes |  |
| Sentinel | FP | 1002/sample-0280/record.yaml | 4 | rule:hardcoded-credential | kubernetes |  |
| Sentinel | FN | 1003/sample-0000/record.yaml | 4 | generic-hex | kubernetes |  |
| Sentinel | FN | 1003/sample-0002/record.yaml | 4 | sendgrid | compose |  |
| Sentinel | FN | 1003/sample-0005/record.env | 4 | generic-hex | utf16 |  |
| Sentinel | FN | 1003/sample-0010/record.env | 3 | slack | utf16 |  |
| Sentinel | FP | 1003/sample-0010/record.env | 3 | rule:hardcoded-credential | utf16 |  |
| Sentinel | FN | 1003/sample-0012/record.ini | 4 | generic-hex | crlf |  |
| Sentinel | FN | 1003/sample-0014/record.cfg | 4 | low-entropy | ini |  |
| Sentinel | FN | 1003/sample-0020/record.env | 3 | sendgrid | cp1251 |  |
| Sentinel | FP | 1003/sample-0020/record.env | 3 | rule:hardcoded-credential | cp1251 |  |
| Sentinel | FN | 1003/sample-0023/record.json | 4 | passphrase | json |  |
| Sentinel | FN | 1003/sample-0024/record.js | 3 | npm | javascript |  |
| Sentinel | FP | 1003/sample-0024/record.js | 3 | rule:hardcoded-credential | javascript |  |
| Sentinel | FN | 1003/sample-0026/record.tf | 4 | github | terraform |  |
| Sentinel | FP | 1003/sample-0026/record.tf | 4 | rule:hardcoded-credential | terraform |  |
| Sentinel | FN | 1003/sample-0033/record.js | 2 | npm | javascript |  |
| Sentinel | FP | 1003/sample-0033/record.js | 2 | rule:hardcoded-credential | javascript |  |
| Sentinel | FN | 1003/sample-0036/Dockerfile | 1 | npm | docker |  |
| Sentinel | FP | 1003/sample-0036/Dockerfile | 1 | rule:hardcoded-credential | docker |  |
| Sentinel | FN | 1003/sample-0038/record.env | 2 | sendgrid | env |  |
| Sentinel | FP | 1003/sample-0038/record.env | 2 | rule:hardcoded-credential | env |  |
| Sentinel | FN | 1003/sample-0040/record.yaml | 4 | low-entropy | compose |  |
| Sentinel | FN | 1003/sample-0047/Dockerfile | 4 | pypi | docker |  |
| Sentinel | FN | 1003/sample-0051/record.sh | 1 | sendgrid | shell |  |
| Sentinel | FP | 1003/sample-0051/record.sh | 1 | rule:hardcoded-credential | shell |  |
| Sentinel | FN | 1003/sample-0056/record.json | 4 | pypi | same-line |  |
| Sentinel | FP | 1003/sample-0056/record.json | 4 | rule:hardcoded-credential | same-line |  |
| Sentinel | FN | 1003/sample-0059/record.ini | 4 | passphrase | crlf |  |
| Sentinel | FN | 1003/sample-0060/record.py | 1 | passphrase | typed |  |
| Sentinel | FN | 1003/sample-0064/record.yaml | 4 | random-password | compose |  |
| Sentinel | FN | 1003/sample-0065/record.js | 3 | generic-hex | javascript |  |
| Sentinel | FN | 1003/sample-0067/record.json | 1 | passphrase | json |  |
| Sentinel | FN | 1003/sample-0069/Dockerfile | 3 | slack | docker |  |
| Sentinel | FP | 1003/sample-0069/Dockerfile | 3 | rule:hardcoded-credential | docker |  |
| Sentinel | FN | 1003/sample-0070/record.env | 1 | generic-hex | cp1251 |  |
| Sentinel | FN | 1003/sample-0071/record.py | 2 | npm | typed |  |
| Sentinel | FP | 1003/sample-0071/record.py | 2 | rule:hardcoded-credential | typed |  |
| Sentinel | FN | 1003/sample-0074/record.yaml | 4 | slack | compose |  |
| Sentinel | FN | 1003/sample-0080/record.py | 2 | pypi | comment |  |
| Sentinel | FN | 1003/sample-0081/record.tf | 1 | slack | terraform |  |
| Sentinel | FP | 1003/sample-0081/record.tf | 1 | rule:hardcoded-credential | terraform |  |
| Sentinel | FN | 1003/sample-0082/record.yaml | 4 | pypi | kubernetes |  |
| Sentinel | FP | 1003/sample-0082/record.yaml | 4 | rule:hardcoded-credential | kubernetes |  |
| Sentinel | FN | 1003/sample-0084/record.yaml | 4 | passphrase | kubernetes |  |
| Sentinel | FN | 1003/sample-0085/record.yaml | 3 | npm | yaml |  |
| Sentinel | FP | 1003/sample-0085/record.yaml | 3 | rule:hardcoded-credential | yaml |  |
| Sentinel | FN | 1003/sample-0087/record.sh | 4 | pypi | shell |  |
| Sentinel | FP | 1003/sample-0087/record.sh | 4 | rule:hardcoded-credential | shell |  |
| Sentinel | FN | 1003/sample-0089/record.tf | 2 | sendgrid | terraform |  |
| Sentinel | FP | 1003/sample-0089/record.tf | 2 | rule:hardcoded-credential | terraform |  |
| Sentinel | FN | 1003/sample-0093/record.yaml | 1 | low-entropy | yaml |  |
| Sentinel | FN | 1003/sample-0095/record.json | 2 | sendgrid | json |  |
| Sentinel | FN | 1003/sample-0098/record.ini | 3 | generic-hex | crlf |  |
| Sentinel | FN | 1003/sample-0101/record.yaml | 4 | github | compose |  |
| Sentinel | FN | 1003/sample-0102/record.sh | 4 | passphrase | shell |  |
| Sentinel | FN | 1003/sample-0103/record.yaml | 4 | npm | yaml |  |
| Sentinel | FP | 1003/sample-0103/record.yaml | 4 | rule:hardcoded-credential | yaml |  |
| Sentinel | FN | 1003/sample-0104/record.yaml | 2 | generic-hex | yaml |  |
| Sentinel | FN | 1003/sample-0106/record.tf | 2 | npm | terraform |  |
| Sentinel | FP | 1003/sample-0106/record.tf | 2 | rule:hardcoded-credential | terraform |  |
| Sentinel | FN | 1003/sample-0107/record.sh | 3 | low-entropy | shell |  |
| Sentinel | FN | 1003/sample-0108/record.json | 3 | npm | same-line |  |
| Sentinel | FN | 1003/sample-0110/record.tf | 2 | passphrase | terraform |  |
| Sentinel | FN | 1003/sample-0112/record.py | 2 | npm | typed |  |
| Sentinel | FP | 1003/sample-0112/record.py | 2 | rule:hardcoded-credential | typed |  |
| Sentinel | FN | 1003/sample-0114/record.json | 3 | sendgrid | json |  |
| Sentinel | FN | 1003/sample-0115/record.yaml | 1 | generic-hex | yaml |  |
| Sentinel | FN | 1003/sample-0118/record.env | 1 | low-entropy | env |  |
| Sentinel | FN | 1003/sample-0119/record.yaml | 4 | npm | kubernetes |  |
| Sentinel | FP | 1003/sample-0119/record.yaml | 4 | rule:hardcoded-credential | kubernetes |  |
| Sentinel | FN | 1003/sample-0121/record.env | 2 | npm | cp1251 |  |
| Sentinel | FP | 1003/sample-0121/record.env | 2 | rule:hardcoded-credential | cp1251 |  |
| Sentinel | FN | 1003/sample-0124/record.js | 4 | slack | javascript |  |
| Sentinel | FP | 1003/sample-0124/record.js | 4 | rule:hardcoded-credential | javascript |  |
| Sentinel | FN | 1003/sample-0127/Dockerfile | 4 | pypi | docker |  |
| Sentinel | FP | 1003/sample-0127/Dockerfile | 4 | rule:hardcoded-credential | docker |  |
| Sentinel | FN | 1003/sample-0128/record.py | 3 | npm | comment |  |
| Sentinel | FN | 1003/sample-0130/record.json | 2 | generic-hex | same-line |  |
| Sentinel | FN | 1003/sample-0131/record.env | 1 | passphrase | utf16 |  |
| Sentinel | FN | 1003/sample-0132/record.ini | 4 | generic-hex | crlf |  |
| Sentinel | FN | 1003/sample-0136/record.ts | 1 | pypi | javascript |  |
| Sentinel | FP | 1003/sample-0136/record.ts | 1 | rule:hardcoded-credential | javascript |  |
| Sentinel | FN | 1003/sample-0139/record.yaml | 4 | passphrase | compose |  |
| Sentinel | FN | 1003/sample-0140/record.yaml | 4 | sendgrid | yaml |  |
| Sentinel | FP | 1003/sample-0140/record.yaml | 4 | rule:hardcoded-credential | yaml |  |
| Sentinel | FN | 1003/sample-0142/record.ts | 1 | low-entropy | javascript |  |
| Sentinel | FN | 1003/sample-0143/record.yaml | 4 | npm | yaml |  |
| Sentinel | FP | 1003/sample-0143/record.yaml | 4 | rule:hardcoded-credential | yaml |  |
| Sentinel | FN | 1003/sample-0144/record.js | 2 | low-entropy | javascript |  |
| Sentinel | FN | 1003/sample-0147/record.ini | 2 | slack | crlf |  |
| Sentinel | FP | 1003/sample-0147/record.ini | 2 | rule:hardcoded-credential | crlf |  |
| Sentinel | FN | 1003/sample-0148/record.py | 3 | npm | comment |  |
| Sentinel | FN | 1003/sample-0152/Dockerfile | 1 | generic-base64 | docker |  |
| Sentinel | FN | 1003/sample-0154/record.env | 2 | pypi | utf16 |  |
| Sentinel | FP | 1003/sample-0154/record.env | 2 | rule:hardcoded-credential | utf16 |  |
| Sentinel | FN | 1003/sample-0156/record.ini | 2 | npm | crlf |  |
| Sentinel | FP | 1003/sample-0156/record.ini | 2 | rule:hardcoded-credential | crlf |  |
| Sentinel | FN | 1003/sample-0168/Dockerfile | 2 | generic-hex | docker |  |
| Sentinel | FN | 1003/sample-0170/record.json | 4 | low-entropy | json |  |
| Sentinel | FN | 1003/sample-0173/record.env | 2 | slack | utf16 |  |
| Sentinel | FP | 1003/sample-0173/record.env | 2 | rule:hardcoded-credential | utf16 |  |
| Sentinel | FN | 1003/sample-0178/record.env | 4 | generic-hex | cp1251 |  |
| Sentinel | FN | 1003/sample-0179/record.sh | 4 | low-entropy | shell |  |
| Sentinel | FN | 1003/sample-0181/record.json | 4 | pypi | same-line |  |
| Sentinel | FP | 1003/sample-0181/record.json | 4 | rule:hardcoded-credential | same-line |  |
| Sentinel | FN | 1003/sample-0187/record.ini | 1 | generic-hex | ini |  |
| Sentinel | FN | 1003/sample-0189/record.yaml | 4 | passphrase | compose |  |
| Sentinel | FN | 1003/sample-0190/record.ini | 3 | sendgrid | crlf |  |
| Sentinel | FP | 1003/sample-0190/record.ini | 3 | rule:hardcoded-credential | crlf |  |
| Sentinel | FN | 1003/sample-0191/record.env | 1 | sendgrid | utf16 |  |
| Sentinel | FN | 1003/sample-0192/record.txt | 1 | slack | plain |  |
| Sentinel | FN | 1003/sample-0196/record.sh | 1 | slack | shell |  |
| Sentinel | FP | 1003/sample-0196/record.sh | 1 | rule:hardcoded-credential | shell |  |
| Sentinel | FN | 1003/sample-0199/record.tf | 3 | passphrase | terraform |  |
| Sentinel | FN | 1003/sample-0200/record.yaml | 4 | low-entropy | compose |  |
| Sentinel | FN | 1003/sample-0206/record.yaml | 3 | generic-hex | yaml |  |
| Sentinel | FN | 1003/sample-0207/record.properties | 3 | low-entropy | ini |  |
| Sentinel | FN | 1003/sample-0208/record.ts | 1 | low-entropy | javascript |  |
| Sentinel | FN | 1003/sample-0209/record.env | 2 | generic-hex | env |  |
| Sentinel | FN | 1003/sample-0210/record.yaml | 1 | npm | yaml |  |
| Sentinel | FP | 1003/sample-0210/record.yaml | 1 | rule:hardcoded-credential | yaml |  |
| Sentinel | FN | 1003/sample-0214/record.yaml | 4 | generic-hex | compose |  |
| Sentinel | FN | 1003/sample-0215/record.env | 2 | sendgrid | utf16 |  |
| Sentinel | FP | 1003/sample-0215/record.env | 2 | rule:hardcoded-credential | utf16 |  |
| Sentinel | FN | 1003/sample-0221/record.yaml | 4 | npm | compose |  |
| Sentinel | FN | 1003/sample-0223/record.tf | 3 | pypi | terraform |  |
| Sentinel | FP | 1003/sample-0223/record.tf | 3 | rule:hardcoded-credential | terraform |  |
| Sentinel | FN | 1003/sample-0224/record.sh | 2 | npm | shell |  |
| Sentinel | FP | 1003/sample-0224/record.sh | 2 | rule:hardcoded-credential | shell |  |
| Sentinel | FN | 1003/sample-0226/record.env | 3 | generic-hex | env |  |
| Sentinel | FN | 1003/sample-0229/record.properties | 4 | pypi | ini |  |
| Sentinel | FP | 1003/sample-0229/record.properties | 4 | rule:hardcoded-credential | ini |  |
| Sentinel | FN | 1003/sample-0233/record.yaml | 1 | slack | yaml |  |
| Sentinel | FP | 1003/sample-0233/record.yaml | 1 | rule:hardcoded-credential | yaml |  |
| Sentinel | FN | 1003/sample-0234/record.env | 4 | low-entropy | env |  |
| Sentinel | FN | 1003/sample-0236/record.env | 4 | low-entropy | cp1251 |  |
| Sentinel | FN | 1003/sample-0239/record.env | 1 | pypi | cp1251 |  |
| Sentinel | FP | 1003/sample-0239/record.env | 1 | rule:hardcoded-credential | cp1251 |  |
| Sentinel | FN | 1003/sample-0243/record.yaml | 4 | low-entropy | kubernetes |  |
| Sentinel | FN | 1003/sample-0248/record.yaml | 2 | generic-hex | yaml |  |
| Sentinel | FN | 1003/sample-0249/record.json | 2 | slack | json |  |
| Sentinel | FP | 1003/sample-0249/record.json | 2 | rule:hardcoded-credential | json |  |
| Sentinel | FN | 1003/sample-0252/record.json | 2 | sendgrid | json |  |
| Sentinel | FP | 1003/sample-0252/record.json | 2 | rule:hardcoded-credential | json |  |
| Sentinel | FN | 1003/sample-0259/record.env | 2 | slack | utf16 |  |
| Sentinel | FP | 1003/sample-0259/record.env | 2 | rule:hardcoded-credential | utf16 |  |
| Sentinel | FN | 1003/sample-0260/record.env | 4 | slack | utf16 |  |
| Sentinel | FP | 1003/sample-0260/record.env | 4 | rule:hardcoded-credential | utf16 |  |
| Sentinel | FN | 1003/sample-0261/record.tf | 1 | low-entropy | terraform |  |
| Sentinel | FN | 1003/sample-0263/record.ts | 1 | sendgrid | javascript |  |
| Sentinel | FN | 1003/sample-0265/record.json | 1 | sendgrid | same-line |  |
| Sentinel | FN | 1003/sample-0267/record.json | 1 | passphrase | json |  |
| Sentinel | FN | 1003/sample-0268/record.yaml | 4 | generic-hex | kubernetes |  |
| Sentinel | FN | 1003/sample-0270/record.ini | 4 | generic-hex | ini |  |
| Sentinel | FN | 1003/sample-0276/record.yaml | 4 | low-entropy | kubernetes |  |
| Sentinel | FN | 1003/sample-0280/record.env | 2 | generic-hex | utf16 |  |
| Sentinel | FN | 1003/sample-0285/record.env | 3 | npm | env |  |
| Sentinel | FP | 1003/sample-0285/record.env | 3 | rule:hardcoded-credential | env |  |
| Sentinel | FN | 1004/sample-0003/record.env | 2 | generic-hex | utf16 |  |
| Sentinel | FN | 1004/sample-0004/record.txt | 1 | sendgrid | plain |  |
| Sentinel | FN | 1004/sample-0009/record.json | 1 | npm | same-line |  |
| Sentinel | FP | 1004/sample-0009/record.json | 1 | rule:hardcoded-credential | same-line |  |
| Sentinel | FN | 1004/sample-0010/record.yaml | 4 | generic-base64 | compose |  |
| Sentinel | FN | 1004/sample-0011/record.ts | 2 | pypi | javascript |  |
| Sentinel | FP | 1004/sample-0011/record.ts | 2 | rule:hardcoded-credential | javascript |  |
| Sentinel | FN | 1004/sample-0013/record.py | 2 | slack | comment |  |
| Sentinel | FN | 1004/sample-0014/record.sh | 1 | pypi | shell |  |
| Sentinel | FP | 1004/sample-0014/record.sh | 1 | rule:hardcoded-credential | shell |  |
| Sentinel | FN | 1004/sample-0016/record.txt | 3 | slack | plain |  |
| Sentinel | FN | 1004/sample-0018/record.txt | 1 | npm | plain |  |
| Sentinel | FN | 1004/sample-0020/Dockerfile | 3 | low-entropy | docker |  |
| Sentinel | FN | 1004/sample-0022/record.py | 1 | low-entropy | typed |  |
| Sentinel | FN | 1004/sample-0024/record.env | 4 | low-entropy | env |  |
| Sentinel | FN | 1004/sample-0026/Dockerfile | 2 | pypi | docker |  |
| Sentinel | FP | 1004/sample-0026/Dockerfile | 2 | rule:hardcoded-credential | docker |  |
| Sentinel | FN | 1004/sample-0027/record.json | 4 | sendgrid | same-line |  |
| Sentinel | FN | 1004/sample-0031/record.yaml | 4 | npm | compose |  |
| Sentinel | FN | 1004/sample-0032/record.env | 3 | npm | cp1251 |  |
| Sentinel | FP | 1004/sample-0032/record.env | 3 | rule:hardcoded-credential | cp1251 |  |
| Sentinel | FN | 1004/sample-0037/record.py | 2 | slack | typed |  |
| Sentinel | FP | 1004/sample-0037/record.py | 2 | rule:hardcoded-credential | typed |  |
| Sentinel | FN | 1004/sample-0040/record.txt | 2 | npm | plain |  |
| Sentinel | FN | 1004/sample-0043/record.js | 1 | slack | javascript |  |
| Sentinel | FP | 1004/sample-0043/record.js | 1 | rule:hardcoded-credential | javascript |  |
| Sentinel | FN | 1004/sample-0044/record.yaml | 4 | generic-hex | kubernetes |  |
| Sentinel | FN | 1004/sample-0046/record.env | 1 | low-entropy | env |  |
| Sentinel | FN | 1004/sample-0047/record.json | 3 | generic-hex | json |  |
| Sentinel | FN | 1004/sample-0052/record.env | 3 | passphrase | utf16 |  |
| Sentinel | FN | 1004/sample-0054/record.ini | 2 | passphrase | crlf |  |
| Sentinel | FN | 1004/sample-0056/record.yaml | 4 | passphrase | compose |  |
| Sentinel | FN | 1004/sample-0057/record.yaml | 4 | low-entropy | kubernetes |  |
| Sentinel | FN | 1004/sample-0062/record.env | 1 | pypi | utf16 |  |
| Sentinel | FP | 1004/sample-0062/record.env | 1 | rule:hardcoded-credential | utf16 |  |
| Sentinel | FN | 1004/sample-0065/record.ini | 2 | pypi | ini |  |
| Sentinel | FP | 1004/sample-0065/record.ini | 2 | rule:hardcoded-credential | ini |  |
| Sentinel | FN | 1004/sample-0066/record.ts | 3 | slack | javascript |  |
| Sentinel | FP | 1004/sample-0066/record.ts | 3 | rule:hardcoded-credential | javascript |  |
| Sentinel | FN | 1004/sample-0072/record.env | 4 | generic-hex | env |  |
| Sentinel | FN | 1004/sample-0074/record.js | 1 | pypi | javascript |  |
| Sentinel | FP | 1004/sample-0074/record.js | 1 | rule:hardcoded-credential | javascript |  |
| Sentinel | FN | 1004/sample-0075/record.ini | 3 | low-entropy | crlf |  |
| Sentinel | FN | 1004/sample-0084/record.ini | 2 | generic-hex | crlf |  |
| Sentinel | FN | 1004/sample-0086/record.py | 4 | npm | typed |  |
| Sentinel | FP | 1004/sample-0086/record.py | 4 | rule:hardcoded-credential | typed |  |
| Sentinel | FN | 1004/sample-0087/record.sh | 1 | npm | shell |  |
| Sentinel | FP | 1004/sample-0087/record.sh | 1 | rule:hardcoded-credential | shell |  |
| Sentinel | FN | 1004/sample-0090/record.env | 3 | sendgrid | env |  |
| Sentinel | FN | 1004/sample-0094/record.yaml | 4 | npm | compose |  |
| Sentinel | FN | 1004/sample-0096/record.sh | 2 | slack | shell |  |
| Sentinel | FP | 1004/sample-0096/record.sh | 2 | rule:hardcoded-credential | shell |  |
| Sentinel | FN | 1004/sample-0097/record.js | 1 | generic-hex | javascript |  |
| Sentinel | FN | 1004/sample-0098/record.env | 3 | github | utf16 |  |
| Sentinel | FP | 1004/sample-0098/record.env | 3 | rule:hardcoded-credential | utf16 |  |
| Sentinel | FN | 1004/sample-0102/record.env | 3 | npm | cp1251 |  |
| Sentinel | FP | 1004/sample-0102/record.env | 3 | rule:hardcoded-credential | cp1251 |  |
| Sentinel | FN | 1004/sample-0105/record.ini | 3 | slack | crlf |  |
| Sentinel | FP | 1004/sample-0105/record.ini | 3 | rule:hardcoded-credential | crlf |  |
| Sentinel | FN | 1004/sample-0110/record.json | 4 | pypi | same-line |  |
| Sentinel | FN | 1004/sample-0110/record.json | 4 | sendgrid | same-line |  |
| Sentinel | FP | 1004/sample-0110/record.json | 4 | rule:hardcoded-credential | same-line |  |
| Sentinel | FP | 1004/sample-0110/record.json | 4 | rule:hardcoded-credential | same-line |  |
| Sentinel | FN | 1004/sample-0111/record.json | 3 | passphrase | json |  |
| Sentinel | FN | 1004/sample-0113/record.yaml | 4 | pypi | compose |  |
| Sentinel | FN | 1004/sample-0115/record.json | 1 | low-entropy | same-line |  |
| Sentinel | FN | 1004/sample-0116/record.json | 1 | generic-hex | same-line |  |
| Sentinel | FN | 1004/sample-0117/record.tf | 1 | sendgrid | terraform |  |
| Sentinel | FP | 1004/sample-0117/record.tf | 1 | rule:hardcoded-credential | terraform |  |
| Sentinel | FN | 1004/sample-0121/record.py | 2 | generic-hex | typed |  |
| Sentinel | FN | 1004/sample-0124/record.ts | 2 | generic-hex | javascript |  |
| Sentinel | FN | 1004/sample-0128/record.yaml | 4 | slack | kubernetes |  |
| Sentinel | FP | 1004/sample-0128/record.yaml | 4 | rule:hardcoded-credential | kubernetes |  |
| Sentinel | FN | 1004/sample-0131/Dockerfile | 1 | sendgrid | docker |  |
| Sentinel | FP | 1004/sample-0131/Dockerfile | 1 | rule:hardcoded-credential | docker |  |
| Sentinel | FN | 1004/sample-0132/record.yaml | 4 | passphrase | kubernetes |  |
| Sentinel | FN | 1004/sample-0136/record.env | 3 | pypi | utf16 |  |
| Sentinel | FP | 1004/sample-0136/record.env | 3 | rule:hardcoded-credential | utf16 |  |
| Sentinel | FN | 1004/sample-0141/record.json | 4 | npm | json |  |
| Sentinel | FP | 1004/sample-0141/record.json | 4 | rule:hardcoded-credential | json |  |
| Sentinel | FN | 1004/sample-0142/record.env | 2 | generic-hex | env |  |
| Sentinel | FN | 1004/sample-0144/record.yaml | 4 | pypi | kubernetes |  |
| Sentinel | FP | 1004/sample-0144/record.yaml | 4 | rule:hardcoded-credential | kubernetes |  |
| Sentinel | FN | 1004/sample-0147/record.env | 4 | sendgrid | env |  |
| Sentinel | FN | 1004/sample-0151/record.env | 4 | low-entropy | cp1251 |  |
| Sentinel | FN | 1004/sample-0152/record.yaml | 4 | sendgrid | kubernetes |  |
| Sentinel | FN | 1004/sample-0153/record.ini | 3 | sendgrid | crlf |  |
| Sentinel | FN | 1004/sample-0154/record.ts | 2 | passphrase | javascript |  |
| Sentinel | FN | 1004/sample-0156/record.py | 3 | sendgrid | comment |  |
| Sentinel | FN | 1004/sample-0158/record.yaml | 4 | pypi | kubernetes |  |
| Sentinel | FP | 1004/sample-0158/record.yaml | 4 | rule:hardcoded-credential | kubernetes |  |
| Sentinel | FN | 1004/sample-0161/record.sh | 4 | low-entropy | shell |  |
| Sentinel | FN | 1004/sample-0162/record.ts | 3 | pypi | javascript |  |
| Sentinel | FP | 1004/sample-0162/record.ts | 3 | rule:hardcoded-credential | javascript |  |
| Sentinel | FN | 1004/sample-0163/record.env | 3 | passphrase | env |  |
| Sentinel | FN | 1004/sample-0167/record.yaml | 4 | low-entropy | compose |  |
| Sentinel | FN | 1004/sample-0169/record.env | 4 | generic-hex | env |  |
| Sentinel | FN | 1004/sample-0182/record.env | 1 | passphrase | utf16 |  |
| Sentinel | FN | 1004/sample-0184/record.conf | 2 | passphrase | ini |  |
| Sentinel | FN | 1004/sample-0187/record.js | 3 | passphrase | javascript |  |
| Sentinel | FN | 1004/sample-0188/record.conf | 4 | generic-hex | ini |  |
| Sentinel | FN | 1004/sample-0189/record.txt | 4 | slack | plain |  |
| Sentinel | FN | 1004/sample-0190/record.tf | 4 | npm | terraform |  |
| Sentinel | FP | 1004/sample-0190/record.tf | 4 | rule:hardcoded-credential | terraform |  |
| Sentinel | FN | 1004/sample-0199/record.py | 2 | low-entropy | typed |  |
| Sentinel | FN | 1004/sample-0204/record.yaml | 4 | passphrase | compose |  |
| Sentinel | FN | 1004/sample-0208/record.conf | 4 | pypi | ini |  |
| Sentinel | FP | 1004/sample-0208/record.conf | 4 | rule:hardcoded-credential | ini |  |
| Sentinel | FN | 1004/sample-0213/record.yaml | 4 | generic-hex | compose |  |
| Sentinel | FN | 1004/sample-0215/record.ini | 1 | passphrase | crlf |  |
| Sentinel | FN | 1004/sample-0218/record.txt | 1 | npm | plain |  |
| Sentinel | FN | 1004/sample-0223/record.env | 3 | low-entropy | utf16 |  |
| Sentinel | FN | 1004/sample-0226/record.sh | 1 | slack | shell |  |
| Sentinel | FP | 1004/sample-0226/record.sh | 1 | rule:hardcoded-credential | shell |  |
| Sentinel | FN | 1004/sample-0227/record.yaml | 4 | random-password | compose |  |
| Sentinel | FN | 1004/sample-0228/record.yaml | 1 | generic-hex | yaml |  |
| Sentinel | FN | 1004/sample-0230/record.yaml | 4 | passphrase | kubernetes |  |
| Sentinel | FN | 1004/sample-0231/record.tf | 1 | slack | terraform |  |
| Sentinel | FP | 1004/sample-0231/record.tf | 1 | rule:hardcoded-credential | terraform |  |
| Sentinel | FN | 1004/sample-0232/record.yaml | 4 | generic-hex | yaml |  |
| Sentinel | FN | 1004/sample-0241/record.properties | 2 | passphrase | ini |  |
| Sentinel | FN | 1004/sample-0243/record.ini | 1 | generic-hex | crlf |  |
| Sentinel | FN | 1004/sample-0244/record.env | 4 | passphrase | cp1251 |  |
| Sentinel | FN | 1004/sample-0248/record.json | 2 | pypi | same-line |  |
| Sentinel | FP | 1004/sample-0248/record.json | 2 | rule:hardcoded-credential | same-line |  |
| Sentinel | FN | 1004/sample-0249/record.json | 2 | slack | same-line |  |
| Sentinel | FN | 1004/sample-0249/record.json | 2 | slack | same-line |  |
| Sentinel | FP | 1004/sample-0249/record.json | 2 | rule:hardcoded-credential | same-line |  |
| Sentinel | FP | 1004/sample-0249/record.json | 2 | rule:hardcoded-credential | same-line |  |
| Sentinel | FN | 1004/sample-0250/record.ini | 4 | npm | crlf |  |
| Sentinel | FP | 1004/sample-0250/record.ini | 4 | rule:hardcoded-credential | crlf |  |
| Sentinel | FN | 1004/sample-0253/record.env | 3 | github | cp1251 |  |
| Sentinel | FP | 1004/sample-0253/record.env | 3 | rule:hardcoded-credential | cp1251 |  |
| Sentinel | FN | 1004/sample-0256/record.json | 3 | generic-hex | json |  |
| Sentinel | FN | 1004/sample-0257/record.ini | 2 | low-entropy | crlf |  |
| Sentinel | FN | 1004/sample-0261/record.tf | 1 | passphrase | terraform |  |
| Sentinel | FN | 1004/sample-0264/record.sh | 2 | slack | shell |  |
| Sentinel | FP | 1004/sample-0264/record.sh | 2 | rule:hardcoded-credential | shell |  |
| Sentinel | FN | 1004/sample-0265/record.env | 1 | passphrase | env |  |
| Sentinel | FN | 1004/sample-0267/record.json | 3 | passphrase | same-line |  |
| Sentinel | FN | 1004/sample-0269/record.yaml | 4 | pypi | yaml |  |
| Sentinel | FP | 1004/sample-0269/record.yaml | 4 | rule:hardcoded-credential | yaml |  |
| Sentinel | FN | 1004/sample-0270/record.txt | 4 | slack | plain |  |
| Sentinel | FN | 1004/sample-0272/record.json | 1 | pypi | same-line |  |
| Sentinel | FN | 1004/sample-0273/record.json | 1 | sendgrid | same-line |  |
| Sentinel | FN | 1004/sample-0273/record.json | 1 | slack | same-line |  |
| Sentinel | FP | 1004/sample-0273/record.json | 1 | rule:hardcoded-credential | same-line |  |
| Sentinel | FN | 1004/sample-0274/record.py | 2 | slack | typed |  |
| Sentinel | FP | 1004/sample-0274/record.py | 2 | rule:hardcoded-credential | typed |  |
| Sentinel | FN | 1004/sample-0277/record.yaml | 4 | pypi | compose |  |
| Sentinel | FN | 1004/sample-0279/Dockerfile | 3 | generic-hex | docker |  |
| Sentinel | FN | 1004/sample-0280/record.sh | 4 | low-entropy | shell |  |
| Sentinel | FN | 1004/sample-0284/record.env | 3 | sendgrid | utf16 |  |
| Sentinel | FP | 1004/sample-0284/record.env | 3 | rule:hardcoded-credential | utf16 |  |
| Sentinel | FN | 1005/sample-0000/record.env | 2 | generic-hex | utf16 |  |
| Sentinel | FN | 1005/sample-0002/record.env | 1 | slack | cp1251 |  |
| Sentinel | FP | 1005/sample-0002/record.env | 1 | rule:hardcoded-credential | cp1251 |  |
| Sentinel | FN | 1005/sample-0005/record.json | 4 | pypi | json |  |
| Sentinel | FP | 1005/sample-0005/record.json | 4 | rule:hardcoded-credential | json |  |
| Sentinel | FN | 1005/sample-0006/record.json | 4 | gitlab | same-line |  |
| Sentinel | FN | 1005/sample-0007/record.json | 2 | sendgrid | same-line |  |
| Sentinel | FN | 1005/sample-0007/record.json | 2 | slack | same-line |  |
| Sentinel | FP | 1005/sample-0007/record.json | 2 | rule:hardcoded-credential | same-line |  |
| Sentinel | FP | 1005/sample-0007/record.json | 2 | rule:hardcoded-credential | same-line |  |
| Sentinel | FN | 1005/sample-0008/record.sh | 4 | github | shell |  |
| Sentinel | FP | 1005/sample-0008/record.sh | 4 | rule:hardcoded-credential | shell |  |
| Sentinel | FN | 1005/sample-0019/record.env | 4 | sendgrid | env |  |
| Sentinel | FP | 1005/sample-0019/record.env | 4 | rule:hardcoded-credential | env |  |
| Sentinel | FN | 1005/sample-0022/record.sh | 1 | low-entropy | shell |  |
| Sentinel | FN | 1005/sample-0024/record.yaml | 4 | sendgrid | kubernetes |  |
| Sentinel | FP | 1005/sample-0024/record.yaml | 4 | rule:hardcoded-credential | kubernetes |  |
| Sentinel | FN | 1005/sample-0025/record.sh | 3 | npm | shell |  |
| Sentinel | FP | 1005/sample-0025/record.sh | 3 | rule:hardcoded-credential | shell |  |
| Sentinel | FN | 1005/sample-0032/record.json | 1 | npm | same-line |  |
| Sentinel | FP | 1005/sample-0032/record.json | 1 | rule:hardcoded-credential | same-line |  |
| Sentinel | FN | 1005/sample-0034/record.json | 3 | generic-hex | same-line |  |
| Sentinel | FN | 1005/sample-0037/record.env | 1 | slack | utf16 |  |
| Sentinel | FP | 1005/sample-0037/record.env | 1 | rule:hardcoded-credential | utf16 |  |
| Sentinel | FN | 1005/sample-0043/record.env | 3 | slack | cp1251 |  |
| Sentinel | FP | 1005/sample-0043/record.env | 3 | rule:hardcoded-credential | cp1251 |  |
| Sentinel | FN | 1005/sample-0047/record.env | 3 | pypi | utf16 |  |
| Sentinel | FP | 1005/sample-0047/record.env | 3 | rule:hardcoded-credential | utf16 |  |
| Sentinel | FN | 1005/sample-0053/record.yaml | 1 | github | yaml |  |
| Sentinel | FP | 1005/sample-0053/record.yaml | 1 | rule:hardcoded-credential | yaml |  |
| Sentinel | FN | 1005/sample-0055/record.yaml | 4 | npm | compose |  |
| Sentinel | FN | 1005/sample-0057/record.sh | 3 | generic-hex | shell |  |
| Sentinel | FN | 1005/sample-0060/record.py | 1 | slack | comment |  |
| Sentinel | FN | 1005/sample-0061/record.json | 4 | passphrase | same-line |  |
| Sentinel | FN | 1005/sample-0072/record.yaml | 3 | pypi | yaml |  |
| Sentinel | FP | 1005/sample-0072/record.yaml | 3 | rule:hardcoded-credential | yaml |  |
| Sentinel | FN | 1005/sample-0073/record.ini | 2 | pypi | ini |  |
| Sentinel | FP | 1005/sample-0073/record.ini | 2 | rule:hardcoded-credential | ini |  |
| Sentinel | FN | 1005/sample-0076/record.env | 4 | generic-hex | env |  |
| Sentinel | FN | 1005/sample-0077/record.sh | 4 | pypi | shell |  |
| Sentinel | FP | 1005/sample-0077/record.sh | 4 | rule:hardcoded-credential | shell |  |
| Sentinel | FN | 1005/sample-0081/record.yaml | 4 | npm | kubernetes |  |
| Sentinel | FP | 1005/sample-0081/record.yaml | 4 | rule:hardcoded-credential | kubernetes |  |
| Sentinel | FN | 1005/sample-0084/Dockerfile | 4 | sendgrid | docker |  |
| Sentinel | FN | 1005/sample-0087/record.ini | 3 | passphrase | crlf |  |
| Sentinel | FN | 1005/sample-0089/record.json | 2 | github | same-line |  |
| Sentinel | FP | 1005/sample-0089/record.json | 2 | rule:hardcoded-credential | same-line |  |
| Sentinel | FN | 1005/sample-0090/Dockerfile | 3 | generic-base64 | docker |  |
| Sentinel | FN | 1005/sample-0091/record.yaml | 4 | pypi | compose |  |
| Sentinel | FN | 1005/sample-0092/record.env | 3 | sendgrid | cp1251 |  |
| Sentinel | FP | 1005/sample-0092/record.env | 3 | rule:hardcoded-credential | cp1251 |  |
| Sentinel | FN | 1005/sample-0094/record.yaml | 3 | slack | yaml |  |
| Sentinel | FP | 1005/sample-0094/record.yaml | 3 | rule:hardcoded-credential | yaml |  |
| Sentinel | FN | 1005/sample-0095/record.env | 1 | sendgrid | utf16 |  |
| Sentinel | FN | 1005/sample-0097/record.py | 4 | slack | comment |  |
| Sentinel | FN | 1005/sample-0103/record.txt | 3 | sendgrid | plain |  |
| Sentinel | FN | 1005/sample-0106/record.yaml | 4 | generic-hex | yaml |  |
| Sentinel | FN | 1005/sample-0107/record.js | 1 | pypi | javascript |  |
| Sentinel | FP | 1005/sample-0107/record.js | 1 | rule:hardcoded-credential | javascript |  |
| Sentinel | FN | 1005/sample-0109/record.json | 3 | slack | same-line |  |
| Sentinel | FN | 1005/sample-0110/record.env | 1 | generic-hex | env |  |
| Sentinel | FN | 1005/sample-0111/record.json | 1 | passphrase | json |  |
| Sentinel | FN | 1005/sample-0113/record.env | 4 | slack | utf16 |  |
| Sentinel | FP | 1005/sample-0113/record.env | 4 | rule:hardcoded-credential | utf16 |  |
| Sentinel | FN | 1005/sample-0118/record.json | 4 | low-entropy | json |  |
| Sentinel | FN | 1005/sample-0120/record.tf | 3 | generic-hex | terraform |  |
| Sentinel | FN | 1005/sample-0121/record.py | 1 | slack | comment |  |
| Sentinel | FN | 1005/sample-0130/record.json | 4 | sendgrid | same-line |  |
| Sentinel | FP | 1005/sample-0130/record.json | 4 | rule:hardcoded-credential | same-line |  |
| Sentinel | FN | 1005/sample-0131/record.sh | 4 | generic-hex | shell |  |
| Sentinel | FN | 1005/sample-0136/record.ini | 4 | sendgrid | crlf |  |
| Sentinel | FP | 1005/sample-0136/record.ini | 4 | rule:hardcoded-credential | crlf |  |
| Sentinel | FN | 1005/sample-0138/record.json | 1 | npm | json |  |
| Sentinel | FP | 1005/sample-0138/record.json | 1 | rule:hardcoded-credential | json |  |
| Sentinel | FN | 1005/sample-0144/record.json | 1 | pypi | same-line |  |
| Sentinel | FN | 1005/sample-0144/record.json | 1 | slack | same-line |  |
| Sentinel | FP | 1005/sample-0144/record.json | 1 | rule:hardcoded-credential | same-line |  |
| Sentinel | FP | 1005/sample-0144/record.json | 1 | rule:hardcoded-credential | same-line |  |
| Sentinel | FN | 1005/sample-0145/record.py | 2 | npm | typed |  |
| Sentinel | FP | 1005/sample-0145/record.py | 2 | rule:hardcoded-credential | typed |  |
| Sentinel | FN | 1005/sample-0146/record.yaml | 1 | generic-hex | yaml |  |
| Sentinel | FN | 1005/sample-0149/record.conf | 4 | pypi | ini |  |
| Sentinel | FP | 1005/sample-0149/record.conf | 4 | rule:hardcoded-credential | ini |  |
| Sentinel | FN | 1005/sample-0151/record.yaml | 1 | low-entropy | yaml |  |
| Sentinel | FN | 1005/sample-0152/record.env | 1 | npm | env |  |
| Sentinel | FP | 1005/sample-0152/record.env | 1 | rule:hardcoded-credential | env |  |
| Sentinel | FN | 1005/sample-0153/record.env | 4 | generic-hex | env |  |
| Sentinel | FN | 1005/sample-0154/record.yaml | 4 | low-entropy | compose |  |
| Sentinel | FN | 1005/sample-0160/record.env | 3 | pypi | cp1251 |  |
| Sentinel | FP | 1005/sample-0160/record.env | 3 | rule:hardcoded-credential | cp1251 |  |
| Sentinel | FN | 1005/sample-0161/record.yaml | 3 | pypi | yaml |  |
| Sentinel | FP | 1005/sample-0161/record.yaml | 3 | rule:hardcoded-credential | yaml |  |
| Sentinel | FN | 1005/sample-0162/record.ts | 4 | passphrase | javascript |  |
| Sentinel | FN | 1005/sample-0163/Dockerfile | 4 | npm | docker |  |
| Sentinel | FP | 1005/sample-0163/Dockerfile | 4 | rule:hardcoded-credential | docker |  |
| Sentinel | FN | 1005/sample-0164/record.env | 2 | pypi | cp1251 |  |
| Sentinel | FP | 1005/sample-0164/record.env | 2 | rule:hardcoded-credential | cp1251 |  |
| Sentinel | FN | 1005/sample-0167/record.tf | 3 | generic-hex | terraform |  |
| Sentinel | FN | 1005/sample-0168/record.yaml | 4 | sendgrid | compose |  |
| Sentinel | FN | 1005/sample-0169/record.env | 1 | pypi | cp1251 |  |
| Sentinel | FP | 1005/sample-0169/record.env | 1 | rule:hardcoded-credential | cp1251 |  |
| Sentinel | FN | 1005/sample-0171/record.ini | 4 | pypi | crlf |  |
| Sentinel | FP | 1005/sample-0171/record.ini | 4 | rule:hardcoded-credential | crlf |  |
| Sentinel | FN | 1005/sample-0172/record.txt | 4 | pypi | plain |  |
| Sentinel | FN | 1005/sample-0174/record.env | 2 | pypi | cp1251 |  |
| Sentinel | FP | 1005/sample-0174/record.env | 2 | rule:hardcoded-credential | cp1251 |  |
| Sentinel | FN | 1005/sample-0176/record.sh | 3 | slack | shell |  |
| Sentinel | FP | 1005/sample-0176/record.sh | 3 | rule:hardcoded-credential | shell |  |
| Sentinel | FN | 1005/sample-0180/record.sh | 1 | generic-hex | shell |  |
| Sentinel | FN | 1005/sample-0183/record.yaml | 4 | sendgrid | kubernetes |  |
| Sentinel | FP | 1005/sample-0183/record.yaml | 4 | rule:hardcoded-credential | kubernetes |  |
| Sentinel | FN | 1005/sample-0185/record.ini | 4 | github | ini |  |
| Sentinel | FP | 1005/sample-0185/record.ini | 4 | rule:hardcoded-credential | ini |  |
| Sentinel | FN | 1005/sample-0187/record.yaml | 4 | github | compose |  |
| Sentinel | FN | 1005/sample-0189/record.tf | 3 | pypi | terraform |  |
| Sentinel | FP | 1005/sample-0189/record.tf | 3 | rule:hardcoded-credential | terraform |  |
| Sentinel | FN | 1005/sample-0196/record.json | 1 | generic-hex | json |  |
| Sentinel | FN | 1005/sample-0199/record.sh | 4 | npm | shell |  |
| Sentinel | FP | 1005/sample-0199/record.sh | 4 | rule:hardcoded-credential | shell |  |
| Sentinel | FN | 1005/sample-0200/record.yaml | 4 | passphrase | kubernetes |  |
| Sentinel | FN | 1005/sample-0206/record.cfg | 3 | passphrase | ini |  |
| Sentinel | FN | 1005/sample-0208/record.conf | 4 | low-entropy | ini |  |
| Sentinel | FN | 1005/sample-0210/record.yaml | 4 | generic-hex | kubernetes |  |
| Sentinel | FN | 1005/sample-0211/record.js | 1 | sendgrid | javascript |  |
| Sentinel | FP | 1005/sample-0211/record.js | 1 | rule:hardcoded-credential | javascript |  |
| Sentinel | FN | 1005/sample-0212/record.yaml | 4 | low-entropy | kubernetes |  |
| Sentinel | FN | 1005/sample-0213/record.tf | 4 | sendgrid | terraform |  |
| Sentinel | FP | 1005/sample-0213/record.tf | 4 | rule:hardcoded-credential | terraform |  |
| Sentinel | FN | 1005/sample-0216/record.py | 3 | sendgrid | comment |  |
| Sentinel | FN | 1005/sample-0222/record.env | 4 | pypi | utf16 |  |
| Sentinel | FP | 1005/sample-0222/record.env | 4 | rule:hardcoded-credential | utf16 |  |
| Sentinel | FN | 1005/sample-0224/record.tf | 3 | npm | terraform |  |
| Sentinel | FP | 1005/sample-0224/record.tf | 3 | rule:hardcoded-credential | terraform |  |
| Sentinel | FN | 1005/sample-0231/record.json | 4 | pypi | json |  |
| Sentinel | FP | 1005/sample-0231/record.json | 4 | rule:hardcoded-credential | json |  |
| Sentinel | FN | 1005/sample-0232/record.json | 3 | slack | same-line |  |
| Sentinel | FP | 1005/sample-0232/record.json | 3 | rule:hardcoded-credential | same-line |  |
| Sentinel | FN | 1005/sample-0233/record.sh | 2 | low-entropy | shell |  |
| Sentinel | FN | 1005/sample-0235/record.txt | 1 | sendgrid | plain |  |
| Sentinel | FN | 1005/sample-0236/record.yaml | 4 | low-entropy | kubernetes |  |
| Sentinel | FN | 1005/sample-0237/record.py | 2 | low-entropy | typed |  |
| Sentinel | FN | 1005/sample-0243/record.py | 4 | slack | comment |  |
| Sentinel | FN | 1005/sample-0245/Dockerfile | 2 | generic-hex | docker |  |
| Sentinel | FN | 1005/sample-0246/record.properties | 1 | generic-hex | ini |  |
| Sentinel | FN | 1005/sample-0252/record.tf | 1 | pypi | terraform |  |
| Sentinel | FP | 1005/sample-0252/record.tf | 1 | rule:hardcoded-credential | terraform |  |
| Sentinel | FN | 1005/sample-0253/record.sh | 3 | npm | shell |  |
| Sentinel | FP | 1005/sample-0253/record.sh | 3 | rule:hardcoded-credential | shell |  |
| Sentinel | FN | 1005/sample-0256/record.env | 3 | passphrase | cp1251 |  |
| Sentinel | FN | 1005/sample-0257/record.tf | 1 | sendgrid | terraform |  |
| Sentinel | FP | 1005/sample-0257/record.tf | 1 | rule:hardcoded-credential | terraform |  |
| Sentinel | FN | 1005/sample-0259/record.env | 4 | generic-hex | env |  |
| Sentinel | FN | 1005/sample-0260/record.env | 3 | pypi | env |  |
| Sentinel | FP | 1005/sample-0260/record.env | 3 | rule:hardcoded-credential | env |  |
| Sentinel | FN | 1005/sample-0261/record.properties | 1 | sendgrid | ini |  |
| Sentinel | FP | 1005/sample-0261/record.properties | 1 | rule:hardcoded-credential | ini |  |
| Sentinel | FN | 1005/sample-0266/Dockerfile | 1 | sendgrid | docker |  |
| Sentinel | FN | 1005/sample-0267/Dockerfile | 4 | slack | docker |  |
| Sentinel | FP | 1005/sample-0267/Dockerfile | 4 | rule:hardcoded-credential | docker |  |
| Sentinel | FN | 1005/sample-0268/record.env | 3 | npm | cp1251 |  |
| Sentinel | FP | 1005/sample-0268/record.env | 3 | rule:hardcoded-credential | cp1251 |  |
| Sentinel | FN | 1005/sample-0269/record.env | 1 | passphrase | env |  |
| Sentinel | FN | 1005/sample-0270/record.yaml | 4 | sendgrid | compose |  |
| Sentinel | FN | 1005/sample-0271/record.json | 2 | pypi | same-line |  |
| Sentinel | FN | 1005/sample-0271/record.json | 2 | sendgrid | same-line |  |
| Sentinel | FP | 1005/sample-0271/record.json | 2 | rule:hardcoded-credential | same-line |  |
| Sentinel | FN | 1005/sample-0272/record.properties | 4 | slack | ini |  |
| Sentinel | FP | 1005/sample-0272/record.properties | 4 | rule:hardcoded-credential | ini |  |
| Sentinel | FN | 1005/sample-0273/record.ini | 4 | generic-hex | crlf |  |
| Sentinel | FN | 1005/sample-0274/record.yaml | 4 | low-entropy | kubernetes |  |
| Sentinel | FN | 1005/sample-0275/record.yaml | 4 | pypi | kubernetes |  |
| Sentinel | FP | 1005/sample-0275/record.yaml | 4 | rule:hardcoded-credential | kubernetes |  |
| Sentinel | FN | 1005/sample-0276/record.js | 4 | passphrase | javascript |  |
| Sentinel | FN | 1005/sample-0280/record.yaml | 4 | slack | compose |  |
| Sentinel | FN | 1005/sample-0281/record.ini | 1 | generic-hex | ini |  |
| Sentinel | FN | 1005/sample-0284/Dockerfile | 2 | github | docker |  |
| Sentinel | FN | 1005/sample-0285/record.py | 3 | pypi | comment |  |
| Sentinel | FN | 1005/sample-0286/record.cfg | 1 | npm | ini |  |
| Sentinel | FP | 1005/sample-0286/record.cfg | 1 | rule:hardcoded-credential | ini |  |
| Sentinel | FN | 1005/sample-0287/record.json | 4 | passphrase | same-line |  |
| Gitleaks default | FN | 1001/sample-0001/record.json | 4 | database | json |  |
| Gitleaks default | FN | 1001/sample-0002/record.json | 4 | telegram | same-line |  |
| Gitleaks default | FN | 1001/sample-0003/record.ts | 2 | low-entropy | javascript |  |
| Gitleaks default | FN | 1001/sample-0004/record.yaml | 4 | random-password | kubernetes |  |
| Gitleaks default | FN | 1001/sample-0005/record.txt | 4 | database | plain |  |
| Gitleaks default | FN | 1001/sample-0006/record.py | 4 | private-key | typed |  |
| Gitleaks default | FN | 1001/sample-0007/record.properties | 4 | pypi | ini |  |
| Gitleaks default | FP | 1001/sample-0007/record.properties | 4 | rule:generic-api-key | ini |  |
| Gitleaks default | FN | 1001/sample-0008/record.sh | 1 | google | shell |  |
| Gitleaks default | FP | 1001/sample-0008/record.sh | 1 | rule:gcp-api-key | shell |  |
| Gitleaks default | FN | 1001/sample-0009/record.txt | 4 | pypi | plain |  |
| Gitleaks default | FN | 1001/sample-0011/record.py | 4 | database | typed |  |
| Gitleaks default | FN | 1001/sample-0012/Dockerfile | 4 | passphrase | docker |  |
| Gitleaks default | FN | 1001/sample-0013/record.json | 1 | github | json |  |
| Gitleaks default | FN | 1001/sample-0016/record.ini | 2 | pypi | crlf |  |
| Gitleaks default | FP | 1001/sample-0016/record.ini | 2 | rule:generic-api-key | crlf |  |
| Gitleaks default | FN | 1001/sample-0018/record.yaml | 4 | google | compose |  |
| Gitleaks default | FP | 1001/sample-0018/record.yaml | 4 | rule:gcp-api-key | compose |  |
| Gitleaks default | FN | 1001/sample-0020/record.json | 2 | database | same-line |  |
| Gitleaks default | FN | 1001/sample-0021/record.env | 3 | jwt | env |  |
| Gitleaks default | FP | 1001/sample-0021/record.env | 3 | rule:generic-api-key | env |  |
| Gitleaks default | FN | 1001/sample-0022/record.json | 4 | openai | same-line |  |
| Gitleaks default | FP | 1001/sample-0022/record.json | 4 | rule:generic-api-key | same-line |  |
| Gitleaks default | FN | 1001/sample-0023/record.properties | 3 | passphrase | ini |  |
| Gitleaks default | FN | 1001/sample-0024/record.py | 2 | jwt | comment |  |
| Gitleaks default | FN | 1001/sample-0025/Dockerfile | 2 | passphrase | docker |  |
| Gitleaks default | FN | 1001/sample-0028/record.yaml | 4 | google | kubernetes |  |
| Gitleaks default | FP | 1001/sample-0028/record.yaml | 4 | rule:gcp-api-key | kubernetes |  |
| Gitleaks default | FN | 1001/sample-0030/record.yaml | 4 | jwt | kubernetes |  |
| Gitleaks default | FP | 1001/sample-0030/record.yaml | 4 | rule:generic-api-key | kubernetes |  |
| Gitleaks default | FN | 1001/sample-0031/record.yaml | 4 | low-entropy | yaml |  |
| Gitleaks default | FN | 1001/sample-0033/record.sh | 3 | slack | shell |  |
| Gitleaks default | FP | 1001/sample-0033/record.sh | 3 | rule:generic-api-key | shell |  |
| Gitleaks default | FN | 1001/sample-0034/Dockerfile | 3 | google | docker |  |
| Gitleaks default | FP | 1001/sample-0034/Dockerfile | 3 | rule:gcp-api-key | docker |  |
| Gitleaks default | FN | 1001/sample-0035/record.json | 2 | openai | json |  |
| Gitleaks default | FP | 1001/sample-0035/record.json | 2 | rule:generic-api-key | json |  |
| Gitleaks default | FN | 1001/sample-0038/record.sh | 2 | random-password | shell |  |
| Gitleaks default | FN | 1001/sample-0039/Dockerfile | 4 | pypi | docker |  |
| Gitleaks default | FN | 1001/sample-0040/record.json | 3 | low-entropy | same-line |  |
| Gitleaks default | FN | 1001/sample-0040/record.json | 3 | private-key | same-line |  |
| Gitleaks default | FN | 1001/sample-0041/record.yaml | 4 | database | yaml |  |
| Gitleaks default | FN | 1001/sample-0043/Dockerfile | 2 | database | docker |  |
| Gitleaks default | FN | 1001/sample-0044/record.py | 3 | database | comment |  |
| Gitleaks default | FN | 1001/sample-0045/Dockerfile | 2 | pypi | docker |  |
| Gitleaks default | FP | 1001/sample-0045/Dockerfile | 2 | rule:generic-api-key | docker |  |
| Gitleaks default | FN | 1001/sample-0046/record.ini | 3 | database | ini |  |
| Gitleaks default | FN | 1001/sample-0047/record.ini | 2 | database | ini |  |
| Gitleaks default | FN | 1001/sample-0049/record.yaml | 4 | google | kubernetes |  |
| Gitleaks default | FP | 1001/sample-0049/record.yaml | 4 | rule:gcp-api-key | kubernetes |  |
| Gitleaks default | FN | 1001/sample-0050/record.yaml | 4 | low-entropy | compose |  |
| Gitleaks default | FN | 1001/sample-0051/record.ini | 2 | anthropic | crlf |  |
| Gitleaks default | FN | 1001/sample-0052/record.ts | 3 | pypi | javascript |  |
| Gitleaks default | FP | 1001/sample-0052/record.ts | 3 | rule:generic-api-key | javascript |  |
| Gitleaks default | FN | 1001/sample-0053/record.env | 3 | telegram | env |  |
| Gitleaks default | FN | 1001/sample-0056/record.tf | 4 | database | terraform |  |
| Gitleaks default | FN | 1001/sample-0057/record.ts | 1 | google | javascript |  |
| Gitleaks default | FP | 1001/sample-0057/record.ts | 1 | rule:gcp-api-key | javascript |  |
| Gitleaks default | FN | 1001/sample-0059/record.tf | 3 | anthropic | terraform |  |
| Gitleaks default | FN | 1001/sample-0061/Dockerfile | 3 | random-password | docker |  |
| Gitleaks default | FN | 1001/sample-0063/record.json | 3 | telegram | same-line |  |
| Gitleaks default | FN | 1001/sample-0063/record.json | 3 | telegram | same-line |  |
| Gitleaks default | FN | 1001/sample-0065/record.py | 3 | pypi | comment |  |
| Gitleaks default | FN | 1001/sample-0066/Dockerfile | 3 | telegram | docker |  |
| Gitleaks default | FN | 1001/sample-0067/record.env | 4 | pypi | env |  |
| Gitleaks default | FP | 1001/sample-0067/record.env | 4 | rule:generic-api-key | env |  |
| Gitleaks default | FN | 1001/sample-0068/record.ini | 2 | google | crlf |  |
| Gitleaks default | FP | 1001/sample-0068/record.ini | 2 | rule:gcp-api-key | crlf |  |
| Gitleaks default | FN | 1001/sample-0070/record.js | 2 | telegram | javascript |  |
| Gitleaks default | FN | 1001/sample-0071/record.env | 4 | pypi | cp1251 |  |
| Gitleaks default | FP | 1001/sample-0071/record.env | 4 | rule:generic-api-key | cp1251 |  |
| Gitleaks default | FN | 1001/sample-0072/record.json | 1 | random-password | json |  |
| Gitleaks default | FN | 1001/sample-0073/record.yaml | 4 | low-entropy | kubernetes |  |
| Gitleaks default | FN | 1001/sample-0074/record.py | 1 | anthropic | typed |  |
| Gitleaks default | FN | 1001/sample-0075/record.tf | 2 | low-entropy | terraform |  |
| Gitleaks default | FP | 1001/sample-0075/record.tf | 2 | rule:hashicorp-tf-password | terraform |  |
| Gitleaks default | FN | 1001/sample-0076/Dockerfile | 2 | passphrase | docker |  |
| Gitleaks default | FN | 1001/sample-0077/record.sh | 3 | google | shell |  |
| Gitleaks default | FP | 1001/sample-0077/record.sh | 3 | rule:gcp-api-key | shell |  |
| Gitleaks default | FN | 1001/sample-0078/record.yaml | 4 | private-key | compose |  |
| Gitleaks default | FN | 1001/sample-0079/record.env | 3 | anthropic | cp1251 |  |
| Gitleaks default | FN | 1001/sample-0081/record.py | 1 | pypi | typed |  |
| Gitleaks default | FN | 1001/sample-0084/record.ts | 1 | jwt | javascript |  |
| Gitleaks default | FP | 1001/sample-0084/record.ts | 1 | rule:generic-api-key | javascript |  |
| Gitleaks default | FN | 1001/sample-0085/record.ini | 3 | database | crlf |  |
| Gitleaks default | FN | 1001/sample-0086/record.env | 3 | google | utf16 |  |
| Gitleaks default | FN | 1001/sample-0087/record.env | 3 | passphrase | cp1251 |  |
| Gitleaks default | FN | 1001/sample-0091/record.json | 4 | random-password | same-line |  |
| Gitleaks default | FN | 1001/sample-0092/record.yaml | 4 | jwt | kubernetes |  |
| Gitleaks default | FP | 1001/sample-0092/record.yaml | 4 | rule:generic-api-key | kubernetes |  |
| Gitleaks default | FN | 1001/sample-0093/record.env | 1 | generic-base64 | utf16 |  |
| Gitleaks default | FN | 1001/sample-0094/record.env | 4 | telegram | cp1251 |  |
| Gitleaks default | FN | 1001/sample-0095/record.sh | 1 | random-password | shell |  |
| Gitleaks default | FN | 1001/sample-0096/record.env | 2 | openai | utf16 |  |
| Gitleaks default | FN | 1001/sample-0099/record.env | 3 | passphrase | utf16 |  |
| Gitleaks default | FN | 1001/sample-0100/record.js | 2 | low-entropy | javascript |  |
| Gitleaks default | FN | 1001/sample-0101/record.ini | 4 | pypi | ini |  |
| Gitleaks default | FP | 1001/sample-0101/record.ini | 4 | rule:generic-api-key | ini |  |
| Gitleaks default | FN | 1001/sample-0102/record.tf | 4 | low-entropy | terraform |  |
| Gitleaks default | FP | 1001/sample-0102/record.tf | 4 | rule:hashicorp-tf-password | terraform |  |
| Gitleaks default | FN | 1001/sample-0103/record.yaml | 4 | database | compose |  |
| Gitleaks default | FN | 1001/sample-0104/record.sh | 3 | anthropic | shell |  |
| Gitleaks default | FN | 1001/sample-0105/record.json | 4 | google | same-line |  |
| Gitleaks default | FP | 1001/sample-0105/record.json | 4 | rule:gcp-api-key | same-line |  |
| Gitleaks default | FN | 1001/sample-0107/record.env | 2 | google | cp1251 |  |
| Gitleaks default | FP | 1001/sample-0107/record.env | 2 | rule:gcp-api-key | cp1251 |  |
| Gitleaks default | FN | 1001/sample-0108/record.env | 4 | anthropic | env |  |
| Gitleaks default | FN | 1001/sample-0110/record.py | 3 | passphrase | typed |  |
| Gitleaks default | FN | 1001/sample-0111/Dockerfile | 4 | random-password | docker |  |
| Gitleaks default | FN | 1001/sample-0112/record.ts | 2 | passphrase | javascript |  |
| Gitleaks default | FN | 1001/sample-0113/record.tf | 4 | jwt | terraform |  |
| Gitleaks default | FP | 1001/sample-0113/record.tf | 4 | rule:generic-api-key | terraform |  |
| Gitleaks default | FN | 1001/sample-0114/record.ini | 3 | google | crlf |  |
| Gitleaks default | FP | 1001/sample-0114/record.ini | 3 | rule:gcp-api-key | crlf |  |
| Gitleaks default | FN | 1001/sample-0115/record.txt | 1 | pypi | plain |  |
| Gitleaks default | FN | 1001/sample-0116/record.py | 2 | random-password | typed |  |
| Gitleaks default | FN | 1001/sample-0117/record.tf | 1 | github | terraform |  |
| Gitleaks default | FN | 1001/sample-0119/record.json | 1 | openai | json |  |
| Gitleaks default | FP | 1001/sample-0119/record.json | 1 | rule:generic-api-key | json |  |
| Gitleaks default | FN | 1001/sample-0122/record.env | 1 | stripe | utf16 |  |
| Gitleaks default | FN | 1001/sample-0125/Dockerfile | 4 | pypi | docker |  |
| Gitleaks default | FP | 1001/sample-0125/Dockerfile | 4 | rule:generic-api-key | docker |  |
| Gitleaks default | FN | 1001/sample-0127/record.ini | 1 | pypi | crlf |  |
| Gitleaks default | FP | 1001/sample-0127/record.ini | 1 | rule:generic-api-key | crlf |  |
| Gitleaks default | FN | 1001/sample-0131/record.tf | 4 | jwt | terraform |  |
| Gitleaks default | FP | 1001/sample-0131/record.tf | 4 | rule:generic-api-key | terraform |  |
| Gitleaks default | FN | 1001/sample-0132/record.yaml | 4 | passphrase | compose |  |
| Gitleaks default | FN | 1001/sample-0139/record.py | 4 | private-key | comment |  |
| Gitleaks default | FN | 1001/sample-0140/record.env | 3 | low-entropy | env |  |
| Gitleaks default | FN | 1001/sample-0142/record.yaml | 4 | openai | yaml |  |
| Gitleaks default | FP | 1001/sample-0142/record.yaml | 4 | rule:generic-api-key | yaml |  |
| Gitleaks default | FN | 1001/sample-0143/record.ts | 4 | database | javascript |  |
| Gitleaks default | FN | 1001/sample-0144/record.tf | 3 | slack | terraform |  |
| Gitleaks default | FP | 1001/sample-0144/record.tf | 3 | rule:generic-api-key | terraform |  |
| Gitleaks default | FN | 1001/sample-0145/record.sh | 2 | low-entropy | shell |  |
| Gitleaks default | FN | 1001/sample-0147/record.env | 3 | google | env |  |
| Gitleaks default | FP | 1001/sample-0147/record.env | 3 | rule:gcp-api-key | env |  |
| Gitleaks default | FN | 1001/sample-0149/record.env | 3 | openai | utf16 |  |
| Gitleaks default | FN | 1001/sample-0151/record.yaml | 3 | slack | yaml |  |
| Gitleaks default | FP | 1001/sample-0151/record.yaml | 3 | rule:generic-api-key | yaml |  |
| Gitleaks default | FN | 1001/sample-0152/record.conf | 4 | database | ini |  |
| Gitleaks default | FN | 1001/sample-0153/record.env | 3 | passphrase | env |  |
| Gitleaks default | FN | 1001/sample-0156/Dockerfile | 4 | google | docker |  |
| Gitleaks default | FP | 1001/sample-0156/Dockerfile | 4 | rule:gcp-api-key | docker |  |
| Gitleaks default | FN | 1001/sample-0159/record.yaml | 4 | jwt | compose |  |
| Gitleaks default | FP | 1001/sample-0159/record.yaml | 4 | rule:generic-api-key | compose |  |
| Gitleaks default | FN | 1001/sample-0160/record.ini | 4 | telegram | crlf |  |
| Gitleaks default | FN | 1001/sample-0162/record.json | 4 | telegram | same-line |  |
| Gitleaks default | FN | 1001/sample-0162/record.json | 4 | jwt | same-line |  |
| Gitleaks default | FP | 1001/sample-0162/record.json | 4 | rule:generic-api-key | same-line |  |
| Gitleaks default | FN | 1001/sample-0163/record.ts | 4 | jwt | javascript |  |
| Gitleaks default | FN | 1001/sample-0165/record.json | 2 | private-key | same-line |  |
| Gitleaks default | FN | 1001/sample-0166/record.py | 2 | private-key | comment |  |
| Gitleaks default | FN | 1001/sample-0168/record.txt | 1 | jwt | plain |  |
| Gitleaks default | FN | 1001/sample-0169/record.conf | 3 | random-password | ini |  |
| Gitleaks default | FN | 1001/sample-0171/record.txt | 2 | jwt | plain |  |
| Gitleaks default | FN | 1001/sample-0172/record.ts | 4 | anthropic | javascript |  |
| Gitleaks default | FN | 1001/sample-0173/record.yaml | 4 | jwt | compose |  |
| Gitleaks default | FP | 1001/sample-0173/record.yaml | 4 | rule:generic-api-key | compose |  |
| Gitleaks default | FN | 1001/sample-0174/record.json | 2 | private-key | json |  |
| Gitleaks default | FN | 1001/sample-0175/record.env | 1 | generic-base64 | utf16 |  |
| Gitleaks default | FN | 1001/sample-0177/record.env | 3 | stripe | utf16 |  |
| Gitleaks default | FN | 1001/sample-0178/record.yaml | 4 | telegram | kubernetes |  |
| Gitleaks default | FN | 1001/sample-0180/record.yaml | 3 | pypi | yaml |  |
| Gitleaks default | FP | 1001/sample-0180/record.yaml | 3 | rule:generic-api-key | yaml |  |
| Gitleaks default | FN | 1001/sample-0181/record.ts | 3 | openai | javascript |  |
| Gitleaks default | FP | 1001/sample-0181/record.ts | 3 | rule:generic-api-key | javascript |  |
| Gitleaks default | FN | 1001/sample-0182/record.json | 2 | telegram | same-line |  |
| Gitleaks default | FN | 1001/sample-0183/record.json | 1 | generic-hex | same-line |  |
| Gitleaks default | FN | 1001/sample-0185/record.py | 1 | telegram | comment |  |
| Gitleaks default | FN | 1001/sample-0186/record.ini | 3 | telegram | crlf |  |
| Gitleaks default | FN | 1001/sample-0188/Dockerfile | 1 | passphrase | docker |  |
| Gitleaks default | FN | 1001/sample-0189/record.env | 3 | gitlab | utf16 |  |
| Gitleaks default | FN | 1001/sample-0191/record.yaml | 1 | jwt | yaml |  |
| Gitleaks default | FP | 1001/sample-0191/record.yaml | 1 | rule:generic-api-key | yaml |  |
| Gitleaks default | FN | 1001/sample-0193/record.env | 1 | github | utf16 |  |
| Gitleaks default | FN | 1001/sample-0194/record.tf | 3 | private-key | terraform |  |
| Gitleaks default | FN | 1001/sample-0196/record.env | 1 | aws | utf16 |  |
| Gitleaks default | FN | 1001/sample-0200/record.sh | 3 | openai | shell |  |
| Gitleaks default | FP | 1001/sample-0200/record.sh | 3 | rule:generic-api-key | shell |  |
| Gitleaks default | FN | 1001/sample-0201/record.ts | 4 | private-key | javascript |  |
| Gitleaks default | FN | 1001/sample-0205/record.env | 3 | openai | cp1251 |  |
| Gitleaks default | FP | 1001/sample-0205/record.env | 3 | rule:generic-api-key | cp1251 |  |
| Gitleaks default | FN | 1001/sample-0206/record.py | 2 | private-key | typed |  |
| Gitleaks default | FN | 1001/sample-0207/record.js | 1 | telegram | javascript |  |
| Gitleaks default | FN | 1001/sample-0208/record.sh | 1 | passphrase | shell |  |
| Gitleaks default | FN | 1001/sample-0210/record.ini | 2 | low-entropy | crlf |  |
| Gitleaks default | FN | 1001/sample-0211/record.json | 4 | random-password | same-line |  |
| Gitleaks default | FN | 1001/sample-0213/record.yaml | 4 | slack | kubernetes |  |
| Gitleaks default | FP | 1001/sample-0213/record.yaml | 4 | rule:generic-api-key | kubernetes |  |
| Gitleaks default | FN | 1001/sample-0217/record.env | 2 | pypi | utf16 |  |
| Gitleaks default | FN | 1001/sample-0222/record.py | 3 | anthropic | comment |  |
| Gitleaks default | FN | 1001/sample-0225/record.json | 4 | jwt | same-line |  |
| Gitleaks default | FN | 1001/sample-0225/record.json | 4 | jwt | same-line |  |
| Gitleaks default | FP | 1001/sample-0225/record.json | 4 | rule:generic-api-key | same-line |  |
| Gitleaks default | FP | 1001/sample-0225/record.json | 4 | rule:generic-api-key | same-line |  |
| Gitleaks default | FN | 1001/sample-0228/record.py | 4 | private-key | typed |  |
| Gitleaks default | FN | 1001/sample-0229/record.env | 2 | telegram | utf16 |  |
| Gitleaks default | FN | 1001/sample-0230/record.cfg | 2 | pypi | ini |  |
| Gitleaks default | FP | 1001/sample-0230/record.cfg | 2 | rule:generic-api-key | ini |  |
| Gitleaks default | FN | 1001/sample-0231/record.py | 1 | github | typed |  |
| Gitleaks default | FN | 1001/sample-0232/record.py | 2 | google | comment |  |
| Gitleaks default | FP | 1001/sample-0232/record.py | 2 | rule:gcp-api-key | comment |  |
| Gitleaks default | FN | 1001/sample-0233/record.yaml | 4 | pypi | kubernetes |  |
| Gitleaks default | FP | 1001/sample-0233/record.yaml | 4 | rule:generic-api-key | kubernetes |  |
| Gitleaks default | FN | 1001/sample-0234/record.json | 1 | slack | json |  |
| Gitleaks default | FP | 1001/sample-0234/record.json | 1 | rule:generic-api-key | json |  |
| Gitleaks default | FN | 1001/sample-0236/record.env | 3 | telegram | cp1251 |  |
| Gitleaks default | FN | 1001/sample-0237/record.ts | 2 | openai | javascript |  |
| Gitleaks default | FP | 1001/sample-0237/record.ts | 2 | rule:generic-api-key | javascript |  |
| Gitleaks default | FN | 1001/sample-0239/record.env | 3 | random-password | cp1251 |  |
| Gitleaks default | FN | 1001/sample-0242/record.yaml | 3 | openai | yaml |  |
| Gitleaks default | FP | 1001/sample-0242/record.yaml | 3 | rule:generic-api-key | yaml |  |
| Gitleaks default | FN | 1001/sample-0243/record.ts | 2 | pypi | javascript |  |
| Gitleaks default | FP | 1001/sample-0243/record.ts | 2 | rule:generic-api-key | javascript |  |
| Gitleaks default | FN | 1001/sample-0244/record.yaml | 4 | low-entropy | kubernetes |  |
| Gitleaks default | FN | 1001/sample-0245/record.json | 1 | anthropic | same-line |  |
| Gitleaks default | FN | 1001/sample-0245/record.json | 1 | telegram | same-line |  |
| Gitleaks default | FN | 1001/sample-0246/record.env | 1 | slack | utf16 |  |
| Gitleaks default | FN | 1001/sample-0247/record.ini | 3 | telegram | ini |  |
| Gitleaks default | FN | 1001/sample-0248/record.env | 1 | gitlab | utf16 |  |
| Gitleaks default | FN | 1001/sample-0251/record.json | 1 | slack | same-line |  |
| Gitleaks default | FN | 1001/sample-0253/record.env | 4 | pypi | env |  |
| Gitleaks default | FN | 1001/sample-0254/record.yaml | 3 | telegram | yaml |  |
| Gitleaks default | FN | 1001/sample-0255/record.env | 1 | passphrase | cp1251 |  |
| Gitleaks default | FN | 1001/sample-0258/record.py | 1 | anthropic | comment |  |
| Gitleaks default | FN | 1001/sample-0259/record.ts | 2 | jwt | javascript |  |
| Gitleaks default | FP | 1001/sample-0259/record.ts | 2 | rule:generic-api-key | javascript |  |
| Gitleaks default | FN | 1001/sample-0260/record.env | 2 | google | utf16 |  |
| Gitleaks default | FN | 1001/sample-0262/record.json | 2 | anthropic | same-line |  |
| Gitleaks default | FN | 1001/sample-0262/record.json | 2 | low-entropy | same-line |  |
| Gitleaks default | FN | 1001/sample-0265/record.conf | 4 | telegram | ini |  |
| Gitleaks default | FN | 1001/sample-0266/record.yaml | 4 | google | compose |  |
| Gitleaks default | FP | 1001/sample-0266/record.yaml | 4 | rule:gcp-api-key | compose |  |
| Gitleaks default | FN | 1001/sample-0267/record.py | 1 | low-entropy | typed |  |
| Gitleaks default | FN | 1001/sample-0268/record.js | 4 | database | javascript |  |
| Gitleaks default | FN | 1001/sample-0272/record.yaml | 4 | database | compose |  |
| Gitleaks default | FN | 1001/sample-0273/record.js | 4 | anthropic | javascript |  |
| Gitleaks default | FN | 1001/sample-0275/record.yaml | 4 | openai | kubernetes |  |
| Gitleaks default | FP | 1001/sample-0275/record.yaml | 4 | rule:generic-api-key | kubernetes |  |
| Gitleaks default | FN | 1001/sample-0276/record.env | 1 | pypi | utf16 |  |
| Gitleaks default | FN | 1001/sample-0277/record.env | 3 | anthropic | env |  |
| Gitleaks default | FN | 1001/sample-0278/record.py | 2 | generic-hex | typed |  |
| Gitleaks default | FN | 1001/sample-0279/record.env | 3 | slack | utf16 |  |
| Gitleaks default | FN | 1002/sample-0003/record.sh | 1 | random-password | shell |  |
| Gitleaks default | FN | 1002/sample-0004/record.env | 2 | google | env |  |
| Gitleaks default | FP | 1002/sample-0004/record.env | 2 | rule:gcp-api-key | env |  |
| Gitleaks default | FN | 1002/sample-0011/record.env | 4 | stripe | utf16 |  |
| Gitleaks default | FN | 1002/sample-0012/record.ini | 4 | telegram | crlf |  |
| Gitleaks default | FN | 1002/sample-0013/record.json | 4 | jwt | same-line |  |
| Gitleaks default | FN | 1002/sample-0013/record.json | 4 | slack | same-line |  |
| Gitleaks default | FP | 1002/sample-0013/record.json | 4 | rule:generic-api-key | same-line |  |
| Gitleaks default | FP | 1002/sample-0013/record.json | 4 | rule:generic-api-key | same-line |  |
| Gitleaks default | FN | 1002/sample-0016/record.yaml | 3 | private-key | yaml |  |
| Gitleaks default | FN | 1002/sample-0017/record.json | 1 | openai | same-line |  |
| Gitleaks default | FP | 1002/sample-0017/record.json | 1 | rule:generic-api-key | same-line |  |
| Gitleaks default | FN | 1002/sample-0018/record.sh | 3 | random-password | shell |  |
| Gitleaks default | FN | 1002/sample-0019/record.sh | 2 | passphrase | shell |  |
| Gitleaks default | FN | 1002/sample-0020/record.json | 3 | google | same-line |  |
| Gitleaks default | FP | 1002/sample-0020/record.json | 3 | rule:gcp-api-key | same-line |  |
| Gitleaks default | FN | 1002/sample-0022/record.ini | 2 | random-password | ini |  |
| Gitleaks default | FN | 1002/sample-0023/record.txt | 1 | anthropic | plain |  |
| Gitleaks default | FN | 1002/sample-0024/record.py | 4 | generic-hex | typed |  |
| Gitleaks default | FN | 1002/sample-0025/record.py | 2 | database | comment |  |
| Gitleaks default | FN | 1002/sample-0027/record.txt | 4 | openai | plain |  |
| Gitleaks default | FN | 1002/sample-0028/record.yaml | 4 | passphrase | yaml |  |
| Gitleaks default | FN | 1002/sample-0029/record.txt | 4 | anthropic | plain |  |
| Gitleaks default | FN | 1002/sample-0030/record.yaml | 4 | low-entropy | kubernetes |  |
| Gitleaks default | FN | 1002/sample-0032/record.json | 2 | low-entropy | same-line |  |
| Gitleaks default | FN | 1002/sample-0032/record.json | 2 | random-password | same-line |  |
| Gitleaks default | FN | 1002/sample-0033/record.properties | 4 | private-key | ini |  |
| Gitleaks default | FN | 1002/sample-0035/record.env | 2 | google | cp1251 |  |
| Gitleaks default | FP | 1002/sample-0035/record.env | 2 | rule:gcp-api-key | cp1251 |  |
| Gitleaks default | FN | 1002/sample-0037/record.ini | 2 | private-key | crlf |  |
| Gitleaks default | FN | 1002/sample-0039/record.py | 2 | random-password | typed |  |
| Gitleaks default | FN | 1002/sample-0042/record.json | 3 | passphrase | json |  |
| Gitleaks default | FP | 1002/sample-0044/record.tf | 2 | rule:hashicorp-tf-password | terraform |  |
| Gitleaks default | FN | 1002/sample-0045/record.txt | 1 | pypi | plain |  |
| Gitleaks default | FN | 1002/sample-0046/record.ts | 3 | private-key | javascript |  |
| Gitleaks default | FN | 1002/sample-0047/record.json | 1 | database | json |  |
| Gitleaks default | FN | 1002/sample-0048/record.cfg | 4 | pypi | ini |  |
| Gitleaks default | FP | 1002/sample-0048/record.cfg | 4 | rule:generic-api-key | ini |  |
| Gitleaks default | FN | 1002/sample-0049/record.env | 2 | generic-base64 | utf16 |  |
| Gitleaks default | FN | 1002/sample-0050/record.tf | 1 | low-entropy | terraform |  |
| Gitleaks default | FP | 1002/sample-0050/record.tf | 1 | rule:hashicorp-tf-password | terraform |  |
| Gitleaks default | FN | 1002/sample-0052/record.yaml | 4 | random-password | yaml |  |
| Gitleaks default | FN | 1002/sample-0053/record.py | 3 | slack | comment |  |
| Gitleaks default | FN | 1002/sample-0054/record.yaml | 1 | private-key | yaml |  |
| Gitleaks default | FN | 1002/sample-0055/record.env | 3 | jwt | env |  |
| Gitleaks default | FP | 1002/sample-0055/record.env | 3 | rule:generic-api-key | env |  |
| Gitleaks default | FN | 1002/sample-0057/record.py | 3 | google | comment |  |
| Gitleaks default | FP | 1002/sample-0057/record.py | 3 | rule:gcp-api-key | comment |  |
| Gitleaks default | FN | 1002/sample-0058/Dockerfile | 4 | pypi | docker |  |
| Gitleaks default | FP | 1002/sample-0058/Dockerfile | 4 | rule:generic-api-key | docker |  |
| Gitleaks default | FN | 1002/sample-0061/record.env | 3 | private-key | utf16 |  |
| Gitleaks default | FN | 1002/sample-0062/record.json | 3 | openai | same-line |  |
| Gitleaks default | FP | 1002/sample-0062/record.json | 3 | rule:generic-api-key | same-line |  |
| Gitleaks default | FN | 1002/sample-0063/record.yaml | 4 | private-key | kubernetes |  |
| Gitleaks default | FN | 1002/sample-0064/record.json | 1 | random-password | same-line |  |
| Gitleaks default | FN | 1002/sample-0065/record.properties | 4 | private-key | ini |  |
| Gitleaks default | FN | 1002/sample-0068/record.sh | 4 | passphrase | shell |  |
| Gitleaks default | FN | 1002/sample-0069/record.ts | 1 | private-key | javascript |  |
| Gitleaks default | FN | 1002/sample-0070/record.json | 3 | low-entropy | same-line |  |
| Gitleaks default | FN | 1002/sample-0070/record.json | 3 | telegram | same-line |  |
| Gitleaks default | FN | 1002/sample-0075/record.yaml | 4 | telegram | kubernetes |  |
| Gitleaks default | FN | 1002/sample-0079/record.yaml | 4 | random-password | kubernetes |  |
| Gitleaks default | FN | 1002/sample-0081/record.cfg | 1 | anthropic | ini |  |
| Gitleaks default | FN | 1002/sample-0082/record.yaml | 4 | google | kubernetes |  |
| Gitleaks default | FP | 1002/sample-0082/record.yaml | 4 | rule:gcp-api-key | kubernetes |  |
| Gitleaks default | FN | 1002/sample-0083/record.env | 1 | openai | env |  |
| Gitleaks default | FP | 1002/sample-0083/record.env | 1 | rule:generic-api-key | env |  |
| Gitleaks default | FN | 1002/sample-0084/record.tf | 1 | database | terraform |  |
| Gitleaks default | FN | 1002/sample-0085/record.env | 4 | slack | utf16 |  |
| Gitleaks default | FN | 1002/sample-0086/record.tf | 3 | anthropic | terraform |  |
| Gitleaks default | FN | 1002/sample-0087/record.yaml | 2 | low-entropy | yaml |  |
| Gitleaks default | FN | 1002/sample-0088/record.json | 1 | openai | json |  |
| Gitleaks default | FP | 1002/sample-0088/record.json | 1 | rule:generic-api-key | json |  |
| Gitleaks default | FN | 1002/sample-0091/record.yaml | 4 | jwt | kubernetes |  |
| Gitleaks default | FP | 1002/sample-0091/record.yaml | 4 | rule:generic-api-key | kubernetes |  |
| Gitleaks default | FN | 1002/sample-0092/record.ini | 2 | low-entropy | crlf |  |
| Gitleaks default | FN | 1002/sample-0093/record.env | 3 | google | cp1251 |  |
| Gitleaks default | FP | 1002/sample-0093/record.env | 3 | rule:gcp-api-key | cp1251 |  |
| Gitleaks default | FN | 1002/sample-0095/record.js | 1 | random-password | javascript |  |
| Gitleaks default | FN | 1002/sample-0097/record.tf | 3 | pypi | terraform |  |
| Gitleaks default | FP | 1002/sample-0097/record.tf | 3 | rule:generic-api-key | terraform |  |
| Gitleaks default | FN | 1002/sample-0098/record.yaml | 4 | passphrase | kubernetes |  |
| Gitleaks default | FN | 1002/sample-0099/record.sh | 4 | anthropic | shell |  |
| Gitleaks default | FN | 1002/sample-0101/record.env | 3 | generic-base64 | utf16 |  |
| Gitleaks default | FN | 1002/sample-0103/record.env | 2 | jwt | utf16 |  |
| Gitleaks default | FN | 1002/sample-0105/record.json | 4 | pypi | json |  |
| Gitleaks default | FP | 1002/sample-0105/record.json | 4 | rule:generic-api-key | json |  |
| Gitleaks default | FN | 1002/sample-0106/record.sh | 3 | database | shell |  |
| Gitleaks default | FN | 1002/sample-0107/record.env | 4 | google | utf16 |  |
| Gitleaks default | FN | 1002/sample-0108/Dockerfile | 1 | random-password | docker |  |
| Gitleaks default | FN | 1002/sample-0109/record.ini | 2 | generic-hex | ini |  |
| Gitleaks default | FN | 1002/sample-0110/record.json | 1 | google | same-line |  |
| Gitleaks default | FP | 1002/sample-0110/record.json | 1 | rule:gcp-api-key | same-line |  |
| Gitleaks default | FN | 1002/sample-0111/record.ini | 3 | random-password | crlf |  |
| Gitleaks default | FN | 1002/sample-0113/record.py | 4 | passphrase | typed |  |
| Gitleaks default | FN | 1002/sample-0115/record.sh | 4 | private-key | shell |  |
| Gitleaks default | FN | 1002/sample-0117/record.env | 1 | slack | cp1251 |  |
| Gitleaks default | FP | 1002/sample-0117/record.env | 1 | rule:generic-api-key | cp1251 |  |
| Gitleaks default | FN | 1002/sample-0118/Dockerfile | 3 | jwt | docker |  |
| Gitleaks default | FN | 1002/sample-0121/record.sh | 1 | github | shell |  |
| Gitleaks default | FN | 1002/sample-0122/record.json | 3 | jwt | same-line |  |
| Gitleaks default | FP | 1002/sample-0122/record.json | 3 | rule:generic-api-key | same-line |  |
| Gitleaks default | FN | 1002/sample-0124/record.yaml | 4 | google | kubernetes |  |
| Gitleaks default | FP | 1002/sample-0124/record.yaml | 4 | rule:gcp-api-key | kubernetes |  |
| Gitleaks default | FN | 1002/sample-0125/record.py | 2 | anthropic | comment |  |
| Gitleaks default | FN | 1002/sample-0126/record.sh | 1 | pypi | shell |  |
| Gitleaks default | FP | 1002/sample-0126/record.sh | 1 | rule:generic-api-key | shell |  |
| Gitleaks default | FN | 1002/sample-0127/Dockerfile | 3 | database | docker |  |
| Gitleaks default | FN | 1002/sample-0128/record.ini | 1 | database | crlf |  |
| Gitleaks default | FN | 1002/sample-0129/record.py | 4 | low-entropy | typed |  |
| Gitleaks default | FN | 1002/sample-0130/record.json | 2 | random-password | same-line |  |
| Gitleaks default | FN | 1002/sample-0131/record.env | 1 | pypi | utf16 |  |
| Gitleaks default | FN | 1002/sample-0133/record.env | 2 | generic-base64 | utf16 |  |
| Gitleaks default | FN | 1002/sample-0135/record.js | 4 | openai | javascript |  |
| Gitleaks default | FP | 1002/sample-0135/record.js | 4 | rule:generic-api-key | javascript |  |
| Gitleaks default | FN | 1002/sample-0136/record.sh | 4 | database | shell |  |
| Gitleaks default | FN | 1002/sample-0137/record.ini | 2 | passphrase | crlf |  |
| Gitleaks default | FN | 1002/sample-0138/record.ts | 1 | pypi | javascript |  |
| Gitleaks default | FP | 1002/sample-0138/record.ts | 1 | rule:generic-api-key | javascript |  |
| Gitleaks default | FN | 1002/sample-0139/Dockerfile | 4 | github | docker |  |
| Gitleaks default | FN | 1002/sample-0140/record.sh | 1 | anthropic | shell |  |
| Gitleaks default | FN | 1002/sample-0142/record.conf | 3 | low-entropy | ini |  |
| Gitleaks default | FN | 1002/sample-0143/record.json | 2 | google | json |  |
| Gitleaks default | FP | 1002/sample-0143/record.json | 2 | rule:gcp-api-key | json |  |
| Gitleaks default | FN | 1002/sample-0145/record.txt | 2 | anthropic | plain |  |
| Gitleaks default | FN | 1002/sample-0146/record.env | 2 | passphrase | utf16 |  |
| Gitleaks default | FN | 1002/sample-0147/record.json | 1 | random-password | json |  |
| Gitleaks default | FN | 1002/sample-0149/record.py | 2 | random-password | typed |  |
| Gitleaks default | FN | 1002/sample-0150/record.sh | 2 | private-key | shell |  |
| Gitleaks default | FN | 1002/sample-0152/record.env | 4 | jwt | env |  |
| Gitleaks default | FP | 1002/sample-0152/record.env | 4 | rule:generic-api-key | env |  |
| Gitleaks default | FN | 1002/sample-0153/record.yaml | 4 | passphrase | kubernetes |  |
| Gitleaks default | FN | 1002/sample-0155/record.json | 1 | random-password | json |  |
| Gitleaks default | FN | 1002/sample-0156/record.ini | 1 | jwt | crlf |  |
| Gitleaks default | FP | 1002/sample-0156/record.ini | 1 | rule:generic-api-key | crlf |  |
| Gitleaks default | FN | 1002/sample-0157/record.json | 4 | openai | json |  |
| Gitleaks default | FP | 1002/sample-0157/record.json | 4 | rule:generic-api-key | json |  |
| Gitleaks default | FN | 1002/sample-0158/record.yaml | 4 | openai | kubernetes |  |
| Gitleaks default | FP | 1002/sample-0158/record.yaml | 4 | rule:generic-api-key | kubernetes |  |
| Gitleaks default | FN | 1002/sample-0159/record.json | 4 | passphrase | same-line |  |
| Gitleaks default | FN | 1002/sample-0159/record.json | 4 | private-key | same-line |  |
| Gitleaks default | FN | 1002/sample-0160/record.cfg | 1 | low-entropy | ini |  |
| Gitleaks default | FN | 1002/sample-0161/record.tf | 1 | jwt | terraform |  |
| Gitleaks default | FP | 1002/sample-0161/record.tf | 1 | rule:generic-api-key | terraform |  |
| Gitleaks default | FN | 1002/sample-0163/record.env | 1 | npm | utf16 |  |
| Gitleaks default | FN | 1002/sample-0164/record.ini | 3 | google | crlf |  |
| Gitleaks default | FP | 1002/sample-0164/record.ini | 3 | rule:gcp-api-key | crlf |  |
| Gitleaks default | FN | 1002/sample-0165/Dockerfile | 1 | generic-base64 | docker |  |
| Gitleaks default | FP | 1002/sample-0166/record.tf | 1 | rule:hashicorp-tf-password | terraform |  |
| Gitleaks default | FN | 1002/sample-0167/record.yaml | 1 | jwt | yaml |  |
| Gitleaks default | FP | 1002/sample-0167/record.yaml | 1 | rule:generic-api-key | yaml |  |
| Gitleaks default | FN | 1002/sample-0168/record.env | 3 | random-password | utf16 |  |
| Gitleaks default | FN | 1002/sample-0169/record.json | 3 | anthropic | same-line |  |
| Gitleaks default | FN | 1002/sample-0169/record.json | 3 | database | same-line |  |
| Gitleaks default | FN | 1002/sample-0171/record.yaml | 4 | openai | compose |  |
| Gitleaks default | FP | 1002/sample-0171/record.yaml | 4 | rule:generic-api-key | compose |  |
| Gitleaks default | FN | 1002/sample-0172/Dockerfile | 4 | openai | docker |  |
| Gitleaks default | FP | 1002/sample-0172/Dockerfile | 4 | rule:generic-api-key | docker |  |
| Gitleaks default | FN | 1002/sample-0173/record.env | 3 | telegram | cp1251 |  |
| Gitleaks default | FN | 1002/sample-0174/record.yaml | 4 | passphrase | compose |  |
| Gitleaks default | FN | 1002/sample-0175/record.json | 1 | github | json |  |
| Gitleaks default | FN | 1002/sample-0176/record.env | 4 | github | utf16 |  |
| Gitleaks default | FN | 1002/sample-0177/record.yaml | 4 | private-key | compose |  |
| Gitleaks default | FN | 1002/sample-0178/record.env | 2 | private-key | cp1251 |  |
| Gitleaks default | FN | 1002/sample-0181/record.env | 1 | database | cp1251 |  |
| Gitleaks default | FN | 1002/sample-0185/record.sh | 2 | private-key | shell |  |
| Gitleaks default | FN | 1002/sample-0186/record.yaml | 4 | google | yaml |  |
| Gitleaks default | FP | 1002/sample-0186/record.yaml | 4 | rule:gcp-api-key | yaml |  |
| Gitleaks default | FN | 1002/sample-0189/record.env | 4 | slack | cp1251 |  |
| Gitleaks default | FP | 1002/sample-0189/record.env | 4 | rule:generic-api-key | cp1251 |  |
| Gitleaks default | FN | 1002/sample-0191/record.env | 2 | aws | utf16 |  |
| Gitleaks default | FN | 1002/sample-0192/record.txt | 3 | slack | plain |  |
| Gitleaks default | FN | 1002/sample-0193/record.tf | 1 | jwt | terraform |  |
| Gitleaks default | FN | 1002/sample-0194/record.env | 4 | low-entropy | env |  |
| Gitleaks default | FN | 1002/sample-0195/record.txt | 2 | telegram | plain |  |
| Gitleaks default | FN | 1002/sample-0196/record.js | 3 | private-key | javascript |  |
| Gitleaks default | FN | 1002/sample-0199/record.ini | 4 | low-entropy | crlf |  |
| Gitleaks default | FN | 1002/sample-0200/record.yaml | 4 | github | kubernetes |  |
| Gitleaks default | FN | 1002/sample-0202/record.py | 3 | database | comment |  |
| Gitleaks default | FN | 1002/sample-0205/record.yaml | 1 | pypi | yaml |  |
| Gitleaks default | FP | 1002/sample-0205/record.yaml | 1 | rule:generic-api-key | yaml |  |
| Gitleaks default | FN | 1002/sample-0206/record.json | 2 | jwt | json |  |
| Gitleaks default | FP | 1002/sample-0206/record.json | 2 | rule:generic-api-key | json |  |
| Gitleaks default | FN | 1002/sample-0208/record.sh | 1 | telegram | shell |  |
| Gitleaks default | FN | 1002/sample-0210/record.sh | 4 | private-key | shell |  |
| Gitleaks default | FN | 1002/sample-0211/record.json | 4 | pypi | same-line |  |
| Gitleaks default | FP | 1002/sample-0211/record.json | 4 | rule:generic-api-key | same-line |  |
| Gitleaks default | FN | 1002/sample-0212/record.json | 4 | anthropic | same-line |  |
| Gitleaks default | FN | 1002/sample-0215/record.yaml | 2 | telegram | yaml |  |
| Gitleaks default | FN | 1002/sample-0216/record.yaml | 4 | openai | kubernetes |  |
| Gitleaks default | FP | 1002/sample-0216/record.yaml | 4 | rule:generic-api-key | kubernetes |  |
| Gitleaks default | FN | 1002/sample-0219/record.json | 1 | google | same-line |  |
| Gitleaks default | FN | 1002/sample-0219/record.json | 1 | jwt | same-line |  |
| Gitleaks default | FP | 1002/sample-0219/record.json | 1 | rule:gcp-api-key | same-line |  |
| Gitleaks default | FP | 1002/sample-0219/record.json | 1 | rule:generic-api-key | same-line |  |
| Gitleaks default | FN | 1002/sample-0220/Dockerfile | 1 | slack | docker |  |
| Gitleaks default | FP | 1002/sample-0220/Dockerfile | 1 | rule:generic-api-key | docker |  |
| Gitleaks default | FN | 1002/sample-0223/record.yaml | 4 | jwt | kubernetes |  |
| Gitleaks default | FP | 1002/sample-0223/record.yaml | 4 | rule:generic-api-key | kubernetes |  |
| Gitleaks default | FN | 1002/sample-0224/record.yaml | 4 | github | kubernetes |  |
| Gitleaks default | FN | 1002/sample-0226/record.env | 2 | jwt | cp1251 |  |
| Gitleaks default | FP | 1002/sample-0226/record.env | 2 | rule:generic-api-key | cp1251 |  |
| Gitleaks default | FN | 1002/sample-0227/record.yaml | 4 | private-key | compose |  |
| Gitleaks default | FN | 1002/sample-0229/record.ini | 4 | google | crlf |  |
| Gitleaks default | FP | 1002/sample-0229/record.ini | 4 | rule:gcp-api-key | crlf |  |
| Gitleaks default | FN | 1002/sample-0230/record.env | 3 | jwt | utf16 |  |
| Gitleaks default | FN | 1002/sample-0233/record.yaml | 4 | google | kubernetes |  |
| Gitleaks default | FP | 1002/sample-0233/record.yaml | 4 | rule:gcp-api-key | kubernetes |  |
| Gitleaks default | FN | 1002/sample-0235/record.yaml | 2 | passphrase | yaml |  |
| Gitleaks default | FN | 1002/sample-0237/record.sh | 3 | google | shell |  |
| Gitleaks default | FP | 1002/sample-0237/record.sh | 3 | rule:gcp-api-key | shell |  |
| Gitleaks default | FN | 1002/sample-0238/record.yaml | 4 | telegram | compose |  |
| Gitleaks default | FN | 1002/sample-0239/record.json | 4 | github | json |  |
| Gitleaks default | FN | 1002/sample-0240/record.py | 2 | slack | typed |  |
| Gitleaks default | FN | 1002/sample-0241/Dockerfile | 1 | passphrase | docker |  |
| Gitleaks default | FN | 1002/sample-0243/record.env | 3 | jwt | utf16 |  |
| Gitleaks default | FN | 1002/sample-0244/record.yaml | 2 | telegram | yaml |  |
| Gitleaks default | FN | 1002/sample-0245/record.env | 4 | random-password | env |  |
| Gitleaks default | FN | 1002/sample-0246/record.env | 4 | telegram | utf16 |  |
| Gitleaks default | FN | 1002/sample-0248/record.sh | 2 | passphrase | shell |  |
| Gitleaks default | FN | 1002/sample-0249/record.yaml | 4 | private-key | compose |  |
| Gitleaks default | FN | 1002/sample-0250/record.env | 3 | jwt | utf16 |  |
| Gitleaks default | FN | 1002/sample-0251/record.py | 1 | database | comment |  |
| Gitleaks default | FN | 1002/sample-0252/record.py | 3 | private-key | comment |  |
| Gitleaks default | FN | 1002/sample-0253/record.json | 3 | jwt | json |  |
| Gitleaks default | FP | 1002/sample-0253/record.json | 3 | rule:generic-api-key | json |  |
| Gitleaks default | FN | 1002/sample-0254/record.env | 1 | aws | utf16 |  |
| Gitleaks default | FN | 1002/sample-0256/record.env | 3 | low-entropy | cp1251 |  |
| Gitleaks default | FN | 1002/sample-0259/record.yaml | 1 | database | yaml |  |
| Gitleaks default | FN | 1002/sample-0263/Dockerfile | 4 | telegram | docker |  |
| Gitleaks default | FN | 1002/sample-0264/record.yaml | 4 | private-key | compose |  |
| Gitleaks default | FN | 1002/sample-0266/record.py | 2 | pypi | typed |  |
| Gitleaks default | FN | 1002/sample-0267/record.tf | 3 | anthropic | terraform |  |
| Gitleaks default | FN | 1002/sample-0268/record.env | 1 | anthropic | cp1251 |  |
| Gitleaks default | FN | 1002/sample-0269/record.env | 1 | passphrase | cp1251 |  |
| Gitleaks default | FN | 1002/sample-0270/record.tf | 4 | jwt | terraform |  |
| Gitleaks default | FP | 1002/sample-0270/record.tf | 4 | rule:generic-api-key | terraform |  |
| Gitleaks default | FN | 1002/sample-0271/Dockerfile | 2 | low-entropy | docker |  |
| Gitleaks default | FN | 1002/sample-0272/Dockerfile | 2 | telegram | docker |  |
| Gitleaks default | FN | 1002/sample-0274/record.yaml | 4 | private-key | compose |  |
| Gitleaks default | FN | 1002/sample-0276/record.env | 1 | pypi | env |  |
| Gitleaks default | FP | 1002/sample-0276/record.env | 1 | rule:generic-api-key | env |  |
| Gitleaks default | FN | 1002/sample-0277/record.conf | 1 | database | ini |  |
| Gitleaks default | FN | 1002/sample-0280/record.yaml | 4 | pypi | kubernetes |  |
| Gitleaks default | FP | 1002/sample-0280/record.yaml | 4 | rule:generic-api-key | kubernetes |  |
| Gitleaks default | FN | 1003/sample-0000/record.yaml | 4 | generic-hex | kubernetes |  |
| Gitleaks default | FN | 1003/sample-0004/record.env | 3 | private-key | utf16 |  |
| Gitleaks default | FN | 1003/sample-0005/record.env | 4 | generic-hex | utf16 |  |
| Gitleaks default | FN | 1003/sample-0010/record.env | 3 | slack | utf16 |  |
| Gitleaks default | FN | 1003/sample-0011/record.py | 1 | private-key | comment |  |
| Gitleaks default | FN | 1003/sample-0013/record.json | 2 | anthropic | json |  |
| Gitleaks default | FN | 1003/sample-0014/record.cfg | 4 | low-entropy | ini |  |
| Gitleaks default | FN | 1003/sample-0015/record.sh | 3 | google | shell |  |
| Gitleaks default | FP | 1003/sample-0015/record.sh | 3 | rule:gcp-api-key | shell |  |
| Gitleaks default | FN | 1003/sample-0018/record.tf | 4 | random-password | terraform |  |
| Gitleaks default | FN | 1003/sample-0019/record.yaml | 4 | random-password | kubernetes |  |
| Gitleaks default | FN | 1003/sample-0021/record.env | 2 | stripe | utf16 |  |
| Gitleaks default | FN | 1003/sample-0022/record.conf | 3 | random-password | ini |  |
| Gitleaks default | FN | 1003/sample-0023/record.json | 4 | passphrase | json |  |
| Gitleaks default | FN | 1003/sample-0025/record.json | 4 | database | json |  |
| Gitleaks default | FN | 1003/sample-0026/record.tf | 4 | github | terraform |  |
| Gitleaks default | FN | 1003/sample-0027/record.env | 2 | gitlab | utf16 |  |
| Gitleaks default | FN | 1003/sample-0028/record.json | 3 | private-key | same-line |  |
| Gitleaks default | FN | 1003/sample-0029/record.txt | 1 | google | plain |  |
| Gitleaks default | FP | 1003/sample-0029/record.txt | 1 | rule:gcp-api-key | plain |  |
| Gitleaks default | FN | 1003/sample-0031/record.env | 4 | openai | utf16 |  |
| Gitleaks default | FN | 1003/sample-0034/record.env | 2 | private-key | env |  |
| Gitleaks default | FN | 1003/sample-0035/record.env | 2 | jwt | cp1251 |  |
| Gitleaks default | FP | 1003/sample-0035/record.env | 2 | rule:generic-api-key | cp1251 |  |
| Gitleaks default | FN | 1003/sample-0037/record.env | 4 | openai | cp1251 |  |
| Gitleaks default | FP | 1003/sample-0037/record.env | 4 | rule:generic-api-key | cp1251 |  |
| Gitleaks default | FN | 1003/sample-0039/record.env | 4 | private-key | utf16 |  |
| Gitleaks default | FN | 1003/sample-0040/record.yaml | 4 | low-entropy | compose |  |
| Gitleaks default | FN | 1003/sample-0041/record.py | 3 | generic-base64 | typed |  |
| Gitleaks default | FN | 1003/sample-0042/record.tf | 2 | random-password | terraform |  |
| Gitleaks default | FN | 1003/sample-0043/record.txt | 3 | openai | plain |  |
| Gitleaks default | FN | 1003/sample-0045/record.json | 3 | anthropic | json |  |
| Gitleaks default | FN | 1003/sample-0046/record.env | 3 | google | env |  |
| Gitleaks default | FP | 1003/sample-0046/record.env | 3 | rule:gcp-api-key | env |  |
| Gitleaks default | FN | 1003/sample-0047/Dockerfile | 4 | pypi | docker |  |
| Gitleaks default | FN | 1003/sample-0048/record.tf | 3 | openai | terraform |  |
| Gitleaks default | FP | 1003/sample-0048/record.tf | 3 | rule:generic-api-key | terraform |  |
| Gitleaks default | FN | 1003/sample-0050/record.tf | 4 | google | terraform |  |
| Gitleaks default | FP | 1003/sample-0050/record.tf | 4 | rule:gcp-api-key | terraform |  |
| Gitleaks default | FN | 1003/sample-0053/record.tf | 4 | telegram | terraform |  |
| Gitleaks default | FN | 1003/sample-0054/record.py | 1 | telegram | typed |  |
| Gitleaks default | FN | 1003/sample-0055/record.conf | 4 | openai | ini |  |
| Gitleaks default | FP | 1003/sample-0055/record.conf | 4 | rule:generic-api-key | ini |  |
| Gitleaks default | FN | 1003/sample-0056/record.json | 4 | anthropic | same-line |  |
| Gitleaks default | FN | 1003/sample-0056/record.json | 4 | pypi | same-line |  |
| Gitleaks default | FP | 1003/sample-0056/record.json | 4 | rule:generic-api-key | same-line |  |
| Gitleaks default | FN | 1003/sample-0058/record.json | 4 | generic-base64 | same-line |  |
| Gitleaks default | FN | 1003/sample-0058/record.json | 4 | random-password | same-line |  |
| Gitleaks default | FN | 1003/sample-0059/record.ini | 4 | passphrase | crlf |  |
| Gitleaks default | FN | 1003/sample-0060/record.py | 1 | passphrase | typed |  |
| Gitleaks default | FN | 1003/sample-0062/record.tf | 1 | private-key | terraform |  |
| Gitleaks default | FN | 1003/sample-0063/record.env | 1 | database | utf16 |  |
| Gitleaks default | FN | 1003/sample-0064/record.yaml | 4 | random-password | compose |  |
| Gitleaks default | FN | 1003/sample-0067/record.json | 1 | passphrase | json |  |
| Gitleaks default | FN | 1003/sample-0068/record.tf | 1 | telegram | terraform |  |
| Gitleaks default | FN | 1003/sample-0072/record.json | 3 | jwt | same-line |  |
| Gitleaks default | FP | 1003/sample-0072/record.json | 3 | rule:generic-api-key | same-line |  |
| Gitleaks default | FN | 1003/sample-0073/record.env | 3 | telegram | cp1251 |  |
| Gitleaks default | FN | 1003/sample-0075/Dockerfile | 2 | database | docker |  |
| Gitleaks default | FN | 1003/sample-0079/record.sh | 1 | google | shell |  |
| Gitleaks default | FP | 1003/sample-0079/record.sh | 1 | rule:gcp-api-key | shell |  |
| Gitleaks default | FN | 1003/sample-0080/record.py | 2 | pypi | comment |  |
| Gitleaks default | FN | 1003/sample-0082/record.yaml | 4 | pypi | kubernetes |  |
| Gitleaks default | FP | 1003/sample-0082/record.yaml | 4 | rule:generic-api-key | kubernetes |  |
| Gitleaks default | FN | 1003/sample-0083/record.env | 1 | anthropic | utf16 |  |
| Gitleaks default | FN | 1003/sample-0084/record.yaml | 4 | passphrase | kubernetes |  |
| Gitleaks default | FN | 1003/sample-0086/record.ini | 1 | telegram | crlf |  |
| Gitleaks default | FN | 1003/sample-0087/record.sh | 4 | pypi | shell |  |
| Gitleaks default | FP | 1003/sample-0087/record.sh | 4 | rule:generic-api-key | shell |  |
| Gitleaks default | FN | 1003/sample-0088/record.ts | 3 | random-password | javascript |  |
| Gitleaks default | FN | 1003/sample-0090/Dockerfile | 2 | database | docker |  |
| Gitleaks default | FN | 1003/sample-0091/record.json | 4 | openai | same-line |  |
| Gitleaks default | FP | 1003/sample-0091/record.json | 4 | rule:generic-api-key | same-line |  |
| Gitleaks default | FN | 1003/sample-0092/record.env | 3 | stripe | utf16 |  |
| Gitleaks default | FN | 1003/sample-0093/record.yaml | 1 | low-entropy | yaml |  |
| Gitleaks default | FN | 1003/sample-0096/record.sh | 4 | database | shell |  |
| Gitleaks default | FN | 1003/sample-0097/record.json | 3 | database | json |  |
| Gitleaks default | FN | 1003/sample-0099/record.tf | 3 | jwt | terraform |  |
| Gitleaks default | FP | 1003/sample-0099/record.tf | 3 | rule:generic-api-key | terraform |  |
| Gitleaks default | FN | 1003/sample-0100/record.js | 1 | private-key | javascript |  |
| Gitleaks default | FN | 1003/sample-0101/record.yaml | 4 | github | compose |  |
| Gitleaks default | FN | 1003/sample-0102/record.sh | 4 | passphrase | shell |  |
| Gitleaks default | FN | 1003/sample-0105/record.env | 2 | generic-base64 | utf16 |  |
| Gitleaks default | FN | 1003/sample-0107/record.sh | 3 | low-entropy | shell |  |
| Gitleaks default | FN | 1003/sample-0109/record.json | 1 | private-key | same-line |  |
| Gitleaks default | FN | 1003/sample-0110/record.tf | 2 | passphrase | terraform |  |
| Gitleaks default | FP | 1003/sample-0110/record.tf | 2 | rule:hashicorp-tf-password | terraform |  |
| Gitleaks default | FN | 1003/sample-0116/record.env | 1 | anthropic | env |  |
| Gitleaks default | FN | 1003/sample-0118/record.env | 1 | low-entropy | env |  |
| Gitleaks default | FN | 1003/sample-0120/record.sh | 4 | jwt | shell |  |
| Gitleaks default | FP | 1003/sample-0120/record.sh | 4 | rule:generic-api-key | shell |  |
| Gitleaks default | FN | 1003/sample-0122/record.yaml | 4 | anthropic | compose |  |
| Gitleaks default | FN | 1003/sample-0123/record.ts | 4 | telegram | javascript |  |
| Gitleaks default | FN | 1003/sample-0126/record.ini | 4 | telegram | crlf |  |
| Gitleaks default | FN | 1003/sample-0127/Dockerfile | 4 | pypi | docker |  |
| Gitleaks default | FP | 1003/sample-0127/Dockerfile | 4 | rule:generic-api-key | docker |  |
| Gitleaks default | FN | 1003/sample-0129/record.env | 2 | database | cp1251 |  |
| Gitleaks default | FN | 1003/sample-0130/record.json | 2 | anthropic | same-line |  |
| Gitleaks default | FN | 1003/sample-0131/record.env | 1 | passphrase | utf16 |  |
| Gitleaks default | FN | 1003/sample-0134/record.js | 3 | database | javascript |  |
| Gitleaks default | FN | 1003/sample-0135/record.yaml | 4 | private-key | yaml |  |
| Gitleaks default | FN | 1003/sample-0136/record.ts | 1 | pypi | javascript |  |
| Gitleaks default | FP | 1003/sample-0136/record.ts | 1 | rule:generic-api-key | javascript |  |
| Gitleaks default | FN | 1003/sample-0137/Dockerfile | 1 | database | docker |  |
| Gitleaks default | FN | 1003/sample-0138/record.sh | 4 | openai | shell |  |
| Gitleaks default | FP | 1003/sample-0138/record.sh | 4 | rule:generic-api-key | shell |  |
| Gitleaks default | FN | 1003/sample-0139/record.yaml | 4 | passphrase | compose |  |
| Gitleaks default | FN | 1003/sample-0141/record.json | 2 | telegram | json |  |
| Gitleaks default | FN | 1003/sample-0142/record.ts | 1 | low-entropy | javascript |  |
| Gitleaks default | FN | 1003/sample-0144/record.js | 2 | low-entropy | javascript |  |
| Gitleaks default | FN | 1003/sample-0145/record.ini | 3 | telegram | crlf |  |
| Gitleaks default | FN | 1003/sample-0146/record.js | 2 | telegram | javascript |  |
| Gitleaks default | FN | 1003/sample-0149/record.ini | 4 | anthropic | crlf |  |
| Gitleaks default | FN | 1003/sample-0150/record.env | 2 | database | utf16 |  |
| Gitleaks default | FN | 1003/sample-0151/record.py | 3 | anthropic | typed |  |
| Gitleaks default | FN | 1003/sample-0152/Dockerfile | 1 | generic-base64 | docker |  |
| Gitleaks default | FN | 1003/sample-0153/record.py | 1 | anthropic | comment |  |
| Gitleaks default | FN | 1003/sample-0154/record.env | 2 | pypi | utf16 |  |
| Gitleaks default | FN | 1003/sample-0155/record.env | 1 | jwt | cp1251 |  |
| Gitleaks default | FP | 1003/sample-0155/record.env | 1 | rule:generic-api-key | cp1251 |  |
| Gitleaks default | FN | 1003/sample-0157/record.json | 3 | anthropic | json |  |
| Gitleaks default | FN | 1003/sample-0158/record.py | 1 | google | typed |  |
| Gitleaks default | FP | 1003/sample-0158/record.py | 1 | rule:gcp-api-key | typed |  |
| Gitleaks default | FN | 1003/sample-0159/record.js | 1 | private-key | javascript |  |
| Gitleaks default | FN | 1003/sample-0160/record.tf | 4 | telegram | terraform |  |
| Gitleaks default | FN | 1003/sample-0161/record.env | 1 | private-key | utf16 |  |
| Gitleaks default | FN | 1003/sample-0162/record.json | 3 | openai | same-line |  |
| Gitleaks default | FN | 1003/sample-0162/record.json | 3 | github | same-line |  |
| Gitleaks default | FP | 1003/sample-0162/record.json | 3 | rule:generic-api-key | same-line |  |
| Gitleaks default | FP | 1003/sample-0163/record.tf | 2 | rule:hashicorp-tf-password | terraform |  |
| Gitleaks default | FN | 1003/sample-0164/record.py | 3 | database | comment |  |
| Gitleaks default | FN | 1003/sample-0165/record.ini | 3 | random-password | crlf |  |
| Gitleaks default | FN | 1003/sample-0166/record.env | 3 | jwt | utf16 |  |
| Gitleaks default | FN | 1003/sample-0169/record.ini | 2 | anthropic | crlf |  |
| Gitleaks default | FN | 1003/sample-0170/record.json | 4 | low-entropy | json |  |
| Gitleaks default | FN | 1003/sample-0173/record.env | 2 | slack | utf16 |  |
| Gitleaks default | FN | 1003/sample-0174/record.yaml | 4 | jwt | kubernetes |  |
| Gitleaks default | FP | 1003/sample-0174/record.yaml | 4 | rule:generic-api-key | kubernetes |  |
| Gitleaks default | FN | 1003/sample-0176/record.ini | 3 | telegram | crlf |  |
| Gitleaks default | FN | 1003/sample-0177/record.tf | 2 | database | terraform |  |
| Gitleaks default | FN | 1003/sample-0179/record.sh | 4 | low-entropy | shell |  |
| Gitleaks default | FN | 1003/sample-0181/record.json | 4 | anthropic | same-line |  |
| Gitleaks default | FN | 1003/sample-0181/record.json | 4 | pypi | same-line |  |
| Gitleaks default | FP | 1003/sample-0181/record.json | 4 | rule:generic-api-key | same-line |  |
| Gitleaks default | FN | 1003/sample-0182/record.yaml | 4 | anthropic | yaml |  |
| Gitleaks default | FN | 1003/sample-0185/record.sh | 4 | google | shell |  |
| Gitleaks default | FP | 1003/sample-0185/record.sh | 4 | rule:gcp-api-key | shell |  |
| Gitleaks default | FN | 1003/sample-0186/record.json | 1 | private-key | json |  |
| Gitleaks default | FN | 1003/sample-0189/record.yaml | 4 | passphrase | compose |  |
| Gitleaks default | FN | 1003/sample-0191/record.env | 1 | sendgrid | utf16 |  |
| Gitleaks default | FN | 1003/sample-0192/record.txt | 1 | slack | plain |  |
| Gitleaks default | FN | 1003/sample-0193/record.yaml | 3 | openai | yaml |  |
| Gitleaks default | FP | 1003/sample-0193/record.yaml | 3 | rule:generic-api-key | yaml |  |
| Gitleaks default | FN | 1003/sample-0194/record.yaml | 4 | jwt | compose |  |
| Gitleaks default | FP | 1003/sample-0194/record.yaml | 4 | rule:generic-api-key | compose |  |
| Gitleaks default | FN | 1003/sample-0195/record.yaml | 4 | jwt | compose |  |
| Gitleaks default | FP | 1003/sample-0195/record.yaml | 4 | rule:generic-api-key | compose |  |
| Gitleaks default | FN | 1003/sample-0196/record.sh | 1 | slack | shell |  |
| Gitleaks default | FP | 1003/sample-0196/record.sh | 1 | rule:generic-api-key | shell |  |
| Gitleaks default | FN | 1003/sample-0197/record.env | 3 | github | utf16 |  |
| Gitleaks default | FN | 1003/sample-0198/record.env | 4 | openai | env |  |
| Gitleaks default | FP | 1003/sample-0198/record.env | 4 | rule:generic-api-key | env |  |
| Gitleaks default | FN | 1003/sample-0199/record.tf | 3 | passphrase | terraform |  |
| Gitleaks default | FP | 1003/sample-0199/record.tf | 3 | rule:hashicorp-tf-password | terraform |  |
| Gitleaks default | FN | 1003/sample-0200/record.yaml | 4 | low-entropy | compose |  |
| Gitleaks default | FN | 1003/sample-0201/record.txt | 1 | anthropic | plain |  |
| Gitleaks default | FN | 1003/sample-0202/record.yaml | 4 | openai | compose |  |
| Gitleaks default | FP | 1003/sample-0202/record.yaml | 4 | rule:generic-api-key | compose |  |
| Gitleaks default | FN | 1003/sample-0204/record.py | 2 | google | comment |  |
| Gitleaks default | FP | 1003/sample-0204/record.py | 2 | rule:gcp-api-key | comment |  |
| Gitleaks default | FN | 1003/sample-0205/record.conf | 3 | private-key | ini |  |
| Gitleaks default | FN | 1003/sample-0207/record.properties | 3 | low-entropy | ini |  |
| Gitleaks default | FN | 1003/sample-0208/record.ts | 1 | low-entropy | javascript |  |
| Gitleaks default | FN | 1003/sample-0211/record.yaml | 4 | anthropic | compose |  |
| Gitleaks default | FN | 1003/sample-0213/record.txt | 3 | private-key | plain |  |
| Gitleaks default | FN | 1003/sample-0215/record.env | 2 | sendgrid | utf16 |  |
| Gitleaks default | FN | 1003/sample-0216/record.yaml | 3 | random-password | yaml |  |
| Gitleaks default | FN | 1003/sample-0217/record.cfg | 4 | openai | ini |  |
| Gitleaks default | FP | 1003/sample-0217/record.cfg | 4 | rule:generic-api-key | ini |  |
| Gitleaks default | FN | 1003/sample-0218/record.ts | 1 | openai | javascript |  |
| Gitleaks default | FP | 1003/sample-0218/record.ts | 1 | rule:generic-api-key | javascript |  |
| Gitleaks default | FN | 1003/sample-0220/record.ts | 2 | telegram | javascript |  |
| Gitleaks default | FN | 1003/sample-0222/record.py | 4 | telegram | typed |  |
| Gitleaks default | FN | 1003/sample-0223/record.tf | 3 | pypi | terraform |  |
| Gitleaks default | FP | 1003/sample-0223/record.tf | 3 | rule:generic-api-key | terraform |  |
| Gitleaks default | FN | 1003/sample-0225/record.py | 2 | google | typed |  |
| Gitleaks default | FP | 1003/sample-0225/record.py | 2 | rule:gcp-api-key | typed |  |
| Gitleaks default | FN | 1003/sample-0227/record.yaml | 1 | random-password | yaml |  |
| Gitleaks default | FN | 1003/sample-0228/record.json | 3 | private-key | same-line |  |
| Gitleaks default | FN | 1003/sample-0229/record.properties | 4 | pypi | ini |  |
| Gitleaks default | FP | 1003/sample-0229/record.properties | 4 | rule:generic-api-key | ini |  |
| Gitleaks default | FN | 1003/sample-0231/record.sh | 1 | random-password | shell |  |
| Gitleaks default | FN | 1003/sample-0232/record.tf | 2 | random-password | terraform |  |
| Gitleaks default | FN | 1003/sample-0233/record.yaml | 1 | slack | yaml |  |
| Gitleaks default | FP | 1003/sample-0233/record.yaml | 1 | rule:generic-api-key | yaml |  |
| Gitleaks default | FN | 1003/sample-0234/record.env | 4 | low-entropy | env |  |
| Gitleaks default | FN | 1003/sample-0235/record.yaml | 4 | anthropic | kubernetes |  |
| Gitleaks default | FN | 1003/sample-0236/record.env | 4 | low-entropy | cp1251 |  |
| Gitleaks default | FN | 1003/sample-0237/record.yaml | 4 | openai | compose |  |
| Gitleaks default | FP | 1003/sample-0237/record.yaml | 4 | rule:generic-api-key | compose |  |
| Gitleaks default | FN | 1003/sample-0238/record.txt | 1 | google | plain |  |
| Gitleaks default | FP | 1003/sample-0238/record.txt | 1 | rule:gcp-api-key | plain |  |
| Gitleaks default | FN | 1003/sample-0239/record.env | 1 | pypi | cp1251 |  |
| Gitleaks default | FP | 1003/sample-0239/record.env | 1 | rule:generic-api-key | cp1251 |  |
| Gitleaks default | FN | 1003/sample-0240/record.env | 3 | random-password | cp1251 |  |
| Gitleaks default | FN | 1003/sample-0241/Dockerfile | 4 | google | docker |  |
| Gitleaks default | FP | 1003/sample-0241/Dockerfile | 4 | rule:gcp-api-key | docker |  |
| Gitleaks default | FN | 1003/sample-0242/record.py | 3 | database | comment |  |
| Gitleaks default | FN | 1003/sample-0243/record.yaml | 4 | low-entropy | kubernetes |  |
| Gitleaks default | FN | 1003/sample-0244/record.json | 3 | database | json |  |
| Gitleaks default | FN | 1003/sample-0245/Dockerfile | 4 | private-key | docker |  |
| Gitleaks default | FN | 1003/sample-0247/Dockerfile | 3 | google | docker |  |
| Gitleaks default | FP | 1003/sample-0247/Dockerfile | 3 | rule:gcp-api-key | docker |  |
| Gitleaks default | FN | 1003/sample-0249/record.json | 2 | slack | json |  |
| Gitleaks default | FP | 1003/sample-0249/record.json | 2 | rule:generic-api-key | json |  |
| Gitleaks default | FN | 1003/sample-0250/record.env | 2 | telegram | env |  |
| Gitleaks default | FN | 1003/sample-0251/record.ts | 3 | private-key | javascript |  |
| Gitleaks default | FN | 1003/sample-0253/record.env | 2 | telegram | cp1251 |  |
| Gitleaks default | FN | 1003/sample-0254/record.json | 3 | database | same-line |  |
| Gitleaks default | FN | 1003/sample-0254/record.json | 3 | google | same-line |  |
| Gitleaks default | FP | 1003/sample-0254/record.json | 3 | rule:gcp-api-key | same-line |  |
| Gitleaks default | FN | 1003/sample-0255/record.tf | 4 | random-password | terraform |  |
| Gitleaks default | FN | 1003/sample-0256/record.env | 2 | jwt | utf16 |  |
| Gitleaks default | FN | 1003/sample-0257/record.env | 2 | generic-base64 | utf16 |  |
| Gitleaks default | FN | 1003/sample-0258/record.yaml | 4 | random-password | kubernetes |  |
| Gitleaks default | FN | 1003/sample-0259/record.env | 2 | slack | utf16 |  |
| Gitleaks default | FN | 1003/sample-0260/record.env | 4 | slack | utf16 |  |
| Gitleaks default | FN | 1003/sample-0261/record.tf | 1 | low-entropy | terraform |  |
| Gitleaks default | FP | 1003/sample-0261/record.tf | 1 | rule:hashicorp-tf-password | terraform |  |
| Gitleaks default | FN | 1003/sample-0264/record.env | 3 | openai | env |  |
| Gitleaks default | FP | 1003/sample-0264/record.env | 3 | rule:generic-api-key | env |  |
| Gitleaks default | FN | 1003/sample-0265/record.json | 1 | low-entropy | same-line |  |
| Gitleaks default | FN | 1003/sample-0266/record.env | 3 | jwt | utf16 |  |
| Gitleaks default | FN | 1003/sample-0267/record.json | 1 | passphrase | json |  |
| Gitleaks default | FN | 1003/sample-0269/record.yaml | 4 | random-password | kubernetes |  |
| Gitleaks default | FN | 1003/sample-0271/record.json | 4 | random-password | json |  |
| Gitleaks default | FN | 1003/sample-0272/record.yaml | 4 | private-key | kubernetes |  |
| Gitleaks default | FN | 1003/sample-0273/record.env | 1 | private-key | utf16 |  |
| Gitleaks default | FN | 1003/sample-0274/record.sh | 3 | openai | shell |  |
| Gitleaks default | FP | 1003/sample-0274/record.sh | 3 | rule:generic-api-key | shell |  |
| Gitleaks default | FN | 1003/sample-0276/record.yaml | 4 | low-entropy | kubernetes |  |
| Gitleaks default | FN | 1003/sample-0277/record.yaml | 4 | google | kubernetes |  |
| Gitleaks default | FP | 1003/sample-0277/record.yaml | 4 | rule:gcp-api-key | kubernetes |  |
| Gitleaks default | FN | 1003/sample-0279/record.ini | 4 | telegram | crlf |  |
| Gitleaks default | FN | 1003/sample-0280/record.env | 2 | generic-hex | utf16 |  |
| Gitleaks default | FN | 1003/sample-0281/record.yaml | 4 | telegram | compose |  |
| Gitleaks default | FN | 1003/sample-0282/record.yaml | 4 | openai | compose |  |
| Gitleaks default | FP | 1003/sample-0282/record.yaml | 4 | rule:generic-api-key | compose |  |
| Gitleaks default | FN | 1003/sample-0284/record.env | 2 | gitlab | utf16 |  |
| Gitleaks default | FN | 1003/sample-0286/record.json | 2 | database | json |  |
| Gitleaks default | FN | 1004/sample-0000/record.yaml | 1 | private-key | yaml |  |
| Gitleaks default | FN | 1004/sample-0002/record.env | 2 | database | env |  |
| Gitleaks default | FN | 1004/sample-0003/record.env | 2 | generic-hex | utf16 |  |
| Gitleaks default | FN | 1004/sample-0006/record.py | 1 | private-key | typed |  |
| Gitleaks default | FN | 1004/sample-0007/record.txt | 4 | database | plain |  |
| Gitleaks default | FN | 1004/sample-0008/record.yaml | 4 | telegram | compose |  |
| Gitleaks default | FN | 1004/sample-0011/record.ts | 2 | pypi | javascript |  |
| Gitleaks default | FP | 1004/sample-0011/record.ts | 2 | rule:generic-api-key | javascript |  |
| Gitleaks default | FN | 1004/sample-0012/record.tf | 4 | private-key | terraform |  |
| Gitleaks default | FN | 1004/sample-0013/record.py | 2 | slack | comment |  |
| Gitleaks default | FN | 1004/sample-0014/record.sh | 1 | pypi | shell |  |
| Gitleaks default | FN | 1004/sample-0015/record.js | 3 | openai | javascript |  |
| Gitleaks default | FP | 1004/sample-0015/record.js | 3 | rule:generic-api-key | javascript |  |
| Gitleaks default | FN | 1004/sample-0016/record.txt | 3 | slack | plain |  |
| Gitleaks default | FN | 1004/sample-0017/record.py | 2 | private-key | comment |  |
| Gitleaks default | FN | 1004/sample-0020/Dockerfile | 3 | low-entropy | docker |  |
| Gitleaks default | FN | 1004/sample-0022/record.py | 1 | low-entropy | typed |  |
| Gitleaks default | FN | 1004/sample-0024/record.env | 4 | low-entropy | env |  |
| Gitleaks default | FN | 1004/sample-0026/Dockerfile | 2 | pypi | docker |  |
| Gitleaks default | FP | 1004/sample-0026/Dockerfile | 2 | rule:generic-api-key | docker |  |
| Gitleaks default | FN | 1004/sample-0028/record.env | 4 | generic-base64 | utf16 |  |
| Gitleaks default | FN | 1004/sample-0029/record.py | 2 | openai | typed |  |
| Gitleaks default | FN | 1004/sample-0034/record.py | 1 | anthropic | comment |  |
| Gitleaks default | FN | 1004/sample-0035/record.txt | 1 | telegram | plain |  |
| Gitleaks default | FN | 1004/sample-0038/record.py | 1 | database | comment |  |
| Gitleaks default | FN | 1004/sample-0039/record.yaml | 4 | google | compose |  |
| Gitleaks default | FP | 1004/sample-0039/record.yaml | 4 | rule:gcp-api-key | compose |  |
| Gitleaks default | FN | 1004/sample-0041/record.env | 3 | generic-base64 | utf16 |  |
| Gitleaks default | FN | 1004/sample-0045/record.yaml | 4 | jwt | compose |  |
| Gitleaks default | FP | 1004/sample-0045/record.yaml | 4 | rule:generic-api-key | compose |  |
| Gitleaks default | FN | 1004/sample-0046/record.env | 1 | low-entropy | env |  |
| Gitleaks default | FN | 1004/sample-0049/record.env | 2 | random-password | utf16 |  |
| Gitleaks default | FN | 1004/sample-0050/record.py | 3 | google | comment |  |
| Gitleaks default | FP | 1004/sample-0050/record.py | 3 | rule:gcp-api-key | comment |  |
| Gitleaks default | FN | 1004/sample-0051/record.env | 3 | generic-base64 | utf16 |  |
| Gitleaks default | FN | 1004/sample-0052/record.env | 3 | passphrase | utf16 |  |
| Gitleaks default | FN | 1004/sample-0053/record.env | 1 | private-key | env |  |
| Gitleaks default | FN | 1004/sample-0054/record.ini | 2 | passphrase | crlf |  |
| Gitleaks default | FN | 1004/sample-0056/record.yaml | 4 | passphrase | compose |  |
| Gitleaks default | FN | 1004/sample-0057/record.yaml | 4 | low-entropy | kubernetes |  |
| Gitleaks default | FN | 1004/sample-0060/record.ini | 3 | telegram | crlf |  |
| Gitleaks default | FN | 1004/sample-0061/record.yaml | 2 | jwt | yaml |  |
| Gitleaks default | FP | 1004/sample-0061/record.yaml | 2 | rule:generic-api-key | yaml |  |
| Gitleaks default | FN | 1004/sample-0062/record.env | 1 | pypi | utf16 |  |
| Gitleaks default | FN | 1004/sample-0065/record.ini | 2 | pypi | ini |  |
| Gitleaks default | FP | 1004/sample-0065/record.ini | 2 | rule:generic-api-key | ini |  |
| Gitleaks default | FN | 1004/sample-0066/record.ts | 3 | slack | javascript |  |
| Gitleaks default | FP | 1004/sample-0066/record.ts | 3 | rule:generic-api-key | javascript |  |
| Gitleaks default | FN | 1004/sample-0068/record.py | 1 | telegram | typed |  |
| Gitleaks default | FN | 1004/sample-0069/record.env | 2 | github | cp1251 |  |
| Gitleaks default | FN | 1004/sample-0071/record.py | 4 | random-password | typed |  |
| Gitleaks default | FN | 1004/sample-0073/record.py | 2 | jwt | typed |  |
| Gitleaks default | FN | 1004/sample-0074/record.js | 1 | pypi | javascript |  |
| Gitleaks default | FP | 1004/sample-0074/record.js | 1 | rule:generic-api-key | javascript |  |
| Gitleaks default | FN | 1004/sample-0075/record.ini | 3 | low-entropy | crlf |  |
| Gitleaks default | FN | 1004/sample-0085/record.ini | 3 | anthropic | ini |  |
| Gitleaks default | FN | 1004/sample-0088/record.txt | 4 | openai | plain |  |
| Gitleaks default | FN | 1004/sample-0089/record.env | 4 | stripe | utf16 |  |
| Gitleaks default | FN | 1004/sample-0091/record.ini | 3 | private-key | crlf |  |
| Gitleaks default | FN | 1004/sample-0092/record.txt | 4 | google | plain |  |
| Gitleaks default | FP | 1004/sample-0092/record.txt | 4 | rule:gcp-api-key | plain |  |
| Gitleaks default | FN | 1004/sample-0098/record.env | 3 | github | utf16 |  |
| Gitleaks default | FN | 1004/sample-0099/record.yaml | 1 | anthropic | yaml |  |
| Gitleaks default | FN | 1004/sample-0100/record.yaml | 4 | private-key | kubernetes |  |
| Gitleaks default | FN | 1004/sample-0104/record.py | 2 | telegram | comment |  |
| Gitleaks default | FN | 1004/sample-0106/record.env | 1 | openai | utf16 |  |
| Gitleaks default | FN | 1004/sample-0108/record.cfg | 4 | database | ini |  |
| Gitleaks default | FN | 1004/sample-0109/record.yaml | 4 | openai | compose |  |
| Gitleaks default | FP | 1004/sample-0109/record.yaml | 4 | rule:generic-api-key | compose |  |
| Gitleaks default | FN | 1004/sample-0110/record.json | 4 | pypi | same-line |  |
| Gitleaks default | FP | 1004/sample-0110/record.json | 4 | rule:generic-api-key | same-line |  |
| Gitleaks default | FN | 1004/sample-0111/record.json | 3 | passphrase | json |  |
| Gitleaks default | FN | 1004/sample-0112/Dockerfile | 4 | telegram | docker |  |
| Gitleaks default | FN | 1004/sample-0113/record.yaml | 4 | pypi | compose |  |
| Gitleaks default | FP | 1004/sample-0113/record.yaml | 4 | rule:generic-api-key | compose |  |
| Gitleaks default | FN | 1004/sample-0114/record.ini | 1 | anthropic | crlf |  |
| Gitleaks default | FN | 1004/sample-0115/record.json | 1 | low-entropy | same-line |  |
| Gitleaks default | FN | 1004/sample-0116/record.json | 1 | telegram | same-line |  |
| Gitleaks default | FN | 1004/sample-0121/record.py | 2 | generic-hex | typed |  |
| Gitleaks default | FN | 1004/sample-0122/record.json | 2 | random-password | same-line |  |
| Gitleaks default | FN | 1004/sample-0124/record.ts | 2 | generic-hex | javascript |  |
| Gitleaks default | FN | 1004/sample-0126/record.yaml | 4 | google | compose |  |
| Gitleaks default | FP | 1004/sample-0126/record.yaml | 4 | rule:gcp-api-key | compose |  |
| Gitleaks default | FN | 1004/sample-0127/record.yaml | 4 | anthropic | compose |  |
| Gitleaks default | FN | 1004/sample-0129/record.yaml | 4 | openai | compose |  |
| Gitleaks default | FP | 1004/sample-0129/record.yaml | 4 | rule:generic-api-key | compose |  |
| Gitleaks default | FN | 1004/sample-0130/record.yaml | 4 | openai | kubernetes |  |
| Gitleaks default | FP | 1004/sample-0130/record.yaml | 4 | rule:generic-api-key | kubernetes |  |
| Gitleaks default | FN | 1004/sample-0132/record.yaml | 4 | passphrase | kubernetes |  |
| Gitleaks default | FN | 1004/sample-0133/record.py | 4 | anthropic | comment |  |
| Gitleaks default | FN | 1004/sample-0134/record.yaml | 4 | database | kubernetes |  |
| Gitleaks default | FN | 1004/sample-0135/record.conf | 3 | anthropic | ini |  |
| Gitleaks default | FN | 1004/sample-0136/record.env | 3 | pypi | utf16 |  |
| Gitleaks default | FN | 1004/sample-0137/record.py | 2 | jwt | typed |  |
| Gitleaks default | FN | 1004/sample-0138/record.json | 1 | google | same-line |  |
| Gitleaks default | FN | 1004/sample-0138/record.json | 1 | openai | same-line |  |
| Gitleaks default | FP | 1004/sample-0138/record.json | 1 | rule:gcp-api-key | same-line |  |
| Gitleaks default | FP | 1004/sample-0138/record.json | 1 | rule:generic-api-key | same-line |  |
| Gitleaks default | FN | 1004/sample-0139/record.yaml | 1 | random-password | yaml |  |
| Gitleaks default | FN | 1004/sample-0140/record.yaml | 1 | anthropic | yaml |  |
| Gitleaks default | FN | 1004/sample-0143/record.env | 3 | google | cp1251 |  |
| Gitleaks default | FP | 1004/sample-0143/record.env | 3 | rule:gcp-api-key | cp1251 |  |
| Gitleaks default | FN | 1004/sample-0144/record.yaml | 4 | pypi | kubernetes |  |
| Gitleaks default | FP | 1004/sample-0144/record.yaml | 4 | rule:generic-api-key | kubernetes |  |
| Gitleaks default | FN | 1004/sample-0146/record.yaml | 4 | random-password | kubernetes |  |
| Gitleaks default | FN | 1004/sample-0149/record.env | 1 | database | env |  |
| Gitleaks default | FN | 1004/sample-0151/record.env | 4 | low-entropy | cp1251 |  |
| Gitleaks default | FN | 1004/sample-0154/record.ts | 2 | passphrase | javascript |  |
| Gitleaks default | FN | 1004/sample-0155/record.yaml | 4 | anthropic | compose |  |
| Gitleaks default | FN | 1004/sample-0157/record.ini | 4 | jwt | crlf |  |
| Gitleaks default | FP | 1004/sample-0157/record.ini | 4 | rule:generic-api-key | crlf |  |
| Gitleaks default | FN | 1004/sample-0158/record.yaml | 4 | pypi | kubernetes |  |
| Gitleaks default | FP | 1004/sample-0158/record.yaml | 4 | rule:generic-api-key | kubernetes |  |
| Gitleaks default | FN | 1004/sample-0160/record.py | 4 | telegram | comment |  |
| Gitleaks default | FN | 1004/sample-0161/record.sh | 4 | low-entropy | shell |  |
| Gitleaks default | FN | 1004/sample-0162/record.ts | 3 | pypi | javascript |  |
| Gitleaks default | FP | 1004/sample-0162/record.ts | 3 | rule:generic-api-key | javascript |  |
| Gitleaks default | FN | 1004/sample-0163/record.env | 3 | passphrase | env |  |
| Gitleaks default | FN | 1004/sample-0164/record.yaml | 3 | anthropic | yaml |  |
| Gitleaks default | FN | 1004/sample-0165/record.py | 1 | database | typed |  |
| Gitleaks default | FN | 1004/sample-0166/record.js | 2 | telegram | javascript |  |
| Gitleaks default | FN | 1004/sample-0167/record.yaml | 4 | low-entropy | compose |  |
| Gitleaks default | FN | 1004/sample-0168/record.env | 3 | telegram | utf16 |  |
| Gitleaks default | FN | 1004/sample-0170/record.py | 3 | google | typed |  |
| Gitleaks default | FP | 1004/sample-0170/record.py | 3 | rule:gcp-api-key | typed |  |
| Gitleaks default | FN | 1004/sample-0173/record.js | 4 | anthropic | javascript |  |
| Gitleaks default | FN | 1004/sample-0176/record.yaml | 4 | random-password | kubernetes |  |
| Gitleaks default | FN | 1004/sample-0178/record.py | 3 | anthropic | typed |  |
| Gitleaks default | FN | 1004/sample-0179/record.env | 4 | telegram | env |  |
| Gitleaks default | FN | 1004/sample-0181/record.txt | 4 | openai | plain |  |
| Gitleaks default | FN | 1004/sample-0182/record.env | 1 | passphrase | utf16 |  |
| Gitleaks default | FN | 1004/sample-0184/record.conf | 2 | passphrase | ini |  |
| Gitleaks default | FN | 1004/sample-0185/record.tf | 4 | openai | terraform |  |
| Gitleaks default | FP | 1004/sample-0185/record.tf | 4 | rule:generic-api-key | terraform |  |
| Gitleaks default | FN | 1004/sample-0187/record.js | 3 | passphrase | javascript |  |
| Gitleaks default | FN | 1004/sample-0191/record.yaml | 4 | private-key | kubernetes |  |
| Gitleaks default | FN | 1004/sample-0192/record.yaml | 4 | private-key | compose |  |
| Gitleaks default | FN | 1004/sample-0193/record.yaml | 2 | private-key | yaml |  |
| Gitleaks default | FN | 1004/sample-0194/record.json | 3 | jwt | json |  |
| Gitleaks default | FN | 1004/sample-0199/record.py | 2 | low-entropy | typed |  |
| Gitleaks default | FN | 1004/sample-0200/record.sh | 4 | telegram | shell |  |
| Gitleaks default | FN | 1004/sample-0201/record.sh | 4 | openai | shell |  |
| Gitleaks default | FP | 1004/sample-0201/record.sh | 4 | rule:generic-api-key | shell |  |
| Gitleaks default | FN | 1004/sample-0202/record.js | 4 | telegram | javascript |  |
| Gitleaks default | FN | 1004/sample-0203/record.py | 4 | private-key | comment |  |
| Gitleaks default | FN | 1004/sample-0204/record.yaml | 4 | passphrase | compose |  |
| Gitleaks default | FN | 1004/sample-0205/record.sh | 1 | google | shell |  |
| Gitleaks default | FP | 1004/sample-0205/record.sh | 1 | rule:gcp-api-key | shell |  |
| Gitleaks default | FN | 1004/sample-0206/record.py | 3 | telegram | comment |  |
| Gitleaks default | FN | 1004/sample-0207/record.yaml | 1 | random-password | yaml |  |
| Gitleaks default | FN | 1004/sample-0208/record.conf | 4 | pypi | ini |  |
| Gitleaks default | FP | 1004/sample-0208/record.conf | 4 | rule:generic-api-key | ini |  |
| Gitleaks default | FN | 1004/sample-0209/record.sh | 3 | telegram | shell |  |
| Gitleaks default | FN | 1004/sample-0210/record.ini | 3 | anthropic | ini |  |
| Gitleaks default | FN | 1004/sample-0212/record.py | 2 | anthropic | comment |  |
| Gitleaks default | FN | 1004/sample-0215/record.ini | 1 | passphrase | crlf |  |
| Gitleaks default | FN | 1004/sample-0219/record.env | 3 | database | env |  |
| Gitleaks default | FN | 1004/sample-0220/record.tf | 2 | database | terraform |  |
| Gitleaks default | FN | 1004/sample-0222/record.yaml | 4 | google | yaml |  |
| Gitleaks default | FP | 1004/sample-0222/record.yaml | 4 | rule:gcp-api-key | yaml |  |
| Gitleaks default | FN | 1004/sample-0223/record.env | 3 | low-entropy | utf16 |  |
| Gitleaks default | FN | 1004/sample-0224/record.sh | 3 | openai | shell |  |
| Gitleaks default | FP | 1004/sample-0224/record.sh | 3 | rule:generic-api-key | shell |  |
| Gitleaks default | FN | 1004/sample-0225/record.env | 3 | openai | cp1251 |  |
| Gitleaks default | FP | 1004/sample-0225/record.env | 3 | rule:generic-api-key | cp1251 |  |
| Gitleaks default | FN | 1004/sample-0226/record.sh | 1 | slack | shell |  |
| Gitleaks default | FP | 1004/sample-0226/record.sh | 1 | rule:generic-api-key | shell |  |
| Gitleaks default | FN | 1004/sample-0227/record.yaml | 4 | random-password | compose |  |
| Gitleaks default | FN | 1004/sample-0229/record.yaml | 1 | google | yaml |  |
| Gitleaks default | FP | 1004/sample-0229/record.yaml | 1 | rule:gcp-api-key | yaml |  |
| Gitleaks default | FN | 1004/sample-0230/record.yaml | 4 | passphrase | kubernetes |  |
| Gitleaks default | FN | 1004/sample-0233/record.py | 1 | anthropic | typed |  |
| Gitleaks default | FN | 1004/sample-0234/record.ini | 3 | jwt | crlf |  |
| Gitleaks default | FP | 1004/sample-0234/record.ini | 3 | rule:generic-api-key | crlf |  |
| Gitleaks default | FN | 1004/sample-0235/record.tf | 3 | database | terraform |  |
| Gitleaks default | FN | 1004/sample-0236/record.yaml | 4 | random-password | kubernetes |  |
| Gitleaks default | FN | 1004/sample-0238/record.tf | 4 | private-key | terraform |  |
| Gitleaks default | FN | 1004/sample-0240/record.py | 4 | openai | typed |  |
| Gitleaks default | FN | 1004/sample-0241/record.properties | 2 | passphrase | ini |  |
| Gitleaks default | FN | 1004/sample-0244/record.env | 4 | passphrase | cp1251 |  |
| Gitleaks default | FN | 1004/sample-0245/record.env | 3 | openai | utf16 |  |
| Gitleaks default | FN | 1004/sample-0246/record.yaml | 4 | telegram | yaml |  |
| Gitleaks default | FN | 1004/sample-0247/record.py | 4 | database | typed |  |
| Gitleaks default | FN | 1004/sample-0248/record.json | 2 | pypi | same-line |  |
| Gitleaks default | FP | 1004/sample-0248/record.json | 2 | rule:generic-api-key | same-line |  |
| Gitleaks default | FP | 1004/sample-0251/record.tf | 3 | rule:hashicorp-tf-password | terraform |  |
| Gitleaks default | FN | 1004/sample-0252/record.json | 3 | private-key | same-line |  |
| Gitleaks default | FN | 1004/sample-0253/record.env | 3 | github | cp1251 |  |
| Gitleaks default | FN | 1004/sample-0257/record.ini | 2 | low-entropy | crlf |  |
| Gitleaks default | FN | 1004/sample-0259/record.ini | 1 | private-key | crlf |  |
| Gitleaks default | FN | 1004/sample-0260/record.env | 2 | generic-base64 | utf16 |  |
| Gitleaks default | FN | 1004/sample-0261/record.tf | 1 | passphrase | terraform |  |
| Gitleaks default | FP | 1004/sample-0261/record.tf | 1 | rule:hashicorp-tf-password | terraform |  |
| Gitleaks default | FN | 1004/sample-0262/record.js | 3 | google | javascript |  |
| Gitleaks default | FP | 1004/sample-0262/record.js | 3 | rule:gcp-api-key | javascript |  |
| Gitleaks default | FN | 1004/sample-0264/record.sh | 2 | slack | shell |  |
| Gitleaks default | FP | 1004/sample-0264/record.sh | 2 | rule:generic-api-key | shell |  |
| Gitleaks default | FN | 1004/sample-0265/record.env | 1 | passphrase | env |  |
| Gitleaks default | FN | 1004/sample-0266/record.env | 1 | random-password | utf16 |  |
| Gitleaks default | FN | 1004/sample-0267/record.json | 3 | anthropic | same-line |  |
| Gitleaks default | FN | 1004/sample-0267/record.json | 3 | passphrase | same-line |  |
| Gitleaks default | FN | 1004/sample-0268/record.ini | 1 | jwt | crlf |  |
| Gitleaks default | FP | 1004/sample-0268/record.ini | 1 | rule:generic-api-key | crlf |  |
| Gitleaks default | FN | 1004/sample-0269/record.yaml | 4 | pypi | yaml |  |
| Gitleaks default | FP | 1004/sample-0269/record.yaml | 4 | rule:generic-api-key | yaml |  |
| Gitleaks default | FN | 1004/sample-0270/record.txt | 4 | slack | plain |  |
| Gitleaks default | FN | 1004/sample-0271/record.env | 4 | database | env |  |
| Gitleaks default | FN | 1004/sample-0272/record.json | 1 | pypi | same-line |  |
| Gitleaks default | FP | 1004/sample-0272/record.json | 1 | rule:generic-api-key | same-line |  |
| Gitleaks default | FN | 1004/sample-0273/record.json | 1 | slack | same-line |  |
| Gitleaks default | FP | 1004/sample-0273/record.json | 1 | rule:generic-api-key | same-line |  |
| Gitleaks default | FN | 1004/sample-0274/record.py | 2 | slack | typed |  |
| Gitleaks default | FN | 1004/sample-0275/record.env | 2 | google | utf16 |  |
| Gitleaks default | FN | 1004/sample-0276/record.env | 1 | gitlab | utf16 |  |
| Gitleaks default | FN | 1004/sample-0277/record.yaml | 4 | pypi | compose |  |
| Gitleaks default | FP | 1004/sample-0277/record.yaml | 4 | rule:generic-api-key | compose |  |
| Gitleaks default | FN | 1004/sample-0278/record.sh | 3 | telegram | shell |  |
| Gitleaks default | FN | 1004/sample-0280/record.sh | 4 | low-entropy | shell |  |
| Gitleaks default | FN | 1004/sample-0281/record.conf | 4 | openai | ini |  |
| Gitleaks default | FP | 1004/sample-0281/record.conf | 4 | rule:generic-api-key | ini |  |
| Gitleaks default | FN | 1004/sample-0282/record.conf | 2 | telegram | ini |  |
| Gitleaks default | FN | 1004/sample-0283/record.env | 1 | github | utf16 |  |
| Gitleaks default | FN | 1004/sample-0284/record.env | 3 | sendgrid | utf16 |  |
| Gitleaks default | FN | 1004/sample-0285/record.sh | 4 | private-key | shell |  |
| Gitleaks default | FN | 1005/sample-0000/record.env | 2 | generic-hex | utf16 |  |
| Gitleaks default | FN | 1005/sample-0001/record.env | 1 | gitlab | utf16 |  |
| Gitleaks default | FN | 1005/sample-0002/record.env | 1 | slack | cp1251 |  |
| Gitleaks default | FP | 1005/sample-0002/record.env | 1 | rule:generic-api-key | cp1251 |  |
| Gitleaks default | FN | 1005/sample-0003/record.py | 4 | jwt | typed |  |
| Gitleaks default | FN | 1005/sample-0004/record.env | 4 | openai | env |  |
| Gitleaks default | FP | 1005/sample-0004/record.env | 4 | rule:generic-api-key | env |  |
| Gitleaks default | FN | 1005/sample-0005/record.json | 4 | pypi | json |  |
| Gitleaks default | FP | 1005/sample-0005/record.json | 4 | rule:generic-api-key | json |  |
| Gitleaks default | FN | 1005/sample-0006/record.json | 4 | low-entropy | same-line |  |
| Gitleaks default | FN | 1005/sample-0007/record.json | 2 | slack | same-line |  |
| Gitleaks default | FP | 1005/sample-0007/record.json | 2 | rule:generic-api-key | same-line |  |
| Gitleaks default | FN | 1005/sample-0008/record.sh | 4 | github | shell |  |
| Gitleaks default | FN | 1005/sample-0009/record.yaml | 3 | google | yaml |  |
| Gitleaks default | FP | 1005/sample-0009/record.yaml | 3 | rule:gcp-api-key | yaml |  |
| Gitleaks default | FN | 1005/sample-0010/Dockerfile | 3 | database | docker |  |
| Gitleaks default | FN | 1005/sample-0011/record.sh | 3 | google | shell |  |
| Gitleaks default | FP | 1005/sample-0011/record.sh | 3 | rule:gcp-api-key | shell |  |
| Gitleaks default | FN | 1005/sample-0013/record.py | 1 | jwt | comment |  |
| Gitleaks default | FN | 1005/sample-0016/record.txt | 3 | google | plain |  |
| Gitleaks default | FP | 1005/sample-0016/record.txt | 3 | rule:gcp-api-key | plain |  |
| Gitleaks default | FN | 1005/sample-0017/record.yaml | 1 | openai | yaml |  |
| Gitleaks default | FN | 1005/sample-0018/record.ts | 2 | anthropic | javascript |  |
| Gitleaks default | FN | 1005/sample-0022/record.sh | 1 | low-entropy | shell |  |
| Gitleaks default | FN | 1005/sample-0026/record.txt | 4 | private-key | plain |  |
| Gitleaks default | FN | 1005/sample-0029/record.env | 2 | openai | cp1251 |  |
| Gitleaks default | FP | 1005/sample-0029/record.env | 2 | rule:generic-api-key | cp1251 |  |
| Gitleaks default | FN | 1005/sample-0030/record.env | 3 | generic-base64 | utf16 |  |
| Gitleaks default | FN | 1005/sample-0031/record.env | 2 | jwt | utf16 |  |
| Gitleaks default | FN | 1005/sample-0032/record.json | 1 | random-password | same-line |  |
| Gitleaks default | FN | 1005/sample-0036/record.yaml | 4 | database | compose |  |
| Gitleaks default | FN | 1005/sample-0037/record.env | 1 | slack | utf16 |  |
| Gitleaks default | FN | 1005/sample-0040/record.cfg | 2 | jwt | ini |  |
| Gitleaks default | FP | 1005/sample-0040/record.cfg | 2 | rule:generic-api-key | ini |  |
| Gitleaks default | FN | 1005/sample-0043/record.env | 3 | slack | cp1251 |  |
| Gitleaks default | FP | 1005/sample-0043/record.env | 3 | rule:generic-api-key | cp1251 |  |
| Gitleaks default | FN | 1005/sample-0044/record.ini | 4 | jwt | crlf |  |
| Gitleaks default | FP | 1005/sample-0044/record.ini | 4 | rule:generic-api-key | crlf |  |
| Gitleaks default | FN | 1005/sample-0045/record.json | 4 | database | json |  |
| Gitleaks default | FN | 1005/sample-0046/record.sh | 2 | jwt | shell |  |
| Gitleaks default | FP | 1005/sample-0046/record.sh | 2 | rule:generic-api-key | shell |  |
| Gitleaks default | FN | 1005/sample-0047/record.env | 3 | pypi | utf16 |  |
| Gitleaks default | FN | 1005/sample-0048/record.env | 4 | jwt | utf16 |  |
| Gitleaks default | FN | 1005/sample-0051/record.yaml | 4 | private-key | kubernetes |  |
| Gitleaks default | FN | 1005/sample-0052/record.ini | 4 | random-password | ini |  |
| Gitleaks default | FN | 1005/sample-0053/record.yaml | 1 | github | yaml |  |
| Gitleaks default | FN | 1005/sample-0054/record.py | 3 | google | typed |  |
| Gitleaks default | FP | 1005/sample-0054/record.py | 3 | rule:gcp-api-key | typed |  |
| Gitleaks default | FN | 1005/sample-0059/Dockerfile | 4 | openai | docker |  |
| Gitleaks default | FP | 1005/sample-0059/Dockerfile | 4 | rule:generic-api-key | docker |  |
| Gitleaks default | FN | 1005/sample-0061/record.json | 4 | google | same-line |  |
| Gitleaks default | FN | 1005/sample-0061/record.json | 4 | passphrase | same-line |  |
| Gitleaks default | FP | 1005/sample-0061/record.json | 4 | rule:gcp-api-key | same-line |  |
| Gitleaks default | FN | 1005/sample-0063/record.tf | 4 | openai | terraform |  |
| Gitleaks default | FP | 1005/sample-0063/record.tf | 4 | rule:generic-api-key | terraform |  |
| Gitleaks default | FN | 1005/sample-0064/record.ts | 1 | random-password | javascript |  |
| Gitleaks default | FN | 1005/sample-0065/record.js | 4 | jwt | javascript |  |
| Gitleaks default | FP | 1005/sample-0065/record.js | 4 | rule:generic-api-key | javascript |  |
| Gitleaks default | FN | 1005/sample-0066/record.ini | 2 | openai | crlf |  |
| Gitleaks default | FP | 1005/sample-0066/record.ini | 2 | rule:generic-api-key | crlf |  |
| Gitleaks default | FN | 1005/sample-0068/record.ini | 2 | telegram | ini |  |
| Gitleaks default | FN | 1005/sample-0069/record.env | 3 | database | utf16 |  |
| Gitleaks default | FN | 1005/sample-0070/record.cfg | 3 | jwt | ini |  |
| Gitleaks default | FP | 1005/sample-0070/record.cfg | 3 | rule:generic-api-key | ini |  |
| Gitleaks default | FN | 1005/sample-0072/record.yaml | 3 | pypi | yaml |  |
| Gitleaks default | FP | 1005/sample-0072/record.yaml | 3 | rule:generic-api-key | yaml |  |
| Gitleaks default | FN | 1005/sample-0073/record.ini | 2 | pypi | ini |  |
| Gitleaks default | FP | 1005/sample-0073/record.ini | 2 | rule:generic-api-key | ini |  |
| Gitleaks default | FN | 1005/sample-0074/record.tf | 4 | google | terraform |  |
| Gitleaks default | FP | 1005/sample-0074/record.tf | 4 | rule:gcp-api-key | terraform |  |
| Gitleaks default | FN | 1005/sample-0077/record.sh | 4 | pypi | shell |  |
| Gitleaks default | FP | 1005/sample-0077/record.sh | 4 | rule:generic-api-key | shell |  |
| Gitleaks default | FN | 1005/sample-0078/record.env | 3 | anthropic | utf16 |  |
| Gitleaks default | FN | 1005/sample-0079/record.yaml | 4 | random-password | kubernetes |  |
| Gitleaks default | FN | 1005/sample-0080/record.env | 1 | anthropic | env |  |
| Gitleaks default | FN | 1005/sample-0082/record.env | 4 | database | env |  |
| Gitleaks default | FN | 1005/sample-0085/record.txt | 3 | jwt | plain |  |
| Gitleaks default | FN | 1005/sample-0086/record.env | 4 | anthropic | cp1251 |  |
| Gitleaks default | FN | 1005/sample-0087/record.ini | 3 | passphrase | crlf |  |
| Gitleaks default | FN | 1005/sample-0089/record.json | 2 | database | same-line |  |
| Gitleaks default | FN | 1005/sample-0089/record.json | 2 | github | same-line |  |
| Gitleaks default | FN | 1005/sample-0090/Dockerfile | 3 | generic-base64 | docker |  |
| Gitleaks default | FN | 1005/sample-0091/record.yaml | 4 | pypi | compose |  |
| Gitleaks default | FP | 1005/sample-0091/record.yaml | 4 | rule:generic-api-key | compose |  |
| Gitleaks default | FN | 1005/sample-0093/record.ini | 4 | private-key | ini |  |
| Gitleaks default | FN | 1005/sample-0095/record.env | 1 | sendgrid | utf16 |  |
| Gitleaks default | FN | 1005/sample-0096/record.properties | 4 | random-password | ini |  |
| Gitleaks default | FN | 1005/sample-0097/record.py | 4 | slack | comment |  |
| Gitleaks default | FN | 1005/sample-0099/record.js | 1 | google | javascript |  |
| Gitleaks default | FP | 1005/sample-0099/record.js | 1 | rule:gcp-api-key | javascript |  |
| Gitleaks default | FN | 1005/sample-0100/record.json | 2 | private-key | json |  |
| Gitleaks default | FN | 1005/sample-0105/record.yaml | 3 | database | yaml |  |
| Gitleaks default | FN | 1005/sample-0107/record.js | 1 | pypi | javascript |  |
| Gitleaks default | FP | 1005/sample-0107/record.js | 1 | rule:generic-api-key | javascript |  |
| Gitleaks default | FN | 1005/sample-0109/record.json | 3 | slack | same-line |  |
| Gitleaks default | FN | 1005/sample-0111/record.json | 1 | passphrase | json |  |
| Gitleaks default | FN | 1005/sample-0112/record.js | 2 | google | javascript |  |
| Gitleaks default | FP | 1005/sample-0112/record.js | 2 | rule:gcp-api-key | javascript |  |
| Gitleaks default | FN | 1005/sample-0113/record.env | 4 | slack | utf16 |  |
| Gitleaks default | FN | 1005/sample-0114/record.py | 2 | private-key | typed |  |
| Gitleaks default | FN | 1005/sample-0117/record.txt | 2 | database | plain |  |
| Gitleaks default | FN | 1005/sample-0118/record.json | 4 | low-entropy | json |  |
| Gitleaks default | FN | 1005/sample-0119/record.sh | 1 | google | shell |  |
| Gitleaks default | FP | 1005/sample-0119/record.sh | 1 | rule:gcp-api-key | shell |  |
| Gitleaks default | FN | 1005/sample-0121/record.py | 1 | slack | comment |  |
| Gitleaks default | FN | 1005/sample-0123/record.env | 2 | database | cp1251 |  |
| Gitleaks default | FN | 1005/sample-0124/record.env | 1 | telegram | cp1251 |  |
| Gitleaks default | FN | 1005/sample-0125/record.txt | 2 | google | plain |  |
| Gitleaks default | FP | 1005/sample-0125/record.txt | 2 | rule:gcp-api-key | plain |  |
| Gitleaks default | FN | 1005/sample-0128/record.yaml | 4 | google | kubernetes |  |
| Gitleaks default | FP | 1005/sample-0128/record.yaml | 4 | rule:gcp-api-key | kubernetes |  |
| Gitleaks default | FN | 1005/sample-0130/record.json | 4 | google | same-line |  |
| Gitleaks default | FP | 1005/sample-0130/record.json | 4 | rule:gcp-api-key | same-line |  |
| Gitleaks default | FN | 1005/sample-0132/record.env | 4 | random-password | utf16 |  |
| Gitleaks default | FN | 1005/sample-0133/Dockerfile | 2 | private-key | docker |  |
| Gitleaks default | FN | 1005/sample-0137/record.py | 3 | telegram | comment |  |
| Gitleaks default | FN | 1005/sample-0139/record.txt | 2 | anthropic | plain |  |
| Gitleaks default | FN | 1005/sample-0140/Dockerfile | 1 | telegram | docker |  |
| Gitleaks default | FN | 1005/sample-0142/record.ts | 1 | anthropic | javascript |  |
| Gitleaks default | FN | 1005/sample-0143/record.yaml | 2 | private-key | yaml |  |
| Gitleaks default | FN | 1005/sample-0144/record.json | 1 | pypi | same-line |  |
| Gitleaks default | FN | 1005/sample-0144/record.json | 1 | slack | same-line |  |
| Gitleaks default | FP | 1005/sample-0144/record.json | 1 | rule:generic-api-key | same-line |  |
| Gitleaks default | FP | 1005/sample-0144/record.json | 1 | rule:generic-api-key | same-line |  |
| Gitleaks default | FN | 1005/sample-0148/record.env | 1 | private-key | utf16 |  |
| Gitleaks default | FN | 1005/sample-0149/record.conf | 4 | pypi | ini |  |
| Gitleaks default | FP | 1005/sample-0149/record.conf | 4 | rule:generic-api-key | ini |  |
| Gitleaks default | FN | 1005/sample-0150/record.env | 3 | openai | utf16 |  |
| Gitleaks default | FN | 1005/sample-0151/record.yaml | 1 | low-entropy | yaml |  |
| Gitleaks default | FN | 1005/sample-0154/record.yaml | 4 | low-entropy | compose |  |
| Gitleaks default | FN | 1005/sample-0158/record.env | 3 | random-password | cp1251 |  |
| Gitleaks default | FN | 1005/sample-0160/record.env | 3 | pypi | cp1251 |  |
| Gitleaks default | FP | 1005/sample-0160/record.env | 3 | rule:generic-api-key | cp1251 |  |
| Gitleaks default | FN | 1005/sample-0161/record.yaml | 3 | pypi | yaml |  |
| Gitleaks default | FP | 1005/sample-0161/record.yaml | 3 | rule:generic-api-key | yaml |  |
| Gitleaks default | FN | 1005/sample-0162/record.ts | 4 | passphrase | javascript |  |
| Gitleaks default | FN | 1005/sample-0164/record.env | 2 | pypi | cp1251 |  |
| Gitleaks default | FP | 1005/sample-0164/record.env | 2 | rule:generic-api-key | cp1251 |  |
| Gitleaks default | FN | 1005/sample-0166/record.ini | 1 | database | ini |  |
| Gitleaks default | FN | 1005/sample-0169/record.env | 1 | pypi | cp1251 |  |
| Gitleaks default | FP | 1005/sample-0169/record.env | 1 | rule:generic-api-key | cp1251 |  |
| Gitleaks default | FN | 1005/sample-0170/record.yaml | 4 | telegram | compose |  |
| Gitleaks default | FN | 1005/sample-0171/record.ini | 4 | pypi | crlf |  |
| Gitleaks default | FP | 1005/sample-0171/record.ini | 4 | rule:generic-api-key | crlf |  |
| Gitleaks default | FN | 1005/sample-0172/record.txt | 4 | pypi | plain |  |
| Gitleaks default | FN | 1005/sample-0173/record.js | 3 | anthropic | javascript |  |
| Gitleaks default | FN | 1005/sample-0174/record.env | 2 | pypi | cp1251 |  |
| Gitleaks default | FP | 1005/sample-0174/record.env | 2 | rule:generic-api-key | cp1251 |  |
| Gitleaks default | FN | 1005/sample-0176/record.sh | 3 | slack | shell |  |
| Gitleaks default | FP | 1005/sample-0176/record.sh | 3 | rule:generic-api-key | shell |  |
| Gitleaks default | FN | 1005/sample-0177/record.yaml | 4 | openai | compose |  |
| Gitleaks default | FP | 1005/sample-0177/record.yaml | 4 | rule:generic-api-key | compose |  |
| Gitleaks default | FN | 1005/sample-0178/record.env | 1 | telegram | utf16 |  |
| Gitleaks default | FN | 1005/sample-0179/record.py | 1 | generic-base64 | typed |  |
| Gitleaks default | FN | 1005/sample-0181/record.env | 2 | random-password | utf16 |  |
| Gitleaks default | FN | 1005/sample-0182/record.json | 1 | jwt | json |  |
| Gitleaks default | FP | 1005/sample-0182/record.json | 1 | rule:generic-api-key | json |  |
| Gitleaks default | FN | 1005/sample-0185/record.ini | 4 | github | ini |  |
| Gitleaks default | FN | 1005/sample-0186/record.yaml | 3 | anthropic | yaml |  |
| Gitleaks default | FN | 1005/sample-0187/record.yaml | 4 | github | compose |  |
| Gitleaks default | FN | 1005/sample-0189/record.tf | 3 | pypi | terraform |  |
| Gitleaks default | FP | 1005/sample-0189/record.tf | 3 | rule:generic-api-key | terraform |  |
| Gitleaks default | FN | 1005/sample-0191/Dockerfile | 3 | database | docker |  |
| Gitleaks default | FN | 1005/sample-0192/record.yaml | 4 | anthropic | kubernetes |  |
| Gitleaks default | FN | 1005/sample-0193/record.js | 2 | random-password | javascript |  |
| Gitleaks default | FN | 1005/sample-0195/record.env | 2 | anthropic | cp1251 |  |
| Gitleaks default | FN | 1005/sample-0197/record.env | 2 | database | env |  |
| Gitleaks default | FN | 1005/sample-0200/record.yaml | 4 | passphrase | kubernetes |  |
| Gitleaks default | FN | 1005/sample-0201/record.yaml | 4 | anthropic | compose |  |
| Gitleaks default | FN | 1005/sample-0202/record.py | 4 | random-password | typed |  |
| Gitleaks default | FN | 1005/sample-0203/record.ts | 3 | random-password | javascript |  |
| Gitleaks default | FN | 1005/sample-0204/record.yaml | 4 | anthropic | compose |  |
| Gitleaks default | FN | 1005/sample-0206/record.cfg | 3 | passphrase | ini |  |
| Gitleaks default | FN | 1005/sample-0207/record.tf | 2 | openai | terraform |  |
| Gitleaks default | FP | 1005/sample-0207/record.tf | 2 | rule:generic-api-key | terraform |  |
| Gitleaks default | FN | 1005/sample-0208/record.conf | 4 | low-entropy | ini |  |
| Gitleaks default | FN | 1005/sample-0210/record.yaml | 4 | generic-hex | kubernetes |  |
| Gitleaks default | FN | 1005/sample-0212/record.yaml | 4 | low-entropy | kubernetes |  |
| Gitleaks default | FN | 1005/sample-0214/record.tf | 2 | random-password | terraform |  |
| Gitleaks default | FN | 1005/sample-0217/Dockerfile | 2 | openai | docker |  |
| Gitleaks default | FP | 1005/sample-0217/Dockerfile | 2 | rule:generic-api-key | docker |  |
| Gitleaks default | FN | 1005/sample-0219/Dockerfile | 3 | random-password | docker |  |
| Gitleaks default | FN | 1005/sample-0220/record.sh | 4 | database | shell |  |
| Gitleaks default | FN | 1005/sample-0221/record.env | 3 | openai | cp1251 |  |
| Gitleaks default | FP | 1005/sample-0221/record.env | 3 | rule:generic-api-key | cp1251 |  |
| Gitleaks default | FN | 1005/sample-0222/record.env | 4 | pypi | utf16 |  |
| Gitleaks default | FN | 1005/sample-0223/record.env | 3 | openai | utf16 |  |
| Gitleaks default | FN | 1005/sample-0225/record.txt | 4 | anthropic | plain |  |
| Gitleaks default | FN | 1005/sample-0226/record.yaml | 3 | private-key | yaml |  |
| Gitleaks default | FN | 1005/sample-0227/record.env | 1 | anthropic | env |  |
| Gitleaks default | FN | 1005/sample-0229/Dockerfile | 1 | openai | docker |  |
| Gitleaks default | FP | 1005/sample-0229/Dockerfile | 1 | rule:generic-api-key | docker |  |
| Gitleaks default | FN | 1005/sample-0231/record.json | 4 | pypi | json |  |
| Gitleaks default | FP | 1005/sample-0231/record.json | 4 | rule:generic-api-key | json |  |
| Gitleaks default | FN | 1005/sample-0232/record.json | 3 | openai | same-line |  |
| Gitleaks default | FP | 1005/sample-0232/record.json | 3 | rule:generic-api-key | same-line |  |
| Gitleaks default | FN | 1005/sample-0233/record.sh | 2 | low-entropy | shell |  |
| Gitleaks default | FN | 1005/sample-0234/record.env | 1 | telegram | env |  |
| Gitleaks default | FN | 1005/sample-0236/record.yaml | 4 | low-entropy | kubernetes |  |
| Gitleaks default | FN | 1005/sample-0237/record.py | 2 | low-entropy | typed |  |
| Gitleaks default | FN | 1005/sample-0239/record.js | 4 | anthropic | javascript |  |
| Gitleaks default | FN | 1005/sample-0240/record.env | 4 | private-key | cp1251 |  |
| Gitleaks default | FN | 1005/sample-0242/record.env | 4 | private-key | env |  |
| Gitleaks default | FN | 1005/sample-0243/record.py | 4 | slack | comment |  |
| Gitleaks default | FN | 1005/sample-0244/record.ini | 4 | google | crlf |  |
| Gitleaks default | FP | 1005/sample-0244/record.ini | 4 | rule:gcp-api-key | crlf |  |
| Gitleaks default | FN | 1005/sample-0247/record.ini | 4 | openai | crlf |  |
| Gitleaks default | FP | 1005/sample-0247/record.ini | 4 | rule:generic-api-key | crlf |  |
| Gitleaks default | FN | 1005/sample-0248/record.env | 3 | openai | utf16 |  |
| Gitleaks default | FN | 1005/sample-0249/Dockerfile | 1 | telegram | docker |  |
| Gitleaks default | FN | 1005/sample-0250/record.yaml | 4 | google | yaml |  |
| Gitleaks default | FP | 1005/sample-0250/record.yaml | 4 | rule:gcp-api-key | yaml |  |
| Gitleaks default | FN | 1005/sample-0251/record.json | 4 | google | json |  |
| Gitleaks default | FP | 1005/sample-0251/record.json | 4 | rule:gcp-api-key | json |  |
| Gitleaks default | FN | 1005/sample-0252/record.tf | 1 | pypi | terraform |  |
| Gitleaks default | FP | 1005/sample-0252/record.tf | 1 | rule:generic-api-key | terraform |  |
| Gitleaks default | FN | 1005/sample-0254/record.txt | 4 | database | plain |  |
| Gitleaks default | FN | 1005/sample-0255/record.env | 3 | random-password | env |  |
| Gitleaks default | FN | 1005/sample-0256/record.env | 3 | passphrase | cp1251 |  |
| Gitleaks default | FN | 1005/sample-0258/record.cfg | 1 | jwt | ini |  |
| Gitleaks default | FP | 1005/sample-0258/record.cfg | 1 | rule:generic-api-key | ini |  |
| Gitleaks default | FN | 1005/sample-0259/record.env | 4 | generic-hex | env |  |
| Gitleaks default | FN | 1005/sample-0260/record.env | 3 | pypi | env |  |
| Gitleaks default | FP | 1005/sample-0260/record.env | 3 | rule:generic-api-key | env |  |
| Gitleaks default | FN | 1005/sample-0264/record.yaml | 4 | telegram | yaml |  |
| Gitleaks default | FN | 1005/sample-0265/record.env | 3 | telegram | cp1251 |  |
| Gitleaks default | FN | 1005/sample-0267/Dockerfile | 4 | slack | docker |  |
| Gitleaks default | FP | 1005/sample-0267/Dockerfile | 4 | rule:generic-api-key | docker |  |
| Gitleaks default | FN | 1005/sample-0269/record.env | 1 | passphrase | env |  |
| Gitleaks default | FN | 1005/sample-0271/record.json | 2 | pypi | same-line |  |
| Gitleaks default | FP | 1005/sample-0271/record.json | 2 | rule:generic-api-key | same-line |  |
| Gitleaks default | FN | 1005/sample-0274/record.yaml | 4 | low-entropy | kubernetes |  |
| Gitleaks default | FN | 1005/sample-0275/record.yaml | 4 | pypi | kubernetes |  |
| Gitleaks default | FP | 1005/sample-0275/record.yaml | 4 | rule:generic-api-key | kubernetes |  |
| Gitleaks default | FN | 1005/sample-0276/record.js | 4 | passphrase | javascript |  |
| Gitleaks default | FN | 1005/sample-0277/record.env | 3 | private-key | utf16 |  |
| Gitleaks default | FN | 1005/sample-0278/record.yaml | 4 | random-password | kubernetes |  |
| Gitleaks default | FN | 1005/sample-0284/Dockerfile | 2 | github | docker |  |
| Gitleaks default | FN | 1005/sample-0285/record.py | 3 | pypi | comment |  |
| Gitleaks default | FN | 1005/sample-0287/record.json | 4 | passphrase | same-line |  |
