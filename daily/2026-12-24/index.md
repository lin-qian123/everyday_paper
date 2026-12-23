# 每日论文：2026-12-24

新增 **3篇验证全文／中文笔记**：1篇最终期刊版、2篇最新公告作者v1；台账 **655→658**，原655个对象保持。两条正式候选因403转入精确重试，**101→103**，原101个对象保持；无整队探测或摘要式入库。

| 论文 | 实际版本 | 中文笔记 | 应关注的结果 |
| --- | --- | --- | --- |
| [100 kJ平台的气体切伦科夫聚变伽马诊断](https://doi.org/10.1088/2058-6272/aeae09) | Song等，12-24最终VOR，7页，29(2027)015201 | [阈值、前向响应与时间标定](notes/song-2026-fusion-gamma-cherenkov.md) | DT/pD实验；20 ps为首发中子定零和气压修正后的相对一致性，pD绝对产额标定仍待完成 |
| [LWFA电子束晶体光源的能散影响](https://arxiv.org/abs/2612.37129v1) | Zymak等，12-22提交／12-23公告，17页作者v1 | [能散、截断与接受角](notes/zymak-2026-crystal-source-energy-spread.md) | 600 μm Si(110)辐射模拟；百万光子/s按1 nA、1%带宽、接受锥定义，非光子实测 |
| [Legendre表示的守恒时间变基](https://arxiv.org/abs/2612.36148v1) | Toh等，12-22提交／12-23公告，17页作者v1 | [低矩守恒与低秩分布误差](notes/toh-2026-conservative-time-dependent-bases.md) | 1D1V静电基准；守恒好不等于分布误差小、RK4精确保能或高维性能已验证 |

## 检索与去重

Crossref十主题，online日期12-23至24，每主题相关性前40条，共**400行／316 DOI**，全部HTTP200。arXiv十三类官方new／cross／replacement为**12-23公告**，共**836行／760 ID、37组**；公告数、dt/dd数与非空摘要核对通过。这是有界元数据筛查，不是全球穷尽检索或对全部候选的全文审阅。[范围与查询](research/discovery_sources.json)、[Crossref](research/crossref_discovery.json)、[arXiv](research/arxiv_discovery.json)可追溯。

按主DOI、arXiv编号、明确同作别名和新算NFKC题名去重，并比较作者与物理场景。晶体能散新作明确引用已入库2610.25336单能／散角／厚度前作，不将两作品互作别名；CTDB引用的一般方法Ref38也不是本篇另一个版本。见[去重记录](research/dedup_checks.json)。

十条[延后线索](research/deferred_candidates.json)未读／未入库。Khudov强场电离诊断12-23正式记录的PDF入口返回订阅HTML，已核到同题同作者的11月arXiv v1元数据；作者PDF本轮未请求，因此标为延后线索，不写成全文失败或已完成笔记。其余延后项没有PDF请求。

## 正式来源恢复、日期与重试

聚变伽马论文的IOP PDF入口HTTP200实际为158760B订阅HTML。期刊HTTPS证书主机名错误未绕过；官网公开HTTP页面的citation_pdf_url给出**有效7页最终排版PDF**。其12-24发表行与IOP页面、Crossref一致，采用该在线日；期刊旧citation_online_date/publication_date的09-30差异保留。2027是卷期年，搜索缓存中的18页接受稿并非本轮所读版本。

两条新重试是[质子／轻离子治疗设施的FLUKA次级中子屏蔽参数](https://doi.org/10.1080/10420150.2026.2766484)及[质子打材料的中子、活化和归一剂量指标](https://doi.org/10.1080/10420150.2026.2766489)。官方PDF均为**HTTP403、5251B挑战HTML、无PDF签名**；HAL精确题名各取前5项均0，有界网页搜索未找到验证同作作者全文。Crossref记12-23、链接标VOR，但出版社实际日期／版本未独立核实，未写摘要式科学笔记。

见[访问记录](research/access.json)、[作者稿查找](research/author-fulltext-search.json)、[版本判定](research/source_status_decisions.json)和[重试台账](../../state/daily_retry_candidates.json)。旧101条不再重复探测，等待可追溯新全文。

## 全文、图与证据边界

三PDF共**41页、5801820字节**，通过HTTP/MIME/PDF签名、SHA-256、file、pdfinfo、pypdf与PyMuPDF独立页数及逐页非空文字检查，见[PDF验证](pdf_validation.json)。原PDF不重写；本地各保留一份有用布局TXT。PDF/TXT按现有规则Git忽略，远端保留笔记、原页图片、元数据和下载报告。

三篇科学正文、CTDB附录A、全部**27图／3表**已读；参考文献只查结构与关键项。**20张原页图片**插入对应段落，来源、页码、哈希与视觉核对见[gamma](research/gamma_image_manifest.json)、[crystal](research/crystal_image_manifest.json)、[CTDB](research/ctdb_image_manifest.json)。长文分读后主任务复核CTDB全笔记与关键原页；范围见[阅读记录](research/reading_scope.json)。

聚变伽马的DT模拟SNR约20与pD拟合强度比约4不同；幅值缩放0.7、图10 amplitude/3、共享时间定零及未来绝对标定均保留。晶体输入电子谱实测不等于光子谱实测，4 GeV宽高斯截断后均值约3.60 GeV，能散与均值移动混合。CTDB保留速度边界残差、RK4能量误差、名义秩r与高阶r−3、初值式35缺束流项及图8的16／19模差异；不把TDB计时斜率比约32.6归于CTDB。

[静态算术](research/static_arithmetic.json)只核单位、折叠与印刷数值，未运行作者程序／新实验，未取得作者输入、原始数据、模型权重或完整分析代码。MinerU沿用12-20 HTTP401/A0211不可用，本轮零请求／零上传、本地回退。没有光核／中子／同位素、临床剂量或屏蔽端到端验收。

## 接续与完成记录

优先补聚变伽马的原始IRF、响应／增益与绝对延迟标定、pD双峰协方差；晶体需要能量—角度—位置联合分布、真实平均流与靶寿命；CTDB需要实际初值、单位体系、时间步和同精度计时。两条403候选等待验证全文再恢复。

按规则运行 `python scripts/build_indexes.py`，保护无关旧页修复及用户AGENTS修改。测试、链接／公式／图像／身份检查见[最终验证](research/verification.json)与[运行结果](run_results.json)。内容验证通过后提交并推送origin/master；实际提交及远端一致性以Git历史和自动化记忆为准。
