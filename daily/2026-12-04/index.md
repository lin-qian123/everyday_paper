# 2026-12-04 每日论文

本轮新增 **2篇12月3日发表的正式最终版全文与中文笔记**，台账 **619→621**。其中全托卡马克中子辐照论文由旧重试恢复，队列 **84→83**；原619个完成对象与其余83个重试对象不变，无整队重复探测。两PDF共 **56页／10,585,616字节**，按现有约定本地保存并Git忽略；中文笔记、16份原图/表摘录、元数据与核验报告随仓库同步。

|论文|版本及阅读入口|主要证据与限制|
|---|---|---|
|Pokornik等：可解释ICF热点反演|PRX Intelligence 1, 023022，14页最终VOR；[中文笔记](notes/pokornik-2026-hotspot.md) · [PDF](pdfs/pokornik-2026-hotspot.pdf) · [正式来源](https://doi.org/10.1103/sfc1-sc68)|101828个二维HYDRA算例训练/测试＋历史诊断输入；标签和postshot压力均依赖模拟。高产端压力/跨设计速度的失效单列，不称真实热点直接测量验证|
|Reali等：全托卡马克中子辐照—缺陷—应力模型|PRX Energy 5, 043009，42页最终VOR；[中文笔记](notes/reali-2026-neutron.md) · [PDF](pdfs/reali-2026-neutron.pdf) · [正式来源](https://doi.org/10.1103/k2ht-nnz6)|作者输运/原子/FEM多尺度计算，MAST-U D–T纯假设；2 cm输运映射、低温/弹性/全粘结及固定阈值保留，不称真实寿命或防护验收|

## 去重、版本和重试维护

按DOI及别名、重新规范化标题、近似标题、作者与场景核对619个已有完成对象。两论文均未完成入库；Reali DOI精确命中10月15日的旧重试，最终VOR已由官方harvest恢复，故移出队列，**不是新建同作重试**。旧记录中的10-14是接收登记，正式发表为12-03；原始对象与恢复依据留在[恢复记录](research/retry_recovery.json)，旧[10月15日索引](../2026-10-15/index.md)增加接续说明，历史运行计数保留。

热点论文10-23接收，辐照论文10-14接收，均以PDF首页的12-03发表和Crossref最终卷页确认当前版本。网页搜索仍可能返回旧接收页；不据此重复记作新预印本。未核实同作arXiv编号，未臆造别名。见[身份检查](research/dedup_checks.json)、[源元数据](research/source_metadata.json)、[维护检查](research/maintenance_checks.json)。

## 本轮有界检索

Crossref十主题，在线日12-03至04、各取相关性前40条：**400行／323个不同DOI**；一组429后有界重试恢复200。arXiv十分类最新12-03公告，包含new/cross/replacement：**602行／569个不同ID**，602条摘要非空，各组解析数与公告总数一致。初次把前一个h3当组名，已改为dl内h3并重新获取核对，最终快照无错位。

检索含无关结果，不代表323篇均相关或都读过。见[检索设置](research/discovery_sources.json)、[Crossref快照](research/crossref_discovery.json)、[arXiv快照](research/arxiv_discovery.json)。这是有界非穷尽检索。

[未读线索](research/deferred_candidates.json)优先包含EPOCH自旋/偏振QED实现2612.03815、对向圆偏振激光离子加速2612.03750、LWFA–FEL滑移2612.03705、双CO₂拍频微波2612.02494和多保真光子剂量不确定度2612.03922。均仅核元数据/摘要，未下载阅读全文，不计为完成或下载失败。

## 结果应如何使用

- 热点：DSR在表V用百分数、SR压力式需比例；T与驱动辐射温度T_rad、不同半径/加权定义不得混用。N250222 SR压力相对postshot均值低约16.1%；N140520速度178对374 km/s显示跨设计失败。集成或诊断采样区间不是完整模型误差。正文体积R²0.92与图中0.91分别保留。
- 辐照：dpa是受照尺度，不是残留缺陷浓度；2 cm背景输运映射不提供细FEM级独立谱分辨率，映射误差相关。固定200 MPa的约2%钢体积不是动态屈服体积或真实失效比例。印刷式23的2E_d/2.5E_d阈值差异与E2的+5%/−7.5%端点范围待查原码，未据此认定作者数值错误。
- 两篇均未复跑作者模型/训练/实验。未新增激光转换靶、光核/同位素、临床、热工或防护全链验证。

## 全文、原图与验证

两普通APS PDF入口403，官方harvest均返回完整最终VOR，访问失败和恢复路径保留在[访问记录](research/fulltext_access.json)及[下载报告](download_report.json)。[PDF校验](pdf_validation.json)含签名/MIME、SHA-256、pdfinfo/pypdf/PyMuPDF页数与逐页文本。

56源页已作页面总览查看（主代理热点14页、长文代理辐照42页）；主代理再次查看全部16份最终原图/表裁图，源像素/哈希检查见[原图manifest](research/figure_manifest.json)。已修正初次裁图不完整的边缘并重开。参考文献只核结构，不称逐篇阅读。

MinerU上次实际失败为11-30 HTTP401/A0211，本轮零请求、未复测；采用本地提取与渲染。Reali数据子集/采样代码API元数据已核200，见[数据代码元数据](research/data_code_metadata.json)；未下载归档或运行代码。热点训练数据因法律限制不公开，尚未取得数据/权重。算术核对只重算印刷公式/均值，见[记录](research/printed_arithmetic.json)。

[运行结果](run_results.json)、[最终核验](research/verification.json)。接续重点：取得热点数据/权重和联合诊断协方差、增加设计留出/高产端检验；核实辐照式23实际实现及温度/接触/塑性/完整载荷，再讨论装置寿命。
