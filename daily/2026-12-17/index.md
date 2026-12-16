# 2026-12-17 每日论文维护

新增 **2篇全文／中文笔记**，完成台账 **641→643**：1篇12-14正式VOR补漏、1篇12-14提交／12-16公告的实验预印本；原641个完成对象保持不变。新增1条正式论文全文重试，队列 **92→93**，原92个对象不变，无整队探测。

| 新增作品 | 版本／日期 | 全文阅读与验证 |
|---|---|---|
| [专家偏好学习驱动LWFA优化](notes/eberle-2026-user-aligned-lwfa.md) | Nature Machine Intelligence，12-14最终VOR，10-08接收 | [22页官方PDF](pdfs/nmi_pdf.pdf)：12页文章／参考文献、2页扩展图表、8页附带Reporting Summary；4主图、1扩展图、1扩展表及式1–14；8份原页 |
| [时间不对称脉形增强TNSA质子加速](notes/glenn-2026-temporal-asymmetry-tnsa.md) | arXiv2612.23421v1，12-14 22:57:34 UTC提交、12-16公告；期刊未核实 | [7页官方PDF](pdfs/temporal_pdf.pdf)，含A–C附录、4图及式1–7；4份原页 |

两PDF共29页、12,293,962字节，已核MIME、签名、SHA256、file、pdfinfo、pypdf与PyMuPDF页数和逐页文字量，29页总览与12份保留原页均已查看。NMI的15–22页无文字层但有Reporting Summary图像，已逐页视觉补核；第14页矢量表格与第1页日期亦以渲染为准，**不声称29页文字层均非空**。[PDF验证](pdf_validation.json) · [原页清单](research/figure_manifest.json)。PDF与布局文本按项目规则Git忽略、本地保留；笔记、原页及核查记录随Git保存。

## 检索与去重范围

Crossref十主题，在线日期12-16至12-17，每主题前40条，400行／327 DOI；PIC与转换靶查询各一次429、第二次200。官方arXiv十二分类12-16公告，new／cross／replacement共697行／650 ID、36组，697行摘要非空且公告分组计数一致。检索是有界主题元数据筛选，不是全球穷尽检索，也不代表所有候选均经全文评审。NMI来自窗口外正式论文补漏。[检索汇总](research/discovery_sources.json) · [Crossref](research/crossref_discovery.json) · [arXiv](research/arxiv_discovery.json)。

新DOI／arXiv ID与新鲜NFKC题名均核对台账，另查相近标题与同作者既有作品；未核实额外同作预印本别名。Glenn参与的旧重水中子源与本次轻水TNSA脉形实验不同，不合并；背景引用不当同作别名。7条[延后候选](research/deferred_candidates.json)仅元数据、未请求PDF，保留加热／动理学／PIC／PINN／材料与PW波前线索，不做摘要式入库。[去重记录](research/dedup_checks.json) · [新增对象](research/selected_articles.json)。

## 正式全文受阻

**Bessel–Gaussian双级LWFA机器学习优化**，[10.1140/epjp/s13360-026-08589-2](https://doi.org/10.1140/epjp/s13360-026-08589-2)，出版社明确11-17接收、12-16最终VOR。官方PDF入口HTTP200重定向至373,429字节订阅HTML，无PDF签名；页面明确是subscription preview，不能把200当下载成功。HAL精确题名top5为0，有界精确题名检索未找到可验证同作作者全文。新增重试1条，不写科学笔记，不计入完成台账。[访问证据](research/bessel_pdf_access.json) · [HAL](research/bessel_hal_search.json) · [重试记录](research/new_retry.json)。

## 科学证据与接续

偏好优化是600 mJ／22 fs装置上的60发LWFA真实闭环，但FEL未运行；AUC0.831来自10谱45个共享谱比较、无置信区间或多campaign验证，不能称FEL增益已实现或广泛显著胜出。全预训练谱不可公开，公开归档仅由原文识别、未下载／运行；概率链接、标签方向、跨谱协方差与“方差自动抑制reward hacking”的适用条件需要代码／原始数据核实。

TNSA实验每设置600发，最优3.3±0.2 MeV、约32%提升；PIC3.9 MeV、39%属于模拟。实验／PIC／解析最佳色散约15／20／25×10³ fs³，各自归一化曲线不代表绝对能量一致；一维Lagrangian绝对能量约高3倍。图3的400 fs与最终主峰后800 fs取谱口径分开，阈值／标准误／标准差、谱仪小立体角与全束效率分开。

MinerU本轮零请求，历史11-30认证401/A0211未复测，本地提取及视觉补核。未取得或运行作者代码、权重、原始谱、PIC／一维模型或实验。未新增转换靶—光核中子／核素完整实测链、临床或防护验收。

[静态印刷数字核算](research/static_arithmetic.json) · [核算脚本](research/check_printed_values.py) · [运行记录](run_results.json) · [索引保留记录](research/index_rebuild_preservation.json) · [最终验证](research/verification.json)
