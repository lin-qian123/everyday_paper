# 2026-12-09 每日论文

新增 **2篇12-08出版社最终VOR全文／中文笔记**，台账 **627→629**；原627个完成对象保持。新增1项betatron全文重试，队列 **88→89**，原88项保持；没有摘要式入库或整队探测。

|论文|来源与笔记|核心证据与阅读重点|
|---|---|---|
|Luís、Quercia：DEMO磁传感器辐射环境|[中文笔记](notes/luis-2026-demo-magnetic-sensors.md) · [本地PDF](pdfs/sensors-2026.pdf) · [正式来源](https://doi.org/10.1088/1741-4326/aeba9a)|12-08在线VOR，Nucl. Fusion 67 **(2027)** 026026；异质包层MCNP设计计算。18倍是参考同区中子比，偏滤器热负荷近似相同；9 cm包络＝约7 cm开槽，不是器件寿命验收|
|Ross等：神经网络虚拟电路／形状响应|[中文笔记](notes/ross-2026-neural-virtual-circuits.md) · [本地PDF](pdfs/circuits-2026.pdf) · [正式来源](https://doi.org/10.1088/1361-6587/aec7fc)|12-08最终VOR，PPCF68 125006；5000个早链分流态、5 mm请求的静态GS响应。典型对角误差1.6%与Rstrike均值偏差43.3%并存；FD均值偏差48.4%，约15%的分位宽度不能当全部误差上限|

## 检索、版本与去重

Crossref十主题限定 **12-08至12-09在线日期**、每主题最多40条，返回 **400行／318个不同DOI**；QED与核材料各一次429后恢复200。官方arXiv十类别最新为 **12-08公告**，全部new／cross／replacement共 **1262行／1209个ID**、1262条非空摘要，各dl分组计数一致。初始摘要选择器未匹配页面，已改用实际p.mathjax并重新抓取核对；保存的是修正后证据。

这属于有界主题与元数据检索，不是全球穷尽检索或全部候选全文阅读。[范围与状态](research/discovery_sources.json) · [Crossref原始元数据](research/crossref_discovery.json) · [arXiv公告元数据](research/arxiv_discovery.json)。已有可读正式论文，本轮不新增预印本；泡沫TNSA、Landau守恒随机粒子法、Vlasov神经闭合、BOUT++-K等只保留[未读线索](research/deferred_candidates.json)。

神经VC对应arXiv:2605.14939（05-14首投、11-02作者v3），同作仅作别名，未下载重读旧作者PDF。与已入库2608.26216系统集成、2608.28468实机演示为不同伴随作品；旧对象不变，也没有再次计数其科学结果。DEMO卷期2027与首次在线2026分开。见[去重记录](research/dedup_checks.json)、[入库条目](research/selected_articles.json)、[来源元数据](research/selected_source_metadata.json)。

## PDF、图表与证据范围

- 两份PDF共 **62页／14,356,091字节**，各含1页下载封面，科学文章合计60页；HTTP MIME、文件MIME、签名、SHA-256、三路页数和逐页非空文本通过。[下载报告](download_report.json) · [PDF验证](pdf_validation.json)。PDF／layout文本依项目约定Git忽略、本地保存。
- 全部62源页已看总览；主文和VC科学附录已读。DEMO数值附录只核结构、单位和代表行，不称全部单元独立复算；两篇参考文献只核结构／关键入口。
- 保留 **13份源摘录，涵盖18幅图／表**，逐份说明坐标、单位、归一化、趋势和限制。初始部分摘录下缘／图注不全，修正并重看全部最终摘录，13份源像素和SHA检查通过。[图表清单](research/figure_manifest.json)。
- MinerU本轮零请求，历史11-30实际HTTP401/A0211未复测；明确采用本地文本／页面渲染回退。没有运行作者MCNP、FreeGSNKE、网络训练、PCS或实验。
- UKAEA数据DOI10.14468/rrbr-vf87的DataCite API200，列CSV和size字段417834688及符号映射；仅元数据，未下载数据／权重或验证行数／哈希。DEMO数值附录不是可执行MCNP输入归档。[数据入口核对](research/code_data_metadata.json)。

## 新增全文重试

[抛物等离子体通道高通量betatron辐射](https://doi.org/10.1088/2058-6272/ae9f33)：IOP页面标12-08发表、PST28 124002，但官方PDF HTTP200返回 **165569字节订阅HTML**，无PDF签名；合作期刊pst.hfcas.ac.cn请求遇到TLS证书主机名错误，没有关闭证书验证。HAL精确题名前5项numFound0，有界题名检索未核实同作作者PDF。合作期刊索引显示历史08-27接收稿上线线索，与IOP本次版次日期不能混同；未获得最终PDF，**无科学笔记、不计入629**。[首次访问](research/fulltext_access.json) · [补充访问](research/additional_access.json)。

## 阅读重点与接续

优先看神经VC附录：表3中位指标、表7–10均值、稳健分位宽度与最大交叉耦合各描述不同现象；原表的43–48%靶点均值偏差不能被“约15%”概括。其来源可能涉及长尾或报告口径，需原始样本重算才可裁决。[原表算术检查](research/reported_table_checks.json)没有冒充原始数据复现。

DEMO重点是相同位置／全局峰值、参考60点／MS47点、包络／实际开槽的区别，以及源归一和材料响应。后续应固定输运输入与核库，补器件详细几何和热结构／辐照验证；VC应补全尾部与失败率、按链／发次留出、状态估计和执行器约束。两者均无新增激光转换靶—光核／中子／核素全链实验验收。

[运行结果](run_results.json) · [最终核验](research/verification.json) · [索引重建保留记录](research/index_rebuild_preservation.json)
