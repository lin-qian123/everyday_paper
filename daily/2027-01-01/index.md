# 2027-01-01 每日论文

新增 **6 篇**，含期刊排版版 1 篇、期刊接收稿 1 篇、arXiv v1 四篇。台账 **681 → 687**，待取全文维持 **107** 条。研究转换靶建议先读钨的分道数据，准备激光束流输入时先看 SULF 分层胶片的统计口径。

## 今日选读

| 问题 | 论文与本地 PDF | 中文笔记 | 平台 / 专业 |
| --- | --- | --- | ---: |
| 相同中子数能否验证 1n 和 2n 分支？ | [Varlamov 等，Chinese Physics C 接收稿](https://doi.org/10.1088/1674-1137/aed3ff) · [20 页](pdfs/w.pdf) | [三种钨的光中子截面](notes/varlamov-2026-tungsten.md) · [积分表](research/w-integrals.csv) | 8 / 10 |
| 去背景后，散射信号能用到多大角度？ | [Šmíd 等，J. Synchrotron Rad. 正式版](https://doi.org/10.1107/S1600577526011112) · [9 页](pdfs/saxs.pdf) | [SAXS 的像素和整图误差](notes/smid-2027-saxs.md) | 8 / 10 |
| 0.85° 半角和 2.2 nC 是否对应同一批质子？ | [Qin 等，预印本](https://arxiv.org/abs/2612.47927v1) · [21 页](pdfs/p.pdf) | [SULF 双层靶与窄束](notes/qin-2026-sulf-protons.md) | 5 / 10 |
| Geant4 和 MATLAB 的一致性验证到哪一步？ | [Cirrone 等，预印本](https://arxiv.org/abs/2612.47534v1) · [13 页](pdfs/g4.pdf) | [G4PLASMA 阻止本领和薄层能损](notes/cirrone-2026-g4plasma.md) | 5 / 10 |
| 弱涡旋光如何改变 X 射线谱和方向？ | [Chen 等，预印本](https://arxiv.org/abs/2612.48241v1) · [10 页](pdfs/x.pdf) | [尾泡漂移与 betatron 辐射](notes/chen-2026-betatron.md) | 5 / 10 |
| 高极化与大轨道角动量能否同时取得？ | [Wang 等，预印本](https://arxiv.org/abs/2612.48346v1) · [6 页](pdfs/spin.pdf) | [自旋翻转后的进动](notes/wang-2026-spin.md) | 5 / 9 |

两项评分均满 10 分，是库内选读参考。PDF 与提取文字保存在本机，网页阅读可用论文链接。

## 三项最容易混用的量

1. **中子与反应事件。** ¹⁸²W 的 14.7–20.8 MeV 积分中，1n 减少 228.2、2n 增加 114.1 MeV·mb，按中子数加权恰好抵消，事件积分下降 8.03%。这是对历史数据重新分道的结果。接收稿表 6 的不等号及 ¹⁸⁶W 末位差异已附核对说明。
2. **单层角宽与积分电荷。** SULF 实测 32.5 MeV 层的全角为 1.7° ± 0.3°，准直电荷 2.2 ± 0.4 nC 覆盖 15.9–37.0 MeV。约 0.008 mm·mrad 的发射度估算使用了模拟源半径。不能把全部电荷放进最小角锥。
3. **像素和散射剖面。** 在实测片段重新合成的验证图上，equnet32 使满足 50% 误差标准的像素信噪比门槛从约 3 降到 0.04，相差 75 倍。按 20% 剖面误差评估，有效 q 范围典型扩大 2.02 倍。公开推理脚本另含图块边缘权重。

## 数值研究与去重

G4PLASMA 的 14,000 点检验针对相同物理模型的两套实现。按 PDF 将元数据连写的两位作者分开。两篇 LG 文章有共同作者。Chen 等计算有限角窗内的光子谱，光子数和辐射能量分别增至 1.51 和 2.74 倍。Wang 等设定电子初始完全极化，讨论注入后约 40% 到 80% 的极化保持。初态、光场和观测量都不同，分别入库。四份预印本均于 2026-12-30 提交，次日公告，未确认期刊版。

## 检索、来源与验收

- [Crossref 检索](research/crossref_discovery.json)按在线日期查 2026-12-31 至 2027-01-01 十组主题，400 行、350 个 DOI。2026-12-24 至 2027-01-01 十六组期刊题名，524 行、444 个 DOI。每组按相关性最多 40 条，合并 741 个 DOI。[arXiv](research/arxiv_discovery.json) 13 类均显示 12 月 31 日公告，35 组逐组核数，672 行、606 个编号。范围有限，不代表全量覆盖。
- IUCr 的 PDF 返回 403，经 [European XFEL](https://xfel.tind.io/record/5018/files/ret5007.pdf) 取得同作排版版。IOP 首次返回 HTML，下载脚本直连获得接收稿。六篇各取得两份有效 PDF，五对 SHA-256 一致。钨稿两份哈希不同，含修改时间差异，20 页文本和 144 dpi 渲染逐页一致。file 显示 10 页，pdfinfo、PyMuPDF 和逐页文本均为 20 页。
- 共 79 页。MinerU 首次返回 HTTP 401 / A0211 后停止提交，改用 pdftotext 布局文本、PyMuPDF 渲染和原页核读。三份预印本有字体类型警告，见校验记录。保留两篇 CC BY 4.0 论文的 9 幅图。仅复算文中数值并静态查阅部分代码，未重做实验、模拟或模型训练。旧队列未批量重试。

[版本记录](research/sources.json) · [去重](research/dedup_checks.json) · [PDF 校验](pdf_validation.json) · [图源](research/figure_manifest.json) · [软件检查](research/software.json) · [复算脚本](research/check_numbers.py) · [数值](research/static_arithmetic.json) · [旧索引保留](research/index_rebuild_preservation.json) · [验收](research/verification.json) · [运行汇总](run_results.json)
