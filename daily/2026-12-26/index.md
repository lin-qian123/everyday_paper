# 每日论文：2026-12-26

新增 **2篇正式来源全文与中文笔记**，台账 **660→662**，原660个完成对象保持。J-KAREN-P为12-25上线的出版社接收稿，碳靶论文为12-25上线的期刊最终排版版；本轮没有用预印本补充篇数。两条新正式候选未取得有效PDF，重试 **105→107**，原105个对象保持。

| 论文 | 实际阅读版本 | 中文笔记 | 阅读重点 |
| --- | --- | --- | --- |
| [J-KAREN-P强度稳定升级](https://doi.org/10.35848/1347-4065/aed34a) | Miyasaka等，出版社Accepted Manuscript，10页含封面；尚非最终VOR | [成像传递、波前与峰强口径](notes/miyasaka-2026-jkaren-image-relay-wavefront.md) | 光栅fluence、核心包围能量、峰值功率/强度和ABCD指向估计分开；约2.1倍为组合因子 |
| [厚¹³C靶中子各向异性](https://doi.org/10.26583/gns-2026-04-07) | Vlaskin等，Nuclear Safety 16(4), 71–81，11页最终排版版 | [分支截面、角–能映射与Nedis核库](notes/vlaskin-2026-carbon-alpha-neutron-anisotropy.md) | 核数据重评估与既有实验比较；表1基态指数、分支归一化及2σ说法待澄清 |

## 检索与去重

Crossref十主题，online日期12-25至26、每主题相关性前40条，共 **379行／288 DOI**，十次HTTP均200。arXiv十三类官方new/cross/replacement均为 **12-25公告，618行／569 ID、37组**；各组dt/dd、显示/总计数及全部非空摘要核对通过。见[查询范围](research/discovery_sources.json)、[Crossref元数据](research/crossref_discovery.json)、[arXiv元数据](research/arxiv_discovery.json)。这是有界筛查，不是全球穷尽检索。

网页工具的加速器分类缓存曾返回12-21；接受的发现数据来自直接官方请求的12-25列表，不混用旧缓存。[网页筛查](research/web_screening.json)保留界限。八条[延后线索](research/deferred_candidates.json)仅作元数据记录，未请求PDF、未读或入库；包括PIC方差缩减、GPU束束模拟、异构核态产额等。流不稳定性新公告有与已收PRE伴随工作的重叠，未把它直接当新作品入库。

对两篇新作，以主DOI、新算NFKC题名、作者和物理场景去重。库中Miyasaka参与的Gamma Flash为另一项源实验，与此次成像/变形镜光学报告不同；Nedis新作DOI/题名/作者未见于原台账。见[去重记录](research/dedup_checks.json)。

## 日期、版本与作者元数据

J-KAREN-P官网明确Accepted Manuscript online **12-25**，与Crossref一致；收到/修订/接受为10-27、12-10、12-25。PDF封面标in press及接收稿，不因正式DOI升级为最终VOR。原稿把390 TW写成“peak intensity”，按单位及上下文解释为功率并标注原文疑点。

碳靶官网citation_date、DC.Date.issued及article:published_time独立支持 **12-25上线**；PDF自身为10-16收到、12-14修订、12-17接受。实际PDF首位作者为Gennadiy N. Vlaskin，优先于Crossref/部分官网英文元数据的G.V.；J-KAREN末位作者采用PDF的Hiromitsu Kiriyama。许可标识/文字差异如实保留，见[官网元数据](research/publisher_metadata.json)及[版本判定](research/source_status_decisions.json)。

## 未通过全文验证的候选

- [SECUF飞秒激光X射线动力学平台](https://doi.org/10.1088/1674-1056/aed335)：官网确认12-25接收稿上线；官方PDF请求 **HTTP200、text/html、76852字节，无PDF签名**，未取得有效全文。
- [任意CSG几何MOC中子输运异构加速](https://doi.org/10.1360/SSPMA-2026-0406)：Crossref记12-25在线、2027-02-01卷期；官方链接 **HTTP200、0字节、无MIME/签名**，文章页为3357字节前端壳。实际版本和发表日尚未独立验证。

两条HAL精确题名前5项均0，有界网页检索未得到验证同作作者PDF。仅将元数据及精确失败写入[重试台账](../../state/daily_retry_candidates.json)，不生成摘要式科学笔记。见[访问记录](research/access.json)与[作者稿检索](research/author-fulltext-search.json)。没有整队重试旧105条；SECUF既有中文平台介绍线索不自动视为新CPB同作全文。

## PDF、原页与科学证据

两份PDF共 **21页、1266867字节**，均通过HTTP/MIME、PDF签名、SHA-256、file、pdfinfo、pypdf/PyMuPDF独立页数及逐页非空文字检查，无pdftotext警告。PDF和各一份布局TXT依现有规则Git忽略、本地保留。远端跟踪中文笔记、元数据、校验报告及 **17张未标注原页**，见[PDF验证](pdf_validation.json)、[J-KAREN原页清单](research/jkaren_image_manifest.json)、[碳靶原页清单](research/anisotropy_image_manifest.json)。

正文、全部 **10图／1表**已读，参考文献仅查结构与关键项；碳靶长文按技能分工阅读，主代理复核完整中文笔记、关键原文及表1/图2–7原页。阅读范围见[J-KAREN](research/jkaren_reading.json)、[碳靶](research/anisotropy_reading.json)。MinerU沿用12-20认证401/A0211不可用记录，本轮零请求／零上传，采用本地提取和原页检查。

J-KAREN的1.3倍容许能量、1.6倍代表焦斑峰强和8.5%指向立体角缩减分母不同，最后一项为ABCD估计，文中没有新粒子/中子产额。碳靶为核库重评估，摘要“约10%”不覆盖全部表项/谱点；Acγ差约14.94%，Pu总率差约2.65%但为所列实验统计误差约6.34倍。原表Ac基态率指数疑误、Pu分支闭合及图6/7归一化缺口均保留，没有替作者改原表或重算模型。

[静态算术](research/static_arithmetic.json)仅核印刷数值、单位和比值；没有取得作者代码/原始数据/完整输入，没有复跑光学、核反应、拟合、训练或实验。两篇均不能闭合激光束到转换靶/光核、中子/核素、临床剂量或防护验收。

## 接续与完成记录

先恢复两条受限候选的合法有效全文、取得J-KAREN最终VOR。J-KAREN接续逐发能量/脉宽/焦斑/波前及指向联合标定和明确连续发数；碳靶先澄清表1、Legendre归一化、核库版本及绝对谱缩放，再做独立核数据/源几何/探测响应验证。

台账变化后运行 `python scripts/build_indexes.py`，保留既存旧页修复与用户AGENTS修改。受影响内容、状态、图像与链接检查见[最终验证](research/verification.json)及[运行结果](run_results.json)；实际提交/推送和远端一致性以Git历史及自动化运行记忆为准。
