# 2026-12-06 每日论文

新增 **1篇12月5日正式提前在线论文的全文／中文笔记**，完成台账 **623→624**；原623个完成对象保持。新增GPU PIC全文受限重试 **84→85**，原84项保持，无整队下载探测。

|论文|实际版本与入口|证据和限制|
|---|---|---|
|Ramić等：IRMA热中子散射数据、仪器谱与机器学习势|npj Computational Materials，**Article in Press**主文19页＋科学补充28页；[中文笔记](notes/ramic-2026-irma.md) · [主文PDF](pdfs/irma-2026.pdf) · [补充PDF](pdfs/irma-supp-2026.pdf) · [正式来源](https://doi.org/10.1038/s41524-026-02399-x)|声子／热核计算＋同输入代码对照＋真实散射／透射数据。仪器谱分别归一化，部分宽度拟合；石墨低能约−7%、聚乙烯低于5 meV最多+12%保留。尚非最终VOR，未复跑作者程序或实验|

## 版本与去重

IRMA 08-18收到、10-26接受、12-05提前在线；主文与文章页均明确最终版尚会替换。PDF的Published online栏尚空，日期以正式页面及元数据确认，不把接收日、Crossref版本标签或已排版视为最终VOR。主文／补充题名作者对应，DOI、重新计算的规范化题名、来源URL及物理对象与台账去重；未核实同作arXiv别名，不补猜测标识。[来源记录](research/source_metadata.json)、[去重检查](research/dedup_checks.json)。

## 检索与未读候选

- Crossref十主题限定12-05至12-06在线日期、每主题最多40条：**370行／283个不同DOI**；多数为医学“plasma”、材料加工等范围外结果，不因此扩充入库。两组初始429有界恢复，详见[检索范围](research/discovery_sources.json)。
- arXiv十类别当前仍为**12-04公告**，全部new／cross／replacement共 **557行／533个ID**，557条摘要非空、每组数量相符；没有新的公告日。筛选元数据／摘要不代表已读这些全文，检索有界非穷尽。
- 12-04的[GPU三维PIC正式候选](https://doi.org/10.1088/1748-0221/21/12/T12003)此前未读，本轮一次PDF入口返回HTTP200但实际为149,096字节订阅HTML；页面确认11-15接受、12-04发表。HAL精确题名前5条结果数0，有界网页未取得可验证同作作者PDF，加入重试，不写摘要式笔记。见[访问证据](research/fulltext_access.json)、[作者稿搜索](research/gpu_author_search.json)。
- γ剂量率监测随机森林ncag138仅保留元数据候选，未请求PDF／阅读全文；见[未读候选](research/deferred_candidates.json)。原重试84项没有重新探测。

## 阅读与验证边界

- 两科学PDF共 **47页／17,470,344字节**，签名、MIME、SHA-256、pdfinfo／pypdf／PyMuPDF独立页数及逐页文本检查通过；PDF和layout文本依既有约定本地保存、Git忽略。
- 47源页作总览，主文结果／讨论／方法及补充7份Note和图表说明已读；参考文献仅核结构／入口，未逐篇精读。17份原图／表摘录均重开，初始图1／补充表头截边已修正，主表4尾部无关文字清除；[源像素／哈希清单](research/figure_manifest.json)。
- MinerU上次实际失败为11-30 HTTP401/A0211，本轮零请求、未复测；明确采用本地提取与渲染回退。未运行作者DFT、机器学习势、NJOY、IRMA、McStas或实验。
- IRMA的代码比较多用同一声子输入，检验实现；实验比较才检验输入和完整模型。相干单声子“精确”受谐近似／随机粉末前提限制，多声子仍为非相干近似。本文正β为中子能损，ENDF手册符号相反，必须保留转换约定。
- 同一散射表在NCrystal／THERMR的自动网格上仍有最高11.5%点差，密网格会缩小；多物种交叉项分配后负值置零的守恒预算需独立核验。局部高Q百万倍差不是总输运收益。
- GitHub仅核README／main SHA，未审实现；Zenodo概念记录实际指向v2版本23265306，仅API元数据／目录，未取归档。VENUS与原始VISION／ARCS数据存在作者申请边界。[代码记录](research/code_metadata.json)、[数据记录](research/data_metadata.json)。

优先接续固定论文代码／补丁和归档输入，复核热核重建、低能残差、虚模及负值裁剪；不把方法入库升级为激光转换靶、光核产额、核素、临床、防护或临界安全验证。

[运行结果](run_results.json) · [PDF核验](pdf_validation.json) · [下载记录](download_report.json) · [最终检查](research/verification.json) · [索引重建保留记录](research/index_rebuild_preservation.json)
