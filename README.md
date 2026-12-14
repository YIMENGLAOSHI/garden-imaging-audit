# J6 医学影像AI主张可证伪审计协议 —— 千界花园（J 系）


> [!NOTE]
> **📌 仓库状态** · 🟢 活跃 · `Python` · 最近推送 2026-12-12 · 30 次提交 · **千界花园 J6 系**
> 🏠 [账户主页](https://github.com/yimeng2026) ｜ 🗂 [全目录 garden-index](https://github.com/yimeng2026/garden-index) ｜ 📜 [运营登记 garden-registry](https://github.com/yimeng2026/garden-registry)

医学影像 AI 论文/模型的可证伪第三方审计：对「模型 X 在病灶 Y 上达 Z 性能（可临床）」类主张，检验**外部验证缺失、数据/切片泄露、基线丢失、自验证**四类可检验缺口，产出五态判定并登记 H9。本仓只出**协议、检索器、判定器与复算脚本**；实际检索/判定由协议执行并在台账登记。

**文档**：docs/立项说明书.md、docs/数据纪律.md、docs/复用矩阵.md、templates/、ledger/。**专利**：patents/ 专利判定：**不立** —— 临床级可证伪审计判据在社区中传播的价值最大。

## 🔗 关联项目（千界花园）

| 项目 | 关系 |
|---|---|
| [garden-medfalsify](https://github.com/yimeng2026/garden-medfalsify) | 母协议（J1 FLORA 模式的医学推广） |
| [garden-null-registry](https://github.com/yimeng2026/garden-null-registry) | null/负结果登记出口 |
| [garden-leakcheck](https://github.com/yimeng2026/garden-leakcheck) | 数据泄露检查器（影像切片泄露同源） |
| [garden-baserate](https://github.com/yimeng2026/garden-baserate) | 基率平原检查（SID-F8） |
| [evidence-schema](https://github.com/yimeng2026/evidence-schema) | 证据格式单一映射源 |

**完整目录**：[garden-index](https://github.com/yimeng2026/garden-index)

---

**跨线连接层**：[映射表](https://github.com/yimeng2026/garden-crosswalk) · [领域模板](https://github.com/yimeng2026/garden-templates) · [端到端演示](https://github.com/yimeng2026/garden-demo) · [总索引](https://github.com/yimeng2026/garden-index)

## 📊 批次1 结果（S2 已闭环 · 2026-12-12）

**判定=通过**（预注册冻结 @3132f9e8）：临床级主张影像 AI 论文的摘要级**外部验证缺失率 EV_miss = 22/30 = 73.3%**，Wilson 95% CI **[55.6%, 85.8%]**（下界>0.5）。

- 次要：临床基线对比 7/30；**患者/切片级泄露披露 0/30**；SID-F7 冒充 0
- 对照：zero1 技术框 0/15 临床主张标记（打分器区分主张类型而非摘要风格）
- 证据：s2_evidence/（30 行逐篇原文摘录，sha256 锚定）· 台账 J6-B1 · H9 登记 NR-2026-j6-batch1
- 诚实边界：摘要级关键词操作化指标，非全文；判「证据是否支持主张」，非真伪指控
