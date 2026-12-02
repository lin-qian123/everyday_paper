# 2026-12-03 每日论文

本轮新增 **2篇正式最终版全文与中文笔记**，台账 **617→619**；原位维护1篇已有预印本的DOI关联，未重复计数。全部84条下载重试保持。两PDF共31页，本地保存并校验；按仓库约定PDF/layout文本不进入Git，中文笔记、12份原图/表摘录、元数据和验证报告可随仓库同步。

| 论文 | 版本与日期 | 阅读入口 | 方法与证据边界 |
| --- | --- | --- | --- |
| An等：移动势阱中的真空对产生 | EPJC 86:1410，12-02在线最终VOR，10页 | [中文笔记](notes/an-2026-pair.md) · [PDF](pdfs/an-2026-pair.pdf) · [正式来源](https://link.springer.com/article/10.1140/epjc/s10052-026-16685-x) | 1+1维外场CQFT＋洛伦兹解释；关闭后总数比较和共振能谱重排，不是激光真空对实验或实际源阈值验证 |
| Böss等：Entity高阶形函数和场模板 | ApJ 1013:36，12-02在线最终VOR，21页；12-10为卷期日期 | [中文笔记](notes/boss-2026-entity.md) · [PDF](pdfs/boss-2026-entity.pdf) · [正式来源](https://iopscience.iop.org/article/10.3847/1538-4357/aebf59) | 作者PIC基准；电荷守恒、能量误差、尾谱、磁散度和成本分别判断；未复跑或验证其他PIC软件 |

## 去重与版本维护

旧 [TeV再生级联笔记](<../2026-07-11/notes/Chaojie Zhang and Chan Joshi - 2026 - TeV Electron Beams from Plasma Acceleration.md>) 对应arXiv2607.07979，原题和两位作者完全匹配新DOI `10.1103/h8zp-n81h`。Crossref接收日/online均12-02、am许可、无卷期或文章号；APS页面403、harvest404。原位补别名，正式发表日留空；此前科学笔记和PDF未重读。**登记接收不等于取得最终版**。其余616个旧完成对象不变，全部84个旧重试对象不变，没有整队探测或摘要式新笔记。

新增两正式论文分别关联旧作者稿2608.08464和2605.15260，库内未曾入库，按一个物理工作/正式DOI各计一次。见[近似标题与身份检查](research/dedup_checks.json)、[旧作登记](research/existing_work_metadata.json)、[维护检查](research/maintenance_checks.json)。

## 检索覆盖与未读线索

Crossref十主题，在线日期12-02至03、每主题相关性前40行，合计400行/322不同DOI；4组初次429、第二次恢复200。arXiv十分类最新公告为12-02，包含全部new/cross/replacement，755行/711不同ID，各组解析数与公告总数一致；修正摘要选择器为 `dd p.mathjax`，755条均匹配。分类含plasm-ph、acc-ph、comp-ph、ins-det、med-ph、nucl-ex/th、hep-ph、cs.LG、app-ph。**有界且非穷尽，检索行含无关论文，不是322篇相关论文精读**。

[检索设置与计数](research/discovery_sources.json)、[Crossref快照](research/crossref_discovery.json)、[arXiv快照](research/arxiv_discovery.json)。[待接续候选](research/deferred_candidates.json)包括新RIP Maxwell求解器2612.01243、PW级LWFA束线2612.01832、Landau神经闭合2612.00815、ICF高产设计2612.00400和中子碳靶次级质子角分布aec942。均只有元数据/摘要线索，未下载/阅读全文，不计为完成或下载失败重试。

## 本轮结论的限制

- QED：实验室/随动系0.61500/0.61522是同一场关闭后的期望产额；中间投影曲线不具同一粒子数含义。谱峰4→2为能量通道重叠。式14–16的γ/矢势记号、正文和表2的FWHM数值不一致待澄清；不把更换参考系当作同一物理场的阈值降低。
- Entity：数值稳定不代表真实小尺度已解析。滤波可降低加热也可耗散能量并改变高k谱；全域电荷平均不足以代替局部残差。单GPU成本与有限算例的“等效分辨率”不能变成普适同精度加速比。
- 未复跑Dirac/Entity、PIC或实验；未取得QED原始谱/代码或Entity外部复现归档。没有新增转换靶γ/光核/核素、临床或防护全链验证。

## 校验与接续

[PDF校验](pdf_validation.json)保存文件头/MIME、SHA-256、pdfinfo/pypdf/PyMuPDF页数及逐页文本；31源页均作页面查看，12最终原图/表摘录均查看并与源页像素核对，已修正一处激波图首行裁切。见[原图manifest](research/figure_manifest.json)。MinerU上次实际认证失败为11-30 HTTP401/A0211，本轮零请求、未复测，使用本地layout提取和渲染。

[访问记录](research/fulltext_access.json)、[官方日期/补充链接检查](research/additional_metadata.json)、[元数据](research/source_metadata.json)、[运行结果](run_results.json)、[最终验证](research/verification.json)。下一轮优先确认TeV最终版，并按未读线索取得全文；旧受限来源没有状态变化时不重复整队探测。
