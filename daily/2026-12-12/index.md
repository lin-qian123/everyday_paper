# 2026-12-12 每日论文

新增 **1篇12-11出版社最终版研究全文／中文笔记**，台账 **633→634**。另原位更新1篇旧作的正式版信息，保存1份勘误提示；均不重复增加研究篇数。天然碳散射论文全文受订阅限制，重试 **89→90**，原89个重试对象保持，未做整队重试。

|对象|材料|本轮实际范围|
|---|---|---|
|Xu等：高Z涂层抑制宽带激光SRSS|[中文笔记](notes/xu-2026-broadband-srss-coating.md) · [最终PDF](pdfs/raman-2026.pdf) · [出版社](https://doi.org/10.1017/hpl.2026.10199)|新增研究。10页主文／9图全部阅读；平面靶实验＋FLASH背景＋增益模型。200nm金层约80%减弱限105°方向信号；300–400nm仅模型建议|
|Li等：旋转p–¹¹B多流体平衡|[原位更新笔记](../2026-07-18/notes/Xingyu%20Li%20et%20al.%20-%202026%20-%20Rotating%20p-11B%20bremsstrahlung%20losses.md) · [最终PDF](pdfs/pb-2026.pdf) · [正式来源](https://doi.org/10.1088/1741-4326/aec577)|同一作品。21页PDF格式核验；只看下载封面／论文首页核身份、日期与版本，旧科学笔记仍基于7月作者稿，未重审最终科学内容|
|Zhu等：TNSA图8坐标勘误|[纠正提示](notes/zhu-2026-tnsa-erratum.md) · [1页PDF](pdfs/erratum-2026.pdf) · [正式来源](https://doi.org/10.1017/hpl.2026.10235)|全部阅读勘误：主图横轴MeV应为ns，纵轴MeV保持。原论文10188未读，勘误不计作新增研究|

## 检索与去重

Crossref十主题限定在线日期2026-12-11至12，共 **363行／311 DOI**；photonuclear主题仅返回3行，其余40行。QED与ML各一次429后在有界重试中恢复。官方arXiv十类别 **12-11公告**，全部new／cross／replacement共 **571行／539 ID**，571条摘要非空，29个分组条数与公告一致。

这是有界元数据检索与相关方向筛选，**不是逐篇全文审阅全部候选或全球穷尽检索**。EAST谱重建、非平衡量子等离子体、Maxwell–Wigner、AI束线设计／伴随方法，以及RIF中子、超快成像、SPARC丢失alpha等仅保留[未读线索](research/deferred_candidates.json)，未请求其PDF，不虚构失败。[检索范围](research/discovery_sources.json) · [Crossref记录](research/crossref_discovery.json) · [arXiv记录](research/arxiv_discovery.json)。

SRSS论文按DOI／规范化标题／作者与物理场景去重，未识别同作预印本。旋转p–¹¹B的7月作品2607.14496与aec577正式版是同作，保留arXiv DOI别名、旧PDF与原笔记来源关系，只更新一个台账对象；其余632个旧完成对象不变。TNSA原作未在当前台账识别到，不假装已完成其全文阅读。[去重](research/dedup_checks.json) · [新增条目](research/selected_articles.json) · [旧作版本更新](research/version_updates.json)。

## 全文验证、受限候选与阅读边界

- 三份有效PDF合计 **32页／7,023,042字节**：新SRSS 10页、p–¹¹B 21页含1封面、勘误1页。均校验MIME／签名、SHA-256、pdfinfo／pypdf／PyMuPDF页数及逐页非空文本。**科学阅读范围为SRSS主文与勘误11页；p–¹¹B只作身份检查。**[下载报告](download_report.json) · [PDF验证](pdf_validation.json)。PDF及layout文本按既有规则忽略、本地保留。
- 查看SRSS全部10页总览、勘误1页及p–¹¹B封面／首页，共13个源页；保留9幅SRSS原图和1幅勘误图，逐幅查看。初次图9上缘与勘误图注裁切不全，修正后重开检查。[来源清单](research/figure_manifest.json)。
- 天然碳CoGNAC正式文献 **10.1140/epja/s10050-026-01985-3**，出版社12-11、EPJA62:238。PDF请求HTTP200却重定向订阅预览HTML、407581字节，无PDF签名；HAL题名短语前5结果0；OSTI关键词请求返回3项无关记录，有界题名／DOI网络检索未取得验证同作全文。旧MSU博士论文是相关工作，未作为这篇论文全文替代、也未下载。新增精确重试，不写摘要式研究笔记。[访问记录](research/fulltext_access.json) · [HAL记录](research/carbon_author_search.json) · [OSTI记录](research/carbon_osti_search.json)。
- MinerU本轮零请求；11月30日401/A0211为历史认证失败，未复测，沿用本地回退。未取得作者输入、代码或原始数据，没有运行FLASH、VEQ-MF、散射模型或实验；论文所引数据资源不等于本轮已下载／审计。

## 需要关注的物理边界

SRSS约80%下降来自采样角的散射率；高Z既能压低等离子体波增长，也能增加散射光再吸收。靶后电子谱受靶材输运和接受度影响，TPD没有专门诊断，不能据此宣布燃料预热同幅降低。实际只测200nm，300–400nm是有限模型建议；图7时变增益和图9代表参数线谱增益不能合成全过程低于阈值的结论。更厚金层的辐射损失、X射线预热与真实压缩收益仍需闭环。

p–¹¹B的2027卷期与2026在线日期分开；旧笔记数字未经过最终版比对。TNSA勘误仅确认时间／能量坐标的纠正，不替代原文模型定义和实验数据复核。

[运行结果](run_results.json) · [最终核验](research/verification.json) · [重建保留记录](research/index_rebuild_preservation.json)
