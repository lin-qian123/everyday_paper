# 2026-12-10 每日论文

新增 **2篇12-09出版社最终VOR全文／中文结构化笔记**，台账 **629→631**；原629个完成对象保持，89项重试文件逐字节不变。本轮优先核诊断与辐射防护相关正式研究，没有新增预印本或整队重试。

|论文|全文与笔记|阅读重点与证据边界|
|---|---|---|
|Klir等：小型DPF的D–D源时空／能谱诊断|[中文笔记](notes/klir-2026-dd-fusion-diagnostics.md) · [本地PDF](pdfs/dpf-2026.pdf) · [正式来源](https://doi.org/10.1088/1361-6587/aec805)|PPCF68 125008，脉冲功率实验；联合中子与伴随质子诊断。高产与均值、58发针孔像／主发次约70%的能谱、不可见角度外推均分开，125 keV是反应运动学推断|
|Özkalaycı：含硼／重填料热中子屏蔽层序|[中文笔记](notes/ozkalayci-2026-layered-thermal-shields.md) · [本地PDF](pdfs/shields-2026.pdf) · [正式来源](https://doi.org/10.3390/polym18243119)|Polymers18 3119，FLUKA模型；固定面密度及硼量，热场前硼后重降低俘获伽马。最佳相对改进不等于最低绝对剂量；薄周期层可增加背向剂量，²⁵²Cf场反转效应小于3%|

## 检索、版本与去重

Crossref十主题限定12-09至12-10在线日期，每主题前40条，共 **400行／313 DOI**；QED先两次429再200，ML一次429后200。官方arXiv十类别最新 **12-09公告**，全部new／cross／replacement共 **645行／612 ID**、645条非空摘要，各组计数一致。初次解析错误地关联前一个h3、分组错位，已改为读取各dl内部h3并重新抓取，最终保存的是修正后分类。

本轮是有界元数据筛选，不是全球穷尽检索，也未阅读全文所有候选。[检索范围](research/discovery_sources.json) · [Crossref](research/crossref_discovery.json) · [arXiv](research/arxiv_discovery.json)。LWFA–Compton环、IFE波长缩放、跨设施智能调束等和三项次要正式候选列入[未读线索](research/deferred_candidates.json)，未请求其PDF，不编造访问失败。

两篇新作品的DOI、规范化题名、来源、作者和物理场景与629旧条目比较；无同作匹配或已验证arXiv别名。旧DPF混合PIC–流体模型为不同作品，旧科学笔记未重审。12-09是两篇最终PDF明确发表日期，接收日期另记。[去重记录](research/dedup_checks.json) · [入库条目](research/selected_articles.json) · [Crossref来源元数据](research/selected_source_metadata.json)。

## 全文、图表与数据状态

- 两PDF合计 **45页／4,335,030字节**，含DPF一页下载封面、文章合计44页；签名、HTTP及文件MIME、SHA-256、pdfinfo／pypdf／PyMuPDF页数与逐页文本通过。[下载报告](download_report.json) · [PDF验证](pdf_validation.json)。PDF／layout文本Git忽略、本地保存。
- 全部45源页已看总览；主文和DPF附录A/B已读，参考文献只核结构／关键入口。保留 **20份源摘录，覆盖15图＋6表**，逐份说明坐标／单位、归一、趋势和限制。初次裁切上缘不全已修正并重开；20份源像素／SHA核对通过。[图表清单](research/figure_manifest.json)。
- 屏蔽常规MDPI页面／PDF403，公开出版社CDN200恢复最终全文，**不新增主文下载重试**。科学补充官方s1入口403，常见CDN候选s001.pdf404（未核实实际锚点），未取得／未读S1–S10或Data S1–S4；用户例程按主文需向作者申请。补充缺口没有冒充已完成复现。
- DPF官方Figshare API200：v1日期10-02、203文件／3,735,948,597字节；只核标题、目录与注册哈希字段，未下载原始数据、验证其内容／MD5或重算实验。没有运行作者FLUKA、SRIM、轨迹程序或实验。[数据／补充访问](research/code_data_access.json)。
- MinerU零请求；历史11-30 HTTP401/A0211来自已有运行记录，本轮未复测，明确本地文本／页面渲染回退。

## 阅读重点与接续

DPF的约4×10⁷是高产单分支产额，活动均值约2×10⁷；总D–D反应数还需两分支相加。约1 mm／3.3 mm源是10%–90%半影等效尺寸；30–50 keV是诊断加权有效反应能，不能当离子温度或分布峰。优先取得同发次数据，闭合角外推、预放电、磁偏转和滤片射程涨落。

屏蔽应首先统一等质量／等厚、R的分母、前／背剂量和源谱。热场最强相对改善的Hf体系并非最低剂量体系；薄周期层的前向收益有背向代价。主文只列的四个MAZ通道数加得R＝0.5744，与完整R＝0.5826差0.0082，需其他项与原始表核对；本轮仅做[公开数字算术检查](research/reported_arithmetic_checks.json)，未声称完整通道闭合或输运复现。优先恢复补充真实锚点、输入／标记例程，再按真实几何／场谱复核。两篇均未新增激光转换靶—光核／核素全链实验或防护验收。

[运行结果](run_results.json) · [最终核验](research/verification.json) · [索引重建保留记录](research/index_rebuild_preservation.json)
