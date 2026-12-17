# 2026-12-18 每日论文维护

新增 **1篇全文／中文笔记**，台账 **643→644**；另有 **1篇已有作品更新至12-17最终VOR并重写原笔记**，不重复计数，原642个其余完成对象不变。新增3条全文重试，**93→96**，原93个重试对象不变；无整队重试。

| 工作 | 所读版本／日期 | 全文与笔记 |
|---|---|---|
| 新增：共振激发结构等离子体波 | arXiv2612.26872v1，12-16 16:12:30 UTC提交、12-17公告；期刊未核实 | [7页官方PDF](pdfs/resonant_pdf.pdf) · [中文笔记](notes/palastro-2026-resonant-structured-plasma.md)；4图、式1–12、附录A1–A3 |
| 原位更新：质子驱动非线性一维尾波基准 | Plasma9(4),59，12-17最终VOR、12-14接收；原2607.06458，7月已入库 | [14页最终PDF](pdfs/mdpi_cdn.pdf) · [重写后的原笔记](../2026-07-09/notes/D.%20Tsiklauri%20-%202026%20-%20Exact%201D%20Nonlinear%20Solutions%20for%20Proton-Driven%20Plasma%20Wakefields.md)；1图、3表、式1–23 |

两PDF合计21页、2,454,191字节，已验证HTTP/MIME/签名、file、SHA256、pdfinfo、pypdf和PyMuPDF独立页数、逐页非空文字及内容身份。21页总览与12份保留原页已查看，源图像像素与SHA再核。[PDF验证](pdf_validation.json) · [原页清单](research/figure_manifest.json)。新预印本pdftotext报告字体类型/内嵌字体不一致警告，正文与关键公式可读，原件未修改。PDF和布局文本按项目规则Git忽略、本地保存，笔记、原页和元数据随Git保存。

## 检索与去重范围

Crossref十主题、在线日期12-17至12-18、每主题前40条，共400行／331 DOI；机器学习及诊疗查询各一次429、第二次200。arXiv十二分类12-17公告共759行／695 ID、34组，new／cross／replacement计数核对；两个分类无replacement组，不硬算36组。初次摘要选择器未命中，改为官方页面p.mathjax后有界重取，最终759行摘要均非空。[检索汇总](research/discovery_sources.json) · [Crossref](research/crossref_discovery.json) · [arXiv](research/arxiv_discovery.json)。

这是有界元数据筛选，不是全球穷尽检索或全部候选全文阅读。七条[延后线索](research/deferred_candidates.json)只保留元数据，未请求全文。MDPI文章依据同一独作者、题名主体、原预印本版本和相同物理情景关联，旧作者PDF保留；未把会议摘要、相近结构光论文或Andreev既有其他论文当同作全文。[去重记录](research/dedup_checks.json) · [原位版本更新](research/version_update.json) · [新增条目](research/selected_articles.json)。

## 正式来源全文受阻：3条新重试

- **结构相对论靶超短脉冲**：[10.3103/S1068335626602098](https://doi.org/10.3103/S1068335626602098)。出版社明确12-17最终VOR、08-13接收；PDF入口200重定向280,563字节订阅HTML，无PDF签名。HAL精确标题top5为0；有界标题/作者检索无可验证同作全文。不同年份相近标题不能替代。[访问证据](research/structured_pdf_access.json)。
- **共振空泡高电荷电子加速**：[10.1103/d59x-hh2v](https://doi.org/10.1103/d59x-hh2v)。Crossref的12-17在线日期与接收日期相同、许可版本为AM，正式发表未核实；abstract／PDF／accepted均403 HTML，官方harvest404 JSON“article not found”。HAL精确标题top5为0，有界标题/作者搜索无验证全文。仅记接收状态，发表日期留空。[Crossref原始记录](research/bubble_crossref.json) · [harvest](research/bubble_harvest_access.json)。
- **PETAL靶面拍瓦性能**：[10.1364/OE.619785](https://doi.org/10.1364/OE.619785)。[官方待刊目录](https://opg.optica.org/oe/upcomingissue.cfm?ibsearch=false&sort=published)检索结果列12-17发表、50006–50023页；本地HTML和目录200均为Radware验证码页，PDF202、553字节HTML，无PDF。HAL精确题名top5为0，有界检索未找到验证同作全文。[PDF访问](research/petal_pdf_access.json) · [HTML访问](research/petal_page_access.json)。

三条均未写摘要式科学笔记、不计完成。[新重试记录](research/new_retry.json) · [下载命令构造验证](research/retry_command_validation.json)，命令仅构造、未执行整队。MDPI站点HTML/PDF403，但出版社公开CDN恢复有效最终版，因此不另入重试。

## 科学证据与接续

新结构波论文是解析、三维线性流体和二维PIC，无新实验。约45%是指定工况的流体静电波能量比例；LW角动量2.3与近似式2.7差约15%。印刷PIC步长ω0Δt=0.19、Δx/λ0=0.011给cΔt/Δx≈2.75；若按标准二维显式Yee且无子循环，会超过CFL，应先取得实际输入/求解器定义，不能凭此断言代码运行错误。幅度上限、三维动理学及电子束收益仍待验证。

质子尾波最终版已改为固定刚性驱动、宽束一维冷流体基准；旧笔记“复现AWAKE±0.75 GV/m实验包络”表述撤回。100周期含99非零束，1.042 GV/m峰值、0.6324 GV/m残余场是模型值；束后不变量不能预测未知束列相位历史，表3仅9个代表单元，不是99项全数据。作者10^(−11)场差与机器精度守恒未在本地复跑；印刷数值算术一致性不能代替它们。

MinerU本轮零请求，历史11-30认证401/A0211未复测，本地提取及原页补核。未取得或运行作者代码、归档、输入、原始数据或实验。未新增转换靶—伽马—光核中子／核素实测链、诊疗或防护验收。[静态算术](research/static_arithmetic.json) · [核算脚本](research/check_printed_values.py)。

[运行记录](run_results.json) · [索引保留](research/index_rebuild_preservation.json) · [最终验证](research/verification.json)
