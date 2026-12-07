# 2026-12-08 每日论文

新增 **1篇12-07正式VOR全文／中文笔记**，台账 **626→627**；原626个完成对象保持。新增3项精确全文重试，队列 **85→88**，原85对象不变；没有摘要式入库或整队探测。

|论文|版本与入口|证据及主要限制|
|---|---|---|
|Dasbach等：SOLPS-NN二维刮削层代理|[中文笔记](notes/dasbach-2026-solps-nn.md) · [本地PDF](pdfs/solps-2026.pdf) · [正式来源](https://doi.org/10.1088/1741-4326/aec614)|12-07在线最终VOR，Nucl. Fusion 67 **(2027)** 026035；模拟数据库、附加模拟与既有实验拟合趋势比较。固定缩放JET几何／流体中性模型，外靶温度中位相对误差12%、90分位约99%；梯度热流可放大误差，1000步热启动尾部更重|

## 检索、版本与去重

Crossref十主题限定 **12-07至12-08在线日期**、每主题最多40条，共 **400行／287个不同DOI**；HEDP初始两次429后恢复，PIC前三次429后通过一次后续顺序重试恢复，所有查询最终200。正式论文优先，本轮已有可读正式论文，未补入新预印本。此为有界主题检索，不声称全球穷尽。见[范围与状态](research/discovery_sources.json)、[原始元数据](research/crossref_discovery.json)。

官方arXiv十类别为 **12-07公告**，包含全部new／cross／replacement，共 **551行／523个ID**；551条摘要非空，每个封闭dl的分组数均与公告一致。公告元数据筛选不等于551篇全文阅读；[未读候选](research/deferred_candidates.json)保留库仑弛豫、Proto-MPEX、Polaris诊断等线索，不生成全文笔记。

SOLPS-NN对应04-21的arXiv:2604.19223v1；题名、作者与研究内容一致，作为正式作品别名，只核作者页元数据、未重复获取旧PDF。首次正式在线2026与卷期2027分开，不能按卷期年份漏掉本轮增量。DOI／arXiv／来源URL／重新计算的NFKC标题及物理对象去重通过。见[去重记录](research/dedup_checks.json)、[入库记录](research/selected_articles.json)、[正式元数据](research/selected_source_metadata.json)。

## PDF、中文笔记与图表

- 出版社PDF **31页／6,890,210字节**，含1页下载封面＋30页文章；HTTP MIME、文件MIME、签名、SHA-256、pdfinfo／pypdf／PyMuPDF独立页数及逐页非空文本通过。[下载报告](download_report.json)、[PDF验证](pdf_validation.json)。PDF与layout文本按既有规则仅本地保存、Git忽略。
- 笔记按摘要、正文1–8节和附录A–C展开；参考文献只核结构与关键入口，未逐篇精读引文。24图10表的 **34份源摘录**就近说明坐标、单位、统计／归一化与限制；全部源页及最终摘录总览已查看，修正初始B6/B7/B9/C10四处上缘。[图表清单](research/figure_manifest.json)保留页码、裁剪坐标和SHA；最终像素／SHA复核见[检查记录](research/verification.json)。
- MinerU本轮零请求；上次实际失败为11-30 HTTP401/A0211，未重新测试认证。明确使用本地layout提取和页面渲染回退，未运行作者网络／SOLPS／扫描或实验。
- GitHub README、仓库元数据与Zenodo19237127 API均可达；后者列03-26训练数据v1的 **17,554,150,086字节dataset.zip**。仅核目录／说明，未下载ZIP、权重或源码树，未固定与正式论文对应的提交；ITER数据受批准限制，不在普通归档内。[代码／数据来源核对](research/code_data_metadata.json)。

## 全文受限候选

|候选|本次实际结果|处理|
|---|---|---|
|[WDM非微扰离子阻止本领／PINN](https://doi.org/10.1088/1361-6587/aec0cc)|官方PDF HTTP200却为订阅HTML218,300字节，无PDF签名；正式页面标12-07发表|新增重试；HAL精确标题前5项numFound0，有界网页检索未核实同作作者PDF|
|[²³Na高分辨弹性散射](https://doi.org/10.1140/epja/s10050-026-01988-0)|文章／PDF直接返回HTTP200 Client Challenge HTML3038字节；网页工具也未取到PDF。出版社索引页标OA及12-07 VOR，但未取得全文|新增重试；HAL0，有界题名搜索无已验证作者稿；不处理验证挑战|
|[天然碳4.44 MeV γ产生截面](https://doi.org/10.1088/1674-1137/aecaab)|官方PDF HTTP200却为订阅HTML79,075字节；IOP明确为12-07在线**接收稿**，未核实最终VOR；CPC合作站DOI路径为HTTP200错误404 HTML1566字节|新增重试；HAL0，有界题名搜索未核实作者PDF|

精确HTTP／MIME／字节数与作者稿检索见[首次访问](research/fulltext_access.json)、[补充访问](research/additional_access.json)；三者均无科学笔记，不计入627完成条目。没有重试原85项。

## 阅读重点与后续

SOLPS-NN最值得关注的是基础物理模型误差与代理误差的区分、温度梯度到热流的放大、median与tail相反的变化，以及几何／中性模型／杂质同时变化时对迁移解释的限制。ITER仅16个留出测试算例，未观察到迁移收益不能推广为普遍结论。接续先固定模型／预处理与数据版本，再做独立几何、守恒、QoI尾部、失败域及真实热启动成本验证；没有新增激光束流—转换靶—光核／中子／核素完整实验链或临床／防护验收。

[运行结果](run_results.json) · [最终检查](research/verification.json) · [索引重建保留记录](research/index_rebuild_preservation.json)
