# 2026-12-11 每日论文

新增 **2篇12月10日出版社最终VOR全文／中文结构化笔记**，台账 **631→633**；原631个完成对象及89项重试文件保持。本轮重点为激光离子源靶设计、电子源束流品质和机器学习优化，没有新增预印本或整队重试。

|论文|全文与中文笔记|阅读重点与证据边界|
|---|---|---|
|Chintalwad、Stark：微通道靶电流维持的结构化鞘场|[中文笔记](notes/chintalwad-2026-microchannel-protons.md) · [本地PDF](pdfs/proton-2026.pdf) · [正式来源](https://doi.org/10.1017/hpl.2026.10217)|HPL14 e113，二维EPOCH；22→57 MeV为模拟截止能量比。电子回流补鞘，磁场不直接给质子做功；J/m总粒子能和近截止角宽不等于质子效率／全束发散|
|Vainala、Apsimon：局域自截断电离注入LWFA多目标优化|[中文笔记](notes/vainala-2026-lwfa-pareto.md) · [本地PDF](pdfs/pareto-2026.pdf) · [正式来源](https://doi.org/10.1088/1361-6587/aec7fe)|PPCF68 125011，准三维FBPIC＋GP／MOBO；67.2 pC、239.1 MeV、0.7%是加权MAD口径。106/360束团筛选、有限样本前沿与代理1000点抖动均有边界，表／正文不一致明确保留|

## 检索、版本与去重

Crossref十主题限定12-10至12-11在线日期，每主题前40条，共 **400行／304 DOI**；laser-plasma及ML各两次429、target-diagnostics一次429后恢复。官方arXiv十类别最新 **12-10公告**，全部new／cross／replacement共 **590行／561 ID**，590条非空摘要，各组数与公告一致。

这是有界元数据检索，重点检查相关分类、标题和所选摘要，**不是所有590条的人工全文阅读或全球穷尽检索**。单粒子工程通道、EAST光学边界、核靶薄膜、Back-n谱数据及三项预印本保留为[未读线索](research/deferred_candidates.json)，没有请求其PDF，也没有虚构下载失败。[检索范围](research/discovery_sources.json) · [Crossref原始元数据](research/crossref_discovery.json) · [arXiv分类记录](research/arxiv_discovery.json)。

两篇与631旧作品按DOI、规范化标题、URL、作者和物理场景去重，没有识别同作；没有核实同作arXiv别名。已有微通道电子／X射线控制和LWFA贝叶斯调束论文是不同工作，旧科学笔记未重新验收。HPL9月30日接收与12月10日在线分开；IOP搜索引擎仍显示11月30日AM历史快照，实际当前页面和最终PDF明确12月10日正式发表。[去重记录](research/dedup_checks.json) · [入库条目](research/selected_articles.json) · [来源元数据](research/selected_source_metadata.json)。

## 全文、图表与复现状态

- 两出版社PDF合计 **34页／11,943,930字节**＝微通道13页＋LWFA21页（含1下载封面）；MIME、签名、SHA-256、pdfinfo／pypdf／PyMuPDF页数及逐页文本全部核对。[下载报告](download_report.json) · [PDF验证](pdf_validation.json)。PDF及layout文本按现有规则Git忽略、本地保留。
- 全34源页已看总览；主文全部阅读，参考文献核结构与相关入口。保留并逐一说明 **18图＋3表，21份原页摘录**；初次图9图注下缘裁切不全和表1无关正文已修正、重开核验，源像素／哈希匹配。[图表清单](research/figure_manifest.json)。未发现微通道文章专属科学补充下载链接，不等于证明其不存在。
- LWFA数据声明的stii-mobo仓库API200、默认main；commit接口429，没有取得固定SHA、README、源码、数据目录或原始HDF5。先前脚本因无sha报错的HTTP状态未保存，不编造状态码；有界后续检查记录实际429并停止请求。[代码／数据访问记录](research/code_data_access.json)。没有运行作者EPOCH、FBPIC、GP或实验。
- MinerU本轮零请求；11月30日HTTP401/A0211是历史记录，未复测。本轮用本地文本提取与原页渲染回退；`paper`入口缺少paper_cli模块，改用项目原生流程，没有安装／修复内部环境。

## 需要优先关注的科学缺口

微通道第3.3节称平均场>2×10¹² V/m维持约300 fs，而图5(b)约200 fs后明显低于阈值；只作目视比较，没有精确数字化交点。保留强尾场的定性结论，阈值寿命待原始曲线澄清。57 MeV、约2.6倍及近截止<1°均限二维、理想对准和高对比度模型，不能直接变成实验或核反应／诊疗性能。

LWFA只在三个输入界限、实际360次评价与106个合格束团内构建前沿，不能证明绝对物理极限。表1为414.5 pC／1.77 mm·mrad／5.6%的相应基准，正文另有360／1.3或1.5／2%—4%等叙述。表2是GP分位区间，167号基准414.5 pC甚至高于代理95%界363.94 pC；需要统一核心／全束筛选、核代理残差、输入抖动含义和边界外处理。没有用较漂亮数字替换原表，也没有判定原数据一定错误。[公开数字算术检查](research/reported_arithmetic_checks.json)只重算打印值，未重现物理计算。

两篇均属上游粒子源模型；本轮没有新入库转换靶—光核／核素全链实验、临床或防护验收。接续细节写入各笔记与根TODO。

[运行结果](run_results.json) · [最终核验](research/verification.json) · [重建保留记录](research/index_rebuild_preservation.json)
