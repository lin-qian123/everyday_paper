# 2026-12-30 每日论文

新增 **4 篇**，含 12 月 29 日上线的 3 篇期刊正式版和 1 篇修订预印本。台账 **670 → 674**。NFS 液闪响应以 v2 更新原条目，待取全文维持 **110 条**。

| 阅读顺序与研究问题 | 来源与本地全文 | 中文笔记 | 平台 / 专业 |
| --- | --- | --- | --- |
| 1. 微丝靶产额应比较哪个方向？ | [Feng 等，arXiv v3](https://arxiv.org/abs/2604.23913v3) · [20 页](pdfs/neut.pdf) | [角度、每焦耳产额与模拟锥角](notes/feng-2026-microwire-neutrons.md) | 5 / 10 |
| 2. 氙微滴为何提高电荷态？ | [Psikal、Fiedorowicz，PPCF 68, 125025](https://doi.org/10.1088/1361-6587/aed042) · [11 页](pdfs/xe.pdf) | [碰撞电离与 SMILEI 输入核查](notes/psikal-2026-xenon-aerosol.md) | 8 / 10 |
| 3. 轴子产生能否从毫米外推到米？ | [An 等，PRD 114, 115040](https://doi.org/10.1103/xscl-p49p) · [9 页](pdfs/axion.pdf) | [色散匹配与再生光子判据](notes/an-2026-plasma-axions.md) | 9 / 8 |
| 4. 石墨羽流两个透射谷如何取时？ | [Nanda 等，Physica Scripta 102, 015602](https://doi.org/10.1088/1402-4896/aed05a) · [11 页](pdfs/graphite.pdf) · [补充 5 页](pdfs/supp.pdf) | [冷态归一与到达时间](notes/nanda-2026-graphite-transmission.md) | 6 / 8 |

两项评分各满 10 分，供库内选读。页数链接指向本机保存的 PDF。石墨论文按在线日期入库，卷期年为 2027。

## 建议先读中子源和液闪响应

- **源项。** Feng 等首投 4 月 26 日，12 月 28 日更新至 v3。LiD 实验在 0° 测得 (7.13 ± 0.87) × 10⁶ n/(sr·J)，−30° 峰值为 (8.33 ± 0.92) × 10⁶。用同处列出的每球面度峰值反推约 41.4 J，须对照装置概述的约 30 J 核实逐发归一。Be 的 6.68 × 10⁷ 是前向 20° 半角锥内模拟平均。
- **探测器。** [NFS 旧笔记与修订补记](../2026-11-20/notes/perez-2026-neutron-response.md) · [v2 链接](https://arxiv.org/abs/2611.24118v2) · [11 页](pdfs/nfs.pdf)。v2 明确 MONSTER 通过统一除以 1.29 对齐 5 MeV Geant4 效率，sTED 才采用绝对归一。两个探测器的阈值、光产额和谱形不同，不能直接套用到 SILEX-II。
- **复现条件。** 两个小液滴输入都将 250 nm 用作半径，与正文所列直径相差一倍。轴子论文的耦合灵敏度依赖约 385 倍长度外推和 259.2 万发的一光子条件。石墨论文给出了背景扣除与两组重复扫描，同一距离的示例取时和汇总图仍需核对。

## 检索、去重与全文校验

[Crossref 检索](research/crossref_discovery.json)按在线日期筛选，12 月 29–30 日十组主题查询返回 400 行、325 个 DOI，12 月 22–30 日十六组期刊题名查询返回 522 行、428 个 DOI，共 702 个独立 DOI。每组按相关性最多取 40 条。覆盖激光等离子体、强场 QED、高能量密度、PIC、机器学习、转换靶、光核、中子、同位素、辐照诊疗、诊断与防护材料。检索有范围限制。

[arXiv 13 类](research/arxiv_discovery.json)均为 12 月 29 日公告，37 个分组的公告数和条目数一致，1,484 行合并为 1,368 个独立编号。逐项核对所选论文与既有台账、重试记录及同作别名。轴子预印本此前只见于[未读线索](../2026-11-25/index.md)，本次只计正式版。未对旧队列发起批量请求。[来源与版本](research/sources.json) · [去重依据](research/dedup_checks.json)。

4 篇新增正文共 51 页，另有补充材料和既有论文 v2，共 6 个 PDF、67 页。四篇正文各取得两份完整下载。APS 和中子源 v3 字节相同，两个 IOP 文件各自仅封面下载标记文本有差异，其余内容经逐页渲染对照一致。MinerU 命令和令牌不可用，使用本地布局文本、原页和图表交叉核对。两份 arXiv 稿的字体类型警告留在验证记录中。只在本地保存 PDF 和提取文本，保留两篇开放许可论文的 18 幅图。无新增实验或模拟复跑。

[全文校验](pdf_validation.json) · [图表来源](research/figure_manifest.json) · [Zenodo 输入审计](research/zenodo_inputs.json) · [检查脚本](research/check_zenodo.py) · [复算脚本](research/check_numbers.py) · [计算值](research/static_arithmetic.json) · [索引保护](research/index_rebuild_preservation.json) · [验收记录](research/verification.json) · [运行汇总](run_results.json)
