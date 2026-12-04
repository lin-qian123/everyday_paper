# 2026-12-05 每日论文

新增 **2篇12月4日正式最终版全文与中文笔记**，完成台账 **621→623**；既有THz外注入论文原位恢复最终版并纠正接收/发表日期，不重复计数。ICF热电子新候选因全文受限入重试，队列 **83→84**；原83项重试和其余620个完成对象保持不变，无整队下载探测。

|论文|实际版本与入口|证据和关键限制|
|---|---|---|
|Dewitt等：激光离子束俘获/输运后的强度与品质|PRAB 29, 123601，15页最终VOR；[中文笔记](notes/dewitt-2026-ion-transport.md) · [PDF](pdfs/p6rk-2026.pdf) · [正式来源](https://doi.org/10.1103/p6rk-st6c)|实验拟合源＋解析/ASTRA优化，非新注入实验。理想APL的SIS18可接受数增4.5倍，LIGHT到TK入口只增1.25倍；低发散全传输仍缺自洽空间电荷|
|Olšanský等：Microtron MT25光子活化分析|JRNC，6页正式出版社综述；[中文笔记](notes/olsansky-2026-microtron-paa.md) · [PDF](pdfs/microtron-2026.pdf) · [正式来源](https://doi.org/10.1007/s10967-026-11335-8)|常规RF电子源设施/既往应用汇总，声明无新数据集。¹⁵O半衰期原表错误与N检出限单位差异单列；不冒充激光源/临床/防护新验证|

## 同作去重与版本维护

Dewitt与arXiv:2605.09574为同作，首投05-10，作者稿只核身份/摘要/历史，不另计论文；本轮读最终VOR，10-23接收、12-04发表。Microtron为ReviewPaper、11-17接收、12-04发表，所引历史应用不是本轮新实验。见[源元数据](research/source_metadata.json)、[去重检查](research/dedup_checks.json)。

既有Amini DOI **10.1103/wb14-xvj2**从官方harvest取得10页PRResearch **8, 043227**最终VOR。首页确认 **10-09接收、12-04发表**，旧台账把接收当发表已更正；沿用原入库日/笔记路径，原作者稿保留，增加版本来源说明和旧[10-12索引](../2026-10-12/index.md)接续说明。**仅核最终版身份、日期、文件格式与首页；未逐式逐图重审最终版科学内容**。旧笔记仍基于arXiv2604.16059v1。旧对象完整保留于[版本维护记录](research/version_maintenance.json)。

## 受限全文与未读线索

Song的ICF热电子角分布 **10.1103/qnp8-g1zm**：普通PDF **403/text/html/173662字节**；官方harvest **401/application/json/57字节**；HAL精确标题top5 **0条**，有界网页精确标题检索未核实同作作者全文。Crossref现登记12-04在线/最终卷期，网页搜索仍返回11-18接收页，尚无PDF独立确认最终日期。保留精确失败及候选，不写摘要式笔记。见[访问记录](research/fulltext_access.json)、[补充访问](research/additional_access.json)和[下载报告](download_report.json)。

[未读线索](research/deferred_candidates.json)含光弹簧磁场接收登记、JET活化、GPU PIC代码、软X射线激光、热中子屏蔽薄膜和Fokker–Planck/多尺度ML/Vlasov审计预印本，均仅元数据/摘要，未请求PDF，不算下载失败或已读。接收登记不据此认定最终VOR。

## 本轮有界检索

Crossref十主题，在线日12-04至05，每题相关性前40：**400行／346个不同DOI**；激光等离子体、QED、ML三主题各一次429后有界重试恢复200，其余200。arXiv十类最新12-04公告，含全部new/cross/replacement：**557行／533个不同ID**，557条摘要非空，各组解析数与公告总数一致。

完整设置、时间、状态见[检索来源](research/discovery_sources.json)、[Crossref快照](research/crossref_discovery.json)、[arXiv快照](research/arxiv_discovery.json)。结果含无关文章，数量不代表全部相关或已读；检索有界非穷尽。本轮没有整队重试已知受限来源。

## 结果解释与核验

- 离子束：传输率以初始选定能窗数为分母，±5%为半宽；发射度默认4-rms。100%单粒子输运不是实机注入率，归一化能谱峰高不是新增粒子。APL优势依赖理想线性场，低发散/高捕获电荷时空间电荷需补算。
- Microtron：原表将¹⁵O半衰期写1.83 h，IAEA/TUNL评价均约122 s，已独立核实；N表头μg/g与正文wt.%尚不一致，不据最小数字许诺检出限。23 MeV×15 μA=345 W仅参数乘积，非热工或γ转换效率测量。见[核数据/版本核对](research/version_and_nuclear_data_checks.json)、[印刷算术](research/printed_arithmetic.json)。
- 两篇新读PDF **21页／2,740,863字节**，另10页THz维护PDF；合计 **31页／5,393,114字节**。三份均过签名、MIME、SHA、pdfinfo/pypdf/PyMuPDF页数及逐页文本检查。PDF/layout文本按既有约定本地保存、Git忽略。
- 21新源页作总览检查，THz另查看身份首页。全部**21份最终原图/表裁图**已打开，初次截边已修正并重开；源像素与SHA见[图像manifest](research/figure_manifest.json)。Microtron图4只讨论内容，没有新增照片副本。
- MinerU上次实际失败为11-30 HTTP401/A0211，本轮零请求、未复测；明确使用本地提取/渲染。离子束数据归档仅核DataCite元数据，未取归档、未执行作者程序；两新论文及旧THz均未复跑模拟、训练或实验。

[运行结果](run_results.json)、[最终检查](research/verification.json)、[索引重建保留记录](research/index_rebuild_preservation.json)。接续重点为恢复ICF全文、获取离子束固定输入并加入非理想APL/空间电荷，以及核对PAA原始LOD和照射/计数条件；不新增激光光核、核素、诊疗或防护全链验收结论。
