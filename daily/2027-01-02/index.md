# 2027-01-02 每日论文

新增 **6 篇**，其中 3 篇读期刊排版版，1 篇读已发表论文的作者修订稿，2 篇读预印本。另将 G4PLASMA 更新到 v2。台账 **687 → 693**，待取全文仍为 **107** 条。

## 今日选读

| 问题 | 来源与本地全文 | 中文笔记 | 平台 / 专业 |
| --- | --- | --- | ---: |
| 超过静压阈值，衍射支持哪种相？ | [Kishimura 等，AIP Advances](https://doi.org/10.1063/5.0362547) · [9 页](pdfs/mo.pdf) | [MoO₃ 冲击与卸载](notes/kishimura-2026-moo3.md) · [表 I、II 摘录](research/mo-cell.csv) | 7 / 9 |
| 三条反射的拟合偏差能否跨样品使用？ | [Zhang 等，Communications Materials](https://doi.org/10.1038/s43246-026-01322-7) · [10 页](pdfs/quartz.pdf) · [补充材料](pdfs/quartz-si.pdf) | [石英冲击生成斯石英](notes/zhang-2026-quartz.md) · [补表 S3](research/quartz-s3.csv) | 8 / 9 |
| 单机日产量如何换算成合格靶数？ | [Onffroy 等，JACS Au 观点](https://doi.org/10.1021/jacsau.6c01614) · [14 页](pdfs/ife.pdf) | [聚变靶批量制造](notes/onffroy-2026-ife.md) | 8 / 9 |
| 双色驱动的 70% 用什么作分母？ | [Cao 与 Edwards，Phys. Rev. Applied](https://doi.org/10.1103/6qnr-tm78) · [作者稿 16 页](pdfs/hg.pdf) | [强磁场谐波的一维 PIC](notes/cao-2025-harmonics.md) | 8 / 10 |
| 轻、重杂质的扩散机制何时转换？ | [Caplan 与 Smith，预印本](https://arxiv.org/abs/2612.49658v1) · [8 页](pdfs/tracer.pdf) | [强耦合等离子体中的示踪离子](notes/caplan-2026-tracer.md) | 5 / 9 |
| 反演损失接近零，为何还会得到错误解？ | [Lin 与 Keidar，预印本](https://arxiv.org/abs/2612.49922v1) · [54 页](pdfs/lin.pdf) | [氩放电、先验与物理信息神经网络](notes/lin-2026-identifiability.md) | 5 / 9 |

两项评分各满 10 分，供库内选读。PDF 和提取文本保留在本机，远端可通过来源链接查阅。

## 两项冲击实验怎么比较

- **压力的来源不同。** MoO₃ 用另测的 PET 波速和多孔介质阻抗匹配估得峰压 44 ± 1 GPa。石英由自由面速度和 Hugoniot 推得高能组 38 ± 2 GPa。两者都是离散发次的延时扫描，峰压不能代替逐帧压力。
- **比较拟合前先核基准。** MoO₃ 在 14–20 ns 以 II 相为主，25 ns 回到以 α 相为主。表 I 的 0 ns 体积按晶格参数复算为 50.706 Å³，表列 50.824 Å³，卸载后增幅相应为 0.960% 和 0.726%。石英补表 S3 中，单晶和多晶反射的平均绝对晶面间距偏差分别为 0.00505 和 0.01142 Å。
- **其他研究的量也要分清。** 264 万件/日是 75 μm 像素配置的打印上限。谐波模拟的约 70% 针对两色总入射能量。扩散律的约 10% 来自与分子动力学比较。氩放电算例仅有 31/100 个网络落入合成真值格，独立密度约束改变了可辨识性。

## 版本和证据

- [G4PLASMA 原笔记](../2027-01-01/notes/cirrone-2026-g4plasma.md)已补 [v2](pdfs/g4v2.pdf) 对照。首页第五作者由 S. Ali 改为 A. Saim，另有 ORCID 行和版本日期变化，第 2–13 页文本及 120 dpi 渲染一致。保留 v1 和首次入库日。Cao 的期刊版发表于 2025-12-26，此次按 v2 公告补录。石英 [早期稿](pdfs/quartz-early.pdf)与排版版合并记一篇。
- [Crossref](research/crossref_discovery.json) 在线日期检索覆盖 1 月 1–2 日十组主题（400 行、342 个 DOI）与 12 月 25 日至 1 月 2 日十六组期刊题名（522 行、444 个 DOI），每组至多 40 行，合并 748 个 DOI。[arXiv](research/arxiv_discovery.json) 的 13 类均为 1 月 1 日公告，35 组逐项核数，共 687 行、637 个编号。仅覆盖这些窗口和排序范围。未整队重试，未选入新的转换靶光中子产额实验。
- 共校验 9 份 PDF、162 页，包括新增主文 111 页、G4PLASMA 修订稿 13 页、石英早期稿和补件各 19 页。石英排版版的 file 显示 23 页，pdfinfo、PyMuPDF、pypdf、逐页文字与渲染均为 10 页。MinerU 返回 401 后改用本地 Poppler 和 PyMuPDF。ACS 主文已核，补件受限。未重跑实验、模拟或训练。
- [来源及访问记录](research/sources.json) · [去重和版本对照](research/dedup_checks.json) · [PDF 检查](pdf_validation.json) · [复算脚本](research/check_numbers.py) · [复算输出](research/static_arithmetic.json) · [索引保留情况](research/index_rebuild_preservation.json) · [验收](research/verification.json) · [运行摘要](run_results.json)
