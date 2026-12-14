# 2026-12-15 每日论文

新增 **2篇经验证全文／中文笔记**：1篇12-14最终VOR、1篇12-11提交的官方arXiv v1，台账 **637→639**，原637完成对象保持。ICF PINN正式候选未获有效全文，重试 **91→92**；原91对象保持，未运行整队重试，不写摘要式笔记。

|论文|材料|实际证据和阅读范围|
|---|---|---|
|Pietrzak等：ITER HXRM的机器学习PMT脉冲判别|[中文笔记](notes/pietrzak-2026-hxrm-pulse-discrimination.md) · [最终PDF](pdfs/pmt-2026.pdf) · [出版社](https://doi.org/10.1007/s10894-026-00619-2)|8页、14图、3表、式1；放射源／滤片台架实验，非ITER运行验收。在线12-14、卷年2027分开|
|Ebiwonjumi、Peterson：OpenMC耦合输运的核热／停堆剂量灵敏度|[中文笔记](notes/ebiwonjumi-2026-openmc-coupled-sensitivity.md) · [v1 PDF](pdfs/openmc-2026.pdf) · [arXiv](https://arxiv.org/abs/2612.18431)|26页、5图、5表、式1–25；修改OpenMC的数值方法与直接扰动比较，非本轮新实验。12-11投稿、12-14公告；正式期刊状态未核实|

## 检索与去重

Crossref十主题限定在线日期 **2026-12-14至15**，每主题最多40条，共 **375行／288 DOI**。激光加速、ML、核反应材料各一次429，均在第二次请求恢复200；其他七查询首次200。覆盖激光等离子体、强场QED、HEDP／ICF、PIC／ML、转换靶／伽马、光核中子／核素、辐照诊疗防护、核反应材料及诊断。宽泛查询含同词异义项，本轮为有界相关元数据筛选，**不是全部候选全文审阅或穷尽检索**。

官方arXiv12类已更新到 **12-14公告**：plasm-ph、acc-ph、comp-ph、optics、ins-det、med-ph、nucl-ex、nucl-th、hep-ph、cond-mat.mtrl-sci、cs.LG、app-ph。全部new／cross／replacement **655行／602 ID**，36分组计数与公告一致、655摘要非空。公告日期不等于每篇的提交日，不称这些都是12-15新投稿。

入库前按DOI／arXiv ID、全量新算NFKC规范标题、作者和物理场景核查；既有SiPM伽马谱／双SiPM定位不同于本次光纤PMT标定，OpenMC旧方法参考文献不替代本次耦合输运作品。未核实额外同作别名。仿星器deflation正式候选、Zeltron++、光弹簧等离子体HHG、辛神经网络跟踪与多物种并行算法共5项仅保留未读元数据，无PDF请求。

[范围及请求状态](research/discovery_sources.json) · [Crossref](research/crossref_discovery.json) · [arXiv](research/arxiv_discovery.json) · [去重](research/dedup_checks.json) · [未读候选](research/deferred_candidates.json)。

## 全文验证与访问缺口

两份PDF共 **34页／2,025,117字节**，官方响应application/pdf、%PDF签名、SHA-256、file、pdfinfo／pypdf／PyMuPDF页数及逐页非空文本一致。34页原页总览、12张保留源页及2张额外公式原页均查看；12张源页像素与SHA核对。保留源页未加标注，不重画作者数据；PDF／layout文本按既有Git规则本地保留。[PDF验证](pdf_validation.json) · [下载响应](download_report.json) · [源页清单](research/figure_manifest.json)。两篇参考文献仅核结构及关键入口，未逐篇全文阅读。

ICF PE-AUAW-PINN **10.1063/5.0348697**：Crossref在线日12-14、Physics of Plasmas33(12)123903，出版社最终VOR／历史未独立核实。官方HTML **403／text/html／5372字节**，PDF **403／text/html／5325字节**，均无有效PDF，页面提示启用JavaScript／cookies。HAL精确题名top5为0；有界精确题名／DOI搜索未得验证同作全文。只记录访问挑战，**不诊断为订阅或付费墙**。[官方响应](research/pinn_access.json) · [HAL](research/pinn_alternate_access.json) · [Crossref元数据](research/5.0348697_crossref.json) · [重试字段及命令检查](research/retry_record_validation.json)。

MinerU本轮零请求；历史11-30认证401/A0211未复测，沿用本地提取／原页查看。没有取得作者代码／输入／原始数据，没有复跑训练、输运、活化或实验。OpenMC参考文献中的开发分支仅识别链接，未访问／固定commit。

## 本轮值得关注的边界

PMT方法在ND15下能识别宽峰，但Co／Cs分辨率152.42%／155.96%；峰位比误差小于6%不能当单光子能量精度或分类准确率。滤片0.2%透过率仍比设计光链高2–4倍；有源／无源采集标签、人工Gaussian窗及缺独立真值需进一步验证。Data Availability与主文数据分析叙述冲突保留。

OpenMC方法未处理光核反应；FNS／FNG主要是数值导数比较，非完整C/E实验验收。FNG零冷却表V光子分项、总和、密度比较分别差20.16%、15.56%、9.52%；独立误差近似仅作诊断，不替代原始协方差。式8／9归一化与式12／13符号需作者澄清，不推断源码错误。[可复算静态核算](research/static_arithmetic.json) · [核算脚本](research/check_printed_tables.py)。两篇均未新增激光转换靶—光核中子／核素完整实验链、临床或防护验收。

[本轮入库对象](research/selected_articles.json) · [运行记录](run_results.json) · [索引生成保留记录](research/index_rebuild_preservation.json) · [最终验证](research/verification.json)
