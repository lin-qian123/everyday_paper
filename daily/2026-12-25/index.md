# 每日论文：2026-12-25

新增 **2篇验证全文／中文笔记**，台账 **658→660**，原658个完成对象保持。1篇是新正式记录对应的11月作者v1，1篇是12-24新公告预印本；实际取得的两份均为作者稿，**没有取得新最终VOR**。两条正式候选因全文403新增重试，**103→105**，原103个重试对象保持。

| 论文 | 实际阅读版本 | 中文笔记 | 阅读重点 |
| --- | --- | --- | --- |
| [高TR等离子体后加速器与硬X射线FEL](https://doi.org/10.1063/5.0353467) | Han等，正式记录Crossref在线12-24；实际读11-04提交的2611.05957v1，10页 | [椭圆尾波、hosing与系统代价](notes/han-2026-high-tr-plasma-afterburner.md) | QuickPIC—ELEGANT—GENESIS模拟；TR约3、见证束η约50%、总RF束荷参与辐射约5%分开；波荡器仍300–350 m |
| [中子辐照金刚石NV荧光响应](https://arxiv.org/abs/2612.39480v1) | Shoen等，12-21提交／12-24公告，21页作者v1；期刊发表未核实 | [谱加权损伤与离线标定](notes/shoen-2026-neutron-diamond-nv.md) | OSURR裂变谱实验＋损伤/PHITS模型；两谱幂指数不同，两种EPR浓度标定相差约2.8–3.7倍 |

## 检索、版本与去重

Crossref十主题，online日期12-24至25，每主题相关性前40条，共 **400行／327 DOI**。五个主题曾429，四个在第二次成功，屏蔽主题第三次顺序重试成功；最终十主题均200。arXiv十三类官方new/cross/replacement是 **12-24公告，768行／701 ID、37组**；各组显示数/总数、dt/dd及全部非空摘要核对通过。[查询范围](research/discovery_sources.json)、[Crossref结果](research/crossref_discovery.json)、[arXiv结果](research/arxiv_discovery.json)可追溯，属于有界筛查，不是全球穷尽检索。

初次arXiv脚本误选前一个h3及不存在的摘要class，接受检索结果前已改为每个dl自己的h3与p.mathjax，并重新取得列表核对。没有把空摘要或错误分组作为有效筛查证据。

按主DOI、arXiv编号、新算NFKC题名以及作者/物理场景去重。后加速器正式记录与11月v1为同一作品，合并为一个条目；历史候选/待读记录不代表已经完成入库。其正式卷期年2027与Crossref在线2026-12-24分别记录；出版社VOR入口403，实际所读仅为11月v1，PDF首页Dated11-05不改变官方11-04提交历史。

金刚石官方元数据写12图，实际PDF含 **13图／2表**；首页期刊、年份、收到/修订日仍是占位符，不能当成正式发表。[版本判定](research/source_status_decisions.json)、[去重记录](research/dedup_checks.json)及[阅读范围](research/reading_scope.json)保留这些边界。

八条[延后线索](research/deferred_candidates.json)未请求PDF、未读／未入库，其中EUV虚拟探测器的Crossref日期12-24与官网accepted-manuscript上线12-16有差别，仅保留元数据线索。

## 全文受限与重试

- [气泡探测器阵列及AI辅助激光中子诊断](https://doi.org/10.1063/5.0344801)：官方PDF **HTTP403、5330字节HTML、无PDF签名**。
- [直接驱动ICF最小能量单位增益内爆](https://doi.org/10.1063/5.0356874)：官方PDF **HTTP403、5333字节HTML、无PDF签名**。

两篇HAL精确题名前5项各0，有界网页搜索未找到验证同作作者PDF；仅将元数据与精确失败写入[重试台账](../../state/daily_retry_candidates.json)，不生成摘要式科学笔记。两者Crossref记12-24、链接标VOR，实际出版社版本/日期尚未独立验证。见[访问记录](research/access.json)、[作者稿检索](research/author-fulltext-search.json)。没有整队复查旧103条。

后加速器AIP VOR同为403/5333字节，但已获得验证的官方同作作者稿并完成笔记，未重复加入新重试；取得最终VOR仍是接续事项。

## PDF、原图与证据边界

两份原PDF共 **31页、11195974字节**，均通过HTTP/MIME、PDF签名、SHA-256、file、pdfinfo、pypdf与PyMuPDF独立页数以及逐页非空文字检查，见[PDF验证](pdf_validation.json)。两份pdftotext均报字体类型/嵌入文件不匹配警告，原文件未重写，以原页视觉核对补足文字提取限制。

全部 **19图／2表**及后加速器附录A/B已读，参考文献只查结构与关键项。**22张完整未标注原页**嵌入笔记，[后加速器清单](research/afterburner_image_manifest.json)、[金刚石清单](research/diamond_image_manifest.json)记录页码、像素和文件哈希。PDF与一份有用布局TXT按现有规则Git忽略、本地保留；远端跟踪笔记、原页、元数据和校验报告。

后加速器输入是RF电子束，50–83.5 keV光子是模拟FEL输出，不是激光电子束转换靶或光核实验；约50%的见证束电子不等于总束荷效率，更不是墙插效率。金刚石实测是研究堆辐照后退火/离线读出；DPA、PKA能量、PL与NV浓度不能等同，尚无跨谱统一校准、实时14 MeV响应、剂量当量或屏蔽验收。

[静态算术](research/static_arithmetic.json)仅核印刷值、单位与归一化，没有取得作者输入/原始数据或复跑模拟、拟合、训练和实验。MinerU沿用12-20认证401/A0211，本轮零请求/零上传，本地回退。

## 接续与完成记录

优先取得两篇受限正式全文及后加速器最终VOR。后加速器需完整密度上坡、束流联合抖动、磁输运/准直容差、六维分布和总能量账本；金刚石需620群谱/核库、逐片氮/P1标定、退火批次、交叉谱实验及独立盲测。

更新台账后运行 `python scripts/build_indexes.py`，保留既存旧页修复与用户AGENTS修改。内容、状态、原页及受影响链接检查见[最终验证](research/verification.json)与[运行结果](run_results.json)。实际提交和远端一致性以Git历史及自动化运行记忆为准。
