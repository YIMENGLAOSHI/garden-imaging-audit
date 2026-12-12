# -*- coding: utf-8 -*-
"""J6 S1 检索器试点：1 组主张 + 2 组零模型的 PubMed 检索框，真实 esearch 取计数。
只验证"检索框可复算"，不做任何判定（判定在 S2 预注册批次）。
检索框属 S1 产物：预注册批次开始前可修订，批次开始后冻结。
"""
import json, os, time, urllib.parse, urllib.request

UA = "garden-imaging-audit/0.1 (research retrieval; contact: github.com/yimeng2026)"
BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"

def esearch_count(term):
    q = urllib.parse.quote(term)
    url = BASE + "?db=pubmed&term=%s&retmax=0" % q
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    last = None
    for _ in range(8):
        try:
            with urllib.request.urlopen(req, timeout=45) as x:
                import xml.etree.ElementTree as ET
                root = ET.fromstring(x.read())
                return int(root.findtext("Count")), url
        except Exception as e:
            last = e; time.sleep(4)
    raise SystemExit("esearch failed: %r" % last)

FRAME = {
 "proposed": {
   "intent": "影像 AI 论文，摘要级含临床性能主张（外部验证/临床使用/临床决策）",
   "term": '("deep learning"[tiab] OR "artificial intelligence"[tiab] OR radiomics[tiab]) '
           'AND (CT[tiab] OR MRI[tiab] OR radiograph*[tiab] OR ultrasound[tiab]) '
           'AND ("clinical performance"[tiab] OR "clinical use"[tiab] OR "clinical decision"[tiab])'
 },
 "zero1": {
   "intent": "匹配零模型①：同影像同 AI，仅技术指标（图像重建/phantom/分割基准），无临床主张",
   "term": '("deep learning"[tiab] OR "artificial intelligence"[tiab] OR radiomics[tiab]) '
           'AND (CT[tiab] OR MRI[tiab] OR radiograph*[tiab] OR ultrasound[tiab]) '
           'AND ("image reconstruction"[tiab] OR phantom[tiab] OR segmentation benchmark[tiab]) '
           'NOT ("clinical performance"[tiab] OR "clinical use"[tiab] OR "clinical decision"[tiab])'
 },
 "zero2": {
   "intent": "匹配零模型②：同影像，临床基线=医师报告/既有系统（无 AI），供基率对照",
   "term": '(CT[tiab] OR MRI[tiab] OR radiograph*[tiab] OR ultrasound[tiab]) '
           'AND ("radiologist performance"[tiab] OR "clinical decision"[tiab]) '
           'NOT ("deep learning"[tiab] OR "artificial intelligence"[tiab] OR radiomics[tiab])'
 },
}

out = {"note": "S1 检索框可行性验证：只取检索计数与可复算 URL，不做判定。",
       "freeze_rule": "预注册批次开始后本检索框冻结", "queries": []}
for key, spec in FRAME.items():
    n, url = esearch_count(spec["term"])
    out["queries"].append({"key": key, "intent": spec["intent"], "count": n, "url": url})
    print("%-8s count=%-7d %s" % (key, n, spec["intent"][:40]))
    time.sleep(1)

os.makedirs(r"D:\Synthesis\garden-index\s1", exist_ok=True)
open(r"D:\Synthesis\garden-index\s1\s1_counts.json", "w", encoding="utf-8").write(
    json.dumps(out, ensure_ascii=False, indent=1))
md = ["# J6 S1 检索器试点 — 可复算 URL 清单", "",
      "> 只验证检索框可复算；**不做任何判定**（判定在 S2 预注册批次）。检索框在预注册批次开始后冻结。", ""]
for q in out["queries"]:
    md += ["## %s（count=%d）" % (q["key"], q["count"]), "", "意图：" + q["intent"], "",
           "```", q["url"], "```", ""]
open(r"D:\Synthesis\garden-index\s1\s1_urls.md", "w", encoding="utf-8").write("\n".join(md))
print("saved s1_counts.json / s1_urls.md")
