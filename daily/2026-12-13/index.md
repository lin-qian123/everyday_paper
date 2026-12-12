# 2026-12-13 每日论文

新增 **2篇正式来源全文／中文笔记**，台账 **634→636**，原634对象保持。钛混合X箍缩诊断为12-12最终VOR；electrum压缩光栅为12-06出版社Article in Press，属于补入近期论文，尚非最终VOR。90项重试文件保持，无整队探测、无新增预印本或摘要式笔记。

|论文|材料|实际证据与阅读范围|
|---|---|---|
|Tilikin等：钛混合X箍缩的时分辨K谱|[中文笔记](notes/tilikin-2026-xpinch-spectroscopy.md) · [最终PDF](pdfs/xpinch-2026.pdf) · [出版社](https://doi.org/10.1134/S1063780X26602440)|10页、13图／2表；脉冲功率实验＋PrismSPECT反演。单个代表发次，无统计分析或多参数唯一性保证；密度／半径非独立直接测量|
|Han等：金银electrum压缩光栅|[中文笔记](notes/han-2026-electrum-gratings.md) · [提前在线PDF](pdfs/electrum-2026.pdf) · [科学补充](pdfs/electrum-2026-supplement.pdf) · [源表](research/electrum-source-data.xlsx) · [出版社](https://doi.org/10.1038/s41467-026-80537-1)|10页主文＋10页科学补充，5主图／7补图；小样品光学／单发损伤实验＋RCWA设计＋大尺寸照片。28页签源表仅查容器／结构／表头及选定标签，未完整重算|

## 检索与去重

Crossref十主题限定在线日期 **2026-12-12至13**，每主题最多40条，共 **358行／242 DOI**。初次select误含API不支持的subtype字段，返回400，诊断后删除并重新查询；修正后的十查询全部200，其中四次429在三次以内恢复。保留[初次失败记录](research/crossref_initial_failed_requests.json)与[有效检索结果](research/crossref_discovery.json)，失败请求不计候选覆盖。

官方arXiv本轮仍为 **12-11公告**。查询12类：plasm-ph、acc-ph、comp-ph、optics、ins-det、med-ph、nucl-ex、nucl-th、hep-ph、cond-mat.mtrl-sci、cs.LG、app-ph；覆盖全部new／cross／replacement **654行／602 ID**，654摘要非空，35分组条数均与公告一致。相比此前十类增加光学／材料覆盖，保留ML／应用物理；公告未更新，不称12-13新投稿。

本轮是有界元数据检索及选定相关方向筛选，**不是全部候选全文审阅或穷尽检索**。光栅通过出版社主题页／精确题名检索补入，发布日期在两日Crossref窗之外。[检索范围](research/discovery_sources.json) · [arXiv记录](research/arxiv_discovery.json) · [未读线索](research/deferred_candidates.json)。EAST合成诊断、非平衡量子等离子体、束线AI／伴随方法及HL-3等仅为元数据线索，未请求PDF，不虚构下载失败。

两篇按DOI、规范化标题、作者与物理场景去重，未核实同作arXiv别名；光栅旧论文／专利和X箍缩所引旧研究不重复算作本轮工作。[新增条目](research/selected_articles.json) · [Crossref元数据](research/selected_source_crossref.json) · [去重](research/dedup_checks.json)。

## 全文与文件核验

- 三PDF合计 **30页／14,768,809字节**，完成MIME、签名、SHA-256、pdfinfo／pypdf／PyMuPDF页数与逐页非空文本检查。读完两主文及光栅科学补充；参考文献仅核结构和关键入口，未读透明同行评审文件。PDF和layout文本按既有规则忽略、本地保留。[下载报告](download_report.json) · [验证记录](pdf_validation.json)。
- 30页原页总览与8份保留原图／表区域均查看。光栅图1／3／5初裁下缘不全，修正后重新打开核对；保存源区域、尺度及哈希，不重绘数据。[来源清单](research/figure_manifest.json)。
- 源XLSX共28个工作表，ZIP CRC、结构与表头通过，若干标签与论文对照；这不等于全部数据复算或原始逐发数据审核。[工作表清单](research/electrum_workbook_inventory.json)。
- X箍缩官方网页／最终PDF均200且为公开全文，无新增失败；[访问证据](research/xpinch_fulltext_access.json)。MinerU本轮零请求，历史11-30 HTTP401/A0211未复测，沿用本地回退。未运行作者RCWA、TTM、PrismSPECT或实验，未取得作者代码。

## 需要关注的边界

X箍缩的10ps仪器分辨、24ps最窄平均条带及M=800有效谱展宽分开；表2的N_i不是电子密度，R为球半径，温度／密度／尺寸依赖模型和先验。图8–9第三组357ps与表2的573ps不一致，未用原始谱像裁决。没有绝对辐射能测量。

光栅阈值0.86相对0.47J/cm²约1.83倍，限15fs、1-on-1、小样品、空气测试；2m指1620×1070mm样件对角线，未作全口径或EW整机验收。明确日期2022-08至2024-10约26个月，与“三年”叙述不闭合。保留双温方程(2)印刷耦合项、相位百分数／rad、部分图号及源表成分标签疑点，不静默修正作者结果。两篇均未新增伽马／光核、中子／核素、剂量或防护验收。

[运行记录](run_results.json) · [最终验证](research/verification.json) · [索引重建保留记录](research/index_rebuild_preservation.json)
