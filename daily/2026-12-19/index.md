# 2026-12-19 每日论文维护

新增 **3篇已验证全文／中文笔记**，台账 **644→647**，原644对象保持。包括1篇12-18正式最终版、1篇12-18期刊接收登记触发的既有作者v3补入、1篇最新公告预印本。**96项既有重试逐字节保持，无整队重试或新重试。**

| 论文 | 日期与实际版本 | 全文与笔记 |
|---|---|---|
| 准螺旋仿星器低维几何学习与湍流预测 | JPP92(6)E172，12-18最终VOR；arxiv2603.17366只作同作别名 | [19页PDF](pdfs/geometry_pdf.pdf) · [中文笔记](notes/wei-2026-geometry-learning.md) |
| 拍瓦激光X射线／中子联合源表征 | DOI10.1103/dkkp-rdhv的12-18接收登记仅Crossref；正式发表未核；实际读09-24作者v3，非新接收稿／VOR | [17页作者PDF](pdfs/beam_pdf.pdf) · [中文笔记](notes/cohen-2026-dual-probing.md) |
| 高重复聚变实验主动质子谱仪 | arxiv2612.27550v1，12-16提交／12-18公告；期刊未核 | [6页PDF](pdfs/proton_pdf.pdf) · [中文笔记](notes/reeve-2026-active-proton-spectrometer.md) |

## 检索与去重

Crossref十主题、online12-18至12-19、每主题前40，共 **400行／324 DOI**；加速、机器学习、光核查询各一次429后第二次200。arXiv十二类12-18公告共 **800行／765 ID、33组、800非空摘要**；按每个dl的new／cross／replacement标题核对数目，acc-ph仅replacement、med-ph无cross，不强算36组。[汇总](research/discovery_sources.json) · [Crossref](research/crossref_discovery.json) · [arXiv](research/arxiv_discovery.json)。

这是有界元数据相关性筛选，非全球穷尽检索或全部候选全文精读。六条[延后线索](research/deferred_candidates.json)均未请求PDF，包括QED飞焦OAM、IFE内爆、一般回旋动理学、辛网络追踪、紧凑D+D中子管理及多镜约束。中子管理论文官方页明确早期接收稿，未当最终VOR或写摘要式笔记。

按新鲜NFKC题名、DOI和明确同作arXiv别名去重。Cohen的dual radiography／dual probing题名变动，与相同作者及ELI-NP／15 J／24 fs／LiF活化场景一致，未重复建作品；Wei的optimized／optimised也只作同作别名。[去重说明](research/dedup_checks.json) · [新增台账对象](research/selected_articles.json) · [官方元数据](research/official_metadata.json)。

## 全文、版本及来源核验

三PDF共 **42页／9,415,850字节**，HTTP/MIME、PDF签名、file、SHA256、pdfinfo、pypdf及PyMuPDF独立页数、逐页非空文字通过；笔记覆盖科学正文、全部图表及附录，参考文献仅结构／关键引用。28份保留原页已视觉查看并回核像素／SHA。[PDF报告](pdf_validation.json) · [几何13原页](research/geometry_figure_manifest.json) · [双源10原页](research/beam_figure_manifest.json) · [谱仪5原页](research/proton_figure_manifest.json)。PDF／文本按项目规则Git忽略、本地保存；笔记、原页与元数据跟踪。

Cohen接收页403 HTML、官方harvest404 JSON，无最终全文；已由官方arXiv取得可验证同作v3，因此不另建重复重试。期刊接收日期和published-online同为12-18，仅登记，正式发表日留空。所读v3与12月接收稿之间未逐版比较。[Crossref登记](research/beam_crossref.json) · [接收页](research/beam_accepted_access.json) · [harvest](research/beam_harvest_access.json) · [作者PDF](research/beam_pdf_access.json)。

MinerU本轮0请求，历史11-30认证401/A0211未复测，本地提取／原页补核；质子谱仪和双源PDF字体类型警告保留，不改原件。没有取得或运行作者代码、权重、数据、输入或实验。

## 科学边界与接续

- **仿星器**：13,949个指定QH平衡的765系数可压3维，但RH在ι0=1.35时3维误差15%、7维2.3%；输运R²为0.717／0.899。RH是理论标签，ITG是静电绝热电子GTC；RH与输运非单调。印刷损失、力残差单位、KL权重和Bohm／gyro-Bohm标注需澄清。
- **双源**：活化约束估计(5.85±0.48)×10⁷ n/shot，1–10 MeV约(6.38±1.53)×10⁶ n/(sr·shot)；连续中子谱和活化分项仍借模型。光子转换效率单位sr⁻¹，0.76–0.82 mm为系统有效尺寸上界。NRTA与<5%ToF仅模拟；厚度／角度／核素／归一印刷差异单列。[静态算术](research/beam_static_arithmetic.json)不是物理程序复跑。
- **质子谱仪**：10⁵合成质子、50次模拟的峰位偏差≤45 keV，secondary宽度偏差319 keV；不是单粒子分辨率或真机验收。式2能量／电荷响应定义、背景、EMP、动态范围及重复损伤需实测闭环。

[运行结果](run_results.json) · [索引保留](research/index_rebuild_preservation.json) · [最终审计](research/verification.json)。本轮没有完成新的光核核素生产、临床剂量、实际NRTA或完整屏蔽验收。
