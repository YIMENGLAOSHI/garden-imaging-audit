# J6 S1 检索器试点 — 可复算 URL 清单

> 只验证检索框可复算；**不做任何判定**（判定在 S2 预注册批次）。检索框在预注册批次开始后冻结。

## proposed（count=3185）

意图：影像 AI 论文，摘要级含临床性能主张（外部验证/临床使用/临床决策）

```
https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=%28%22deep%20learning%22%5Btiab%5D%20OR%20%22artificial%20intelligence%22%5Btiab%5D%20OR%20radiomics%5Btiab%5D%29%20AND%20%28CT%5Btiab%5D%20OR%20MRI%5Btiab%5D%20OR%20radiograph%2A%5Btiab%5D%20OR%20ultrasound%5Btiab%5D%29%20AND%20%28%22clinical%20performance%22%5Btiab%5D%20OR%20%22clinical%20use%22%5Btiab%5D%20OR%20%22clinical%20decision%22%5Btiab%5D%29&retmax=0
```

## zero1（count=2041）

意图：匹配零模型①：同影像同 AI，仅技术指标（图像重建/phantom/分割基准），无临床主张

```
https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=%28%22deep%20learning%22%5Btiab%5D%20OR%20%22artificial%20intelligence%22%5Btiab%5D%20OR%20radiomics%5Btiab%5D%29%20AND%20%28CT%5Btiab%5D%20OR%20MRI%5Btiab%5D%20OR%20radiograph%2A%5Btiab%5D%20OR%20ultrasound%5Btiab%5D%29%20AND%20%28%22image%20reconstruction%22%5Btiab%5D%20OR%20phantom%5Btiab%5D%20OR%20segmentation%20benchmark%5Btiab%5D%29%20NOT%20%28%22clinical%20performance%22%5Btiab%5D%20OR%20%22clinical%20use%22%5Btiab%5D%20OR%20%22clinical%20decision%22%5Btiab%5D%29&retmax=0
```

## zero2（count=7056）

意图：匹配零模型②：同影像，临床基线=医师报告/既有系统（无 AI），供基率对照

```
https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=%28CT%5Btiab%5D%20OR%20MRI%5Btiab%5D%20OR%20radiograph%2A%5Btiab%5D%20OR%20ultrasound%5Btiab%5D%29%20AND%20%28%22radiologist%20performance%22%5Btiab%5D%20OR%20%22clinical%20decision%22%5Btiab%5D%29%20NOT%20%28%22deep%20learning%22%5Btiab%5D%20OR%20%22artificial%20intelligence%22%5Btiab%5D%20OR%20radiomics%5Btiab%5D%29&retmax=0
```
