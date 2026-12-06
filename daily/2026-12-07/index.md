# 2026-12-07 每日论文

新增 **2篇高相关arXiv预印本全文／中文笔记**，台账 **624→626**；原624个完成对象不变。两篇均未核实同行评审期刊版本。原85项重试保持，未整队探测，无新增失败项。

|论文|版本与入口|证据及主要限制|
|---|---|---|
|Chen等：EPOCH自旋／偏振QED实现|12-02官方v1，71页；[中文笔记](notes/chen-2026-epoch-qed.md) · [PDF](pdfs/epoch-qed-2026.pdf) · [官方来源](https://arxiv.org/abs/2612.03815)|理论核、数值基准、跨代码和历史KEK-ATF对照；含偏振BH／韧致辐射。两存储方案均不保完整成对关联；厚钨靶偏振仍比Geant4低0.15–0.19（绝对），域外诊断不能视为正式验证|
|Wang等：全线性化Fokker–Planck碰撞不变量约化|12-03官方v1，29页；[中文笔记](notes/wang-2026-collision-invariant.md) · [PDF](pdfs/collision-invariant-2026.pdf) · [官方来源](https://arxiv.org/abs/2612.04933)|四守恒坐标解析分离、固定谱矩阵指数推进和Spitzer–Härm数值比较；固定参考背景、遗漏零阶背景交换，非完整非线性PIC精确求解|

## 检索范围、正式来源优先和去重

Crossref十主题限定**12-06至12-07在线日期**、每主题最多40条，共 **292行／190个不同DOI**；HEDP与靶诊断查询初始429后恢复200。大多数命中为医学plasma、材料或其他范围外结果。新正式元数据候选Hermite波放大优先级较低，未请求PDF；light-spring的12-04元数据仍只明确accepted、am许可且无卷页，不能把Crossref日期直接写成最终发表日。见[范围与选择](research/discovery_sources.json)、[未读候选](research/deferred_candidates.json)。本轮是有界检索，不声称全球穷尽。

arXiv十类别仍为**12-04公告**；全部new／cross／replacement共 **557行／533个ID**，557条摘要非空，逐个封闭dl的分组数与公告一致。对新旧元数据及模型内容比较后补读两篇此前候选，不把公告日期当作两篇初次提交日期，也不把元数据筛选当作557篇全文阅读。

DOI、arXiv标识、来源URL、重新计算的NFKC规范化标题、作者及物理问题去重通过。EPOCH与已入库SPIRE是不同代码实现和作者工作，不能因功能重叠合并，也不能据作者有界功能表断言其他实现无此功能。两arXiv页提供存储库DOI但标注DataCite注册待完成，未猜测期刊DOI或新增别名。见[去重记录](research/dedup_checks.json)、[版本记录](research/source_metadata.json)。

## 阅读、图表和代码可用性

- 两PDF共 **100页／7,011,648字节**，签名、MIME、SHA-256、pdfinfo／pypdf／PyMuPDF页数和逐页非空文本通过。[下载记录](download_report.json)、[PDF核验](pdf_validation.json)。PDF与layout文本按既有规则本地保存、Git忽略。
- 按正文与科学附录顺序写中文笔记；100页源页总览已分段查看，参考文献只检查结构及关键入口，未逐篇精读引文。EPOCH20图7表、Fokker–Planck7图2表，共 **36份原图表摘录**就近解释坐标、单位、归一化、趋势及限制；最终36份均由主agent重开并逐源像素／哈希核对。[图表清单](research/figure_manifest.json)。
- MinerU上次实际失败为11-30 HTTP401/A0211，本轮零请求、未复测，明确采用本地提取／渲染回退。未运行作者程序、核积分、拟合或实验。
- EPOCH作者给出的[Zenodo 24679572](https://doi.org/10.5281/zenodo.24679572) API已200核：12-01、SpinV2.1.0，代码ZIP104,086,758字节、验证ZIP24,511,135字节；完整模拟输出未收入。GitHub同名标签与查询时main均指向 `0f0b47c57907077ebd08cc1eda232939546e0771`。这里只核API目录、README和标签，未下载归档／核源码或证明ZIP与Git树一致。见[归档](research/code_archive_metadata.json)、[GitHub](research/github_metadata.json)、[标签](research/github_release_metadata.json)。
- FP原PDF未见可直接获取的代码／数据归档声明；没有据此断言作者无代码。本轮未取得输入或重建矩阵。

## 后续关注

EPOCH先固定论文归档，再检查BH能谱修正、低能门槛、正电子能损和真实接受度；单粒子均值、完整联合态、薄核验证和厚靶性能须分开。FP先核变化背景、多物种扩展、谱截断和预计算完整成本；图中两温固定背景回到2／1不是物理背景热化。不把两种方法的数值入库升级为激光转换靶、光核／中子、核素、临床剂量或防护验证。

[运行结果](run_results.json) · [最终检查](research/verification.json) · [索引重建保留记录](research/index_rebuild_preservation.json)
