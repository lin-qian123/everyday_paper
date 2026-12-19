# 每日论文：2026-12-20

本轮补读上次留待阅读的两条高相关线索，新增 **2篇经验证全文／中文结构化笔记**，台账 **647→649**。一篇为12-18提前公开的同行评审接收稿（Article in Press，非最终VOR），一篇为12-17提交／12-18公告的作者v1。没有把旧公告写成12-20新发表。

| 论文 | 版本与日期 | 中文笔记 | 本轮核验的重点 |
| --- | --- | --- | --- |
| [Lattice-structured neutron management for compact D+D fusion sources](https://doi.org/10.1038/s41598-026-78667-z) | Scientific Reports；10-27接收、12-18提前公开；26页Article in Press | [D+D中子管理与同剂量屏蔽质量](notes/kilic-2026-neutron-management.md) | 材料效应与条件性源项分开；源项按每次D+D反应归一；统计误差不包括全部分支比与核库系统误差 |
| [Generation and transport of electron-positron beams using flying-focus pulses with orbital angular momentum](https://arxiv.org/abs/2612.27863v1) | 12-17提交／12-18公告；16页作者v1；期刊未核实 | [飞焦对产生与输运](notes/rahman-2026-flying-focus-pair-transport.md) | 全体对数、末态约束子群与能量分开；外场粒子模拟，不是自洽PIC／实验；初级光子衰变基准不同于总对产额 |

## 检索、去重与取得范围

- Crossref十主题，online日期12-19至12-20，每题最多40条，合计398行／310 DOI；转换靶主题一次429后有界恢复。该窗口的有界筛选没有选择新的高相关正式研究；不声称全世界无新论文。
- 官方arXiv十三类：沿用上轮十二类，加physics.data-an。最新仍为12-18公告，new／cross／replacement共810行／770 ID，35组计数与810条非空摘要核对。与上轮计数不同来自新增类别，不是新公告日。
- 两篇均通过标题、DOI、arXiv及已有显式同作别名检查，无重复入库；原647对象保持。现有96条重试文件保持，未对整队再次探测，也没有新增下载失败项。
- 四条上轮未读线索继续延后，另留一条低优先级EHD气流元数据线索；见[延后候选](research/deferred_candidates.json)。它们没有本轮PDF请求，不构成已读笔记或失败重试。
- [检索范围](research/discovery_sources.json)、[Crossref结果](research/crossref_discovery.json)、[arXiv结果](research/arxiv_discovery.json)、[版本判定](research/source_status_decisions.json)、[去重检查](research/dedup_checks.json)。Crossref的LSAS链接标记content-version=vor，但官网及PDF明确Article in Press，因此采用来源明确的版本说明。

## 全文核验与阅读边界

两PDF共42页、4,677,468字节，官方入口HTTP200及application/pdf、PDF签名、SHA-256、`file`／`pdfinfo`、pypdf与PyMuPDF独立页数、逐页非空文字检查通过，见[核验报告](pdf_validation.json)。`file`的LSAS简述报25页，但页树根计数、`pdfinfo`、pypdf和PyMuPDF均为26，实际按26页核查；FF提取的字体类型警告保留，未改写原PDF。全部科学正文、附录、图表已读；参考文献只核结构与关键来源，不表示读过全部引用论文。原页视觉覆盖与像素／哈希检查见图像manifest及[最终校验](research/verification.json)。

MinerU本轮做一次认证初始化请求，返回HTTP401/A0211“user token expired”，未上传PDF，转用本地文字提取与原页视觉检查；见[认证证据](research/mineru_availability.json)。没有把本地提取称为MinerU成功。

原始PDF和提取TXT按项目既有规则保存在本地 `pdfs/`，Git忽略；笔记、原页摘录、来源与核验记录纳入仓库。远端克隆后可沿官方链接重新获取PDF，并用记录的SHA核对。

## 研究价值与限制

1. **中子防护：**100倍同剂量目标下，BPE→富集LiH→附加Sr条件源项的面质量为20.85→17.19→16.21 g/cm²。材料减重17.6%，源项额外约5.7%，合计22.3%；源项收益随更强衰减目标占比下降。Sr分支比来自既有实验，本文不是新的一体化源／材料实验；均匀化计算没有证明晶格拓扑增益。H*(10)是指定几何的环境剂量当量，不是临床处方剂量或实际场所防护验收。
2. **强场QED束流：**1 kJ、等腰斑指定工况下，FF名义长度约1.1 mm、约25倍SFLG，受约束归一计数0.71对0.54；更多约束粒子同时伴随GeV→百MeV／数十MeV冷却。等峰强度比较有光子束尺寸改变，大产额比还受环峰重叠影响。场包络、统计收敛、76%／78%印刷口径和真实ICS源尚待输入／数据澄清。

本次没有下载作者代码／原始数据或运行作者物理、输运、轨迹、训练及实验。仅做印刷量的静态算术与文档／数据一致性检查；没有新增光核／核素／临床或防护全链验收。

## 完成状态

[运行结果](run_results.json)记录台账、PDF与校验范围。按规则运行 `python scripts/build_indexes.py`，校验后将本轮文件提交并推送origin/master；实际提交与推送状态以Git历史及自动化运行记忆为准。
