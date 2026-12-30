# 2026-12-31 每日论文

新增 **7 篇**，含 4 篇期刊正式版、1 篇期刊在刊稿、2 篇 arXiv v1。台账 **674 → 681**，其中三篇来自原重试队列，待取全文 **110 → 107**。另为一篇 7 月旧稿补上期刊 DOI。

## 先看转换靶和同位素

| 研究问题 | 来源与本地全文 | 中文笔记 | 平台 / 专业 |
| --- | --- | --- | --- |
| 端点能量能否代替单能截面？ | [Timchenko 等，PRC](https://doi.org/10.1103/l8lx-jr9h) · [12 页](pdfs/nb.pdf) | [钽转换靶与钼活化](notes/timchenko-2026-mo-nb98m.md) · [表 II 数据](research/nb-table-ii.csv) | 9 / 10 |
| 激光质子制备 ¹⁸F 已达到多少活度？ | [Salvadori 等，预印本](https://arxiv.org/abs/2612.46931v1) · [13 页](pdfs/f18.pdf) | [低频实验与高频外推](notes/salvadori-2026-fluorine18.md) | 5 / 10 |
| 总注量准确能保证每个能群都准吗？ | [Wang 等，预印本](https://arxiv.org/abs/2612.46214v1) · [13 页](pdfs/bnct.pdf) | [BNCT 中子束的空间与能谱反演](notes/wang-2026-bnct-unfolding.md) | 5 / 9 |
| 哪些核的俘获模型更贴近历史数据？ | [Canbula 等，IJPAS](https://doi.org/10.29132/ijpas.1883590) · [11 页](pdfs/cap.pdf) | [四个核的 EXFOR 逐点比较](notes/canbula-2026-capture.md) | 5 / 8 |

- **钼活化**提供 29 个端点的 37 条测量。先按靶位光子谱加权，再与表 II 的 μb 比较。图 8 使用 mb。两种清除电子的装置用于检验次级中子干扰，电子来自直线加速器。
- **¹⁸F** 的实测值为 5.0 ± 0.6 Bq。按文中时间，5.9 Bq 停照后冷却 60 min 应余约 4.04 Bq，文中为 5.1 Bq。高频方案按一个半衰期 8.1 MBq 和恒定产率推算，12 h 应为约 16.03 MBq，作者写约 53 MBq。两处都需核实时间基准和源强假设。
- **中子诊断**的 0.9% 是模拟总注量偏差，分能群平均偏差达 20.6%。原稿式（8）的残差未印平方，照式求解会允许零解，需核对实现。**中子俘获**比较说明等权残差对采样密度敏感，具体束线还要用自己的谱折叠响应。

## 等离子体、加速与强场理论

| 研究问题 | 来源与本地全文 | 中文笔记 | 平台 / 专业 |
| --- | --- | --- | --- |
| 低压蓝移、高压红移的幅值能否重现？ | [Wei 等，Communications Physics](https://doi.org/10.1038/s42005-026-02913-z) · [9 页](pdfs/phase.pdf) · [补充 17 页](pdfs/phase-s2.pdf) | [微波透射实验与 PIC-MCC](notes/wei-2026-time-refraction.md) | 8 / 9 |
| 193 nm 深紫外驱动能否实现多级加速？ | [Gordon 等，PRResearch](https://doi.org/10.1103/78bn-rj6r) · [10 页](pdfs/uv.pdf) | [单级束团与放大器模拟](notes/gordon-2026-arf-staging.md) | 8 / 10 |
| 恒磁场中的跨级形状因子能否当静态磁矩？ | [Ayala 等，PRD](https://doi.org/10.1103/6snk-tn54) · [30 页](pdfs/qed.pdf) | [单圈顶角和朗道能级](notes/ayala-2026-qed-vertex.md) | 9 / 8 |

两项评分各满 10 分，供库内选读。微波初始频移实测约 −20 和 +25 MHz，模拟约 −40 和 +100 MHz。准分子激光的约 30 GeV、12 pC 来自单级计算。恒磁场论文讨论选定张量项，跨级零动量极限不直接给出实光子跃迁率。

## 版本与去重

- 三条旧候选取得全文。PRC、PRResearch 按 PDF 首页的 12-30、12-23 发表日期记录。Wei 等保留官网首发 10-13、另列 Crossref 的 12-30，所读 PDF 标为 Article in Press。科学补充是 MOESM2。MOESM1 为审稿记录，未计入正文或补充。
- [低相干激光热电子旧笔记](../2026-07-15/notes/Huiya%20Liu%20et%20al.%20-%202026%20-%20Efficient%20hot%20electron%20generation%20via%20low-coherence%20lasers.md)对应 [Nuclear Fusion 67, 036005](https://doi.org/10.1088/1741-4326/aec88d)，2026-12-15 上线。比对题名、16 位作者与实验条件后只更新出版元数据。保留原稿，未逐页对照期刊版。
- Ayala 等的 [arXiv 稿](https://arxiv.org/abs/2607.10015)作为同作别名。两篇新预印本均于 12-29 提交、12-30 公告，未核实同作正式版。余下旧队列未批量重试。

## 检索与验收

[Crossref](research/crossref_discovery.json) 按在线日期检索。12-30 至 12-31 十组主题查询得 400 行、348 个 DOI，12-23 至 12-31 十六组期刊题名查询得 522 行、428 个 DOI，合并 723 个 DOI。每组按相关度最多 40 条。[arXiv 13 类](research/arxiv_discovery.json)覆盖 12-30 公告，34 个分组均与公告数相符，652 行合并为 604 个编号。以上为有范围限制的筛选。

七篇正文 98 页，加科学补充共 115 页。8 份 PDF 各两次下载的 SHA-256 一致。MinerU 首次请求返回 HTTP 401 / A0211，停止重试，改用本地布局文本、页面渲染和图表核读。¹⁸F 文稿的字体警告见校验记录。PDF 和提取文本仅存本机，开放许可论文摘取 11 幅图。未重跑作者模拟或实验。

[来源和版本](research/sources.json) · [去重与移出记录](research/dedup_checks.json) · [PDF 校验](pdf_validation.json) · [图源清单](research/figure_manifest.json) · [复算脚本](research/check_numbers.py) · [复算值](research/static_arithmetic.json) · [旧索引保留](research/index_rebuild_preservation.json) · [验收记录](research/verification.json) · [运行汇总](run_results.json)
