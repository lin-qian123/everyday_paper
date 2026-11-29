# 每日论文：2026-11-30

本轮新增 **2篇经全文核验的中文笔记**，台账 **610→612**；另给1篇旧作原位关联期刊DOI和有来源的正式元数据，不重复计数。其余609旧完成对象、全部83重试对象保持。当前master分支工作，原有AGENTS.md修改保留并排除提交。

| 论文／实际版本 | 方法与主要结果 | 笔记／PDF | 证据边界与待核 |
|---|---|---|---|
| [解压缩LWFA电子束的FEL渐变匹配](https://doi.org/10.1038/s41598-026-82516-4)，11-29在线，出版社Article in Press，15页 | IMPACT-T输运＋三维非平均PUFFIN；25 mrad解压缩与K渐变维持微束团增长，选定参数下峰功率近GW，较同弯角无渐变提高超两数量级 | [中文笔记](./notes/teng-2026-fel.md) · [PDF](./pdfs/teng-2026-fel.pdf) | 数值设计、非新FEL实验；非最终编辑版。式7→8疑漏1/K0、13 kA与图3约9–10 kA口径未闭环；逐能量点重匹配不等于逐发抖动鲁棒 |
| [交叉光束散斑统计](https://arxiv.org/abs/2611.33483v1)，11-24首投作者v1，PDF内部11-26，17页 | 两束偏振／交角统计、Kac–Rice高阈计数与作者光场MC；四束饱和SBS模型及一般多束密度涨落谱 | [中文笔记](./notes/min-roberts-2026-speckles.md) · [PDF](./pdfs/min-roberts-2026-speckles.pdf) | 非11-30新发表，非自洽PIC或实验；固定光场与局部饱和闭合，不能外推任意SBS。图6阈值与印刷式吻合，反射率主项约大3倍，绝对归一待澄清 |

## 正式版关联与去重

- 旧作“Statistical Analysis of Speckle Fields”（arXiv2607.20966）的同题、同三作者记录在Crossref登记为 **Physical Review E 114(4), 045202，10.1103/dbsb-8lpt**，接收2026-09-10、online2026-10-02。原位增加DOI别名、正式元数据和[旧笔记版本说明](<../2026-07-25/notes/Min-Roberts et al. - 2026 - Statistical analysis of speckle fields.md>)；主DOI、原PDF和原科学笔记依据仍保留为arXiv。
- 官方APS文章入口403，harvest全文入口401，未取得最终VOR；本轮仅检查旧PDF首页身份与哈希，未逐式逐图重新审核旧科学结论。Crossref未提供该文摘要，身份依据为完全相符标题与三作者，并核对arXiv摘要及旧稿主题。
- 新交叉散斑论文引用该单束前作，是多束／几何扩展的另一作品；11-27的Raman更新论文研究二维动理学SRS与时间更新，也不是本作别名。FEL引用作者此前NJP啁啾研究，当前渐变方案是独立发表记录，不将引用合并为同作。
- 新候选对照DOI、别名、规范化标题、arXiv／URL、作者、摘要及物理场景，没有重复入库。无新下载失败候选入队，不进行83项重试的整队重复探测。

## 检索覆盖

Crossref十主题，online日期2026-11-29至30、每主题相关性前40，返回 **328行／238独立DOI**；转换靶和核材料两主题各遇一次429，随后200恢复。正式来源优先，选中11-29上线的FEL论文；若干新等离子体期刊条目只保留为未读线索，不能称已取得全文。

官方arXiv十分类最新仍为 **11-26**，共 **383行／369独立ID**；逐类标题数量与提取数一致。当前快照与前次条数不同，按本轮实际页面记录，不从旧快照复制数量。对既有交叉散斑线索补读，不把历史首投日改成当日发表。核数据活化2611.24653、热层点火2611.27760只刷新元数据，尚未补读。

上述为有界相关性检索，不覆盖所有出版商、语种或所有预印本；存在宽泛关键词带来的医学血浆／图像融合等无关条目。不据未选中声称没有其他相关论文。

## 下载、阅读与核验

- 两新PDF共 **32页／5,187,010字节**，通过%PDF-、MIME、SHA-256、pdfinfo／pypdf／PyMuPDF三路页数及逐页非空文本核验。散斑PDF的字体类型可恢复告警已留证，原PDF未改写。
- FEL名义PDF链接返回HTML；从官方文章实际锚点取得_reference.pdf有效15页Article in Press，未把HTTP成功或HTML当成PDF。散斑来自固定版本官方arXiv入口。
- 32源页总览经两位阅读代理实际查看，正文与散斑附录A–D已读；18幅原图及1幅原公式摘录最终均由主代理重开，逐项保留源页／裁框／SHA并核对源像素。FEL表1已读取；引用原文未逐篇阅读，没有宣称另读独立科学补充。
- 本轮MinerU上传初始化实际一次返回 **401／A0211／user token expired**，随后停止重复请求，改用本地layout文本／源页渲染。印刷式算术核对不等于重跑IMPACT-T、PUFFIN、作者MC或实验。
- 18幅图中相关反射率、谱和峰功率各按原归一化说明；没有新增转换靶光核、中子／核素全链、临床或防护验收。

PDF和布局文本按仓库规则仅保留本地、由Git忽略；笔记、原图、检索与验证记录随仓库提交。索引重建612篇／9类别；pytest通过7项测试（1.08 s）。旧索引空格路径的包裹修复在生成后按原字节恢复，详细范围见下方报告。

## 接续重点

获取FEL最终编辑版及固定输入，先澄清渐变公式、峰流和优化流程，再检查联合抖动／磁铁接受度与端到端能量账；获取旧单束散斑最终VOR，保持科学版本边界；交叉散斑补光场生成器／网格／种子、图6绝对归一和真实等离子体反馈／诊断响应，不能直接用于ICF收益预算。活化核数据、热层点火及新正式参量不稳定性条目仍待全文处理。

## 可追溯记录

[检索范围](./research/discovery_sources.json) · [Crossref快照](./research/crossref_discovery.json) · [arXiv快照](./research/arxiv_discovery.json) · [候选元数据](./research/selected_metadata.json) · [正式页元数据](./research/formal_page_metadata.json) · [预印本正式版核查](./research/preprint_formal_check.json) · [去重记录](./research/dedup_checks.json) · [未读线索](./research/deferred_candidates.json)

[下载汇总](./download_report.json) · [PDF校验](./pdf_validation.json) · [MinerU本轮失败](./research/mineru_status.json) · [FEL原图](./research/fel-figures.json) · [FEL印刷式核对](./research/fel-printed-arithmetic.json) · [散斑阅读／算术](./research/speckles-reading.json) · [散斑原图](./research/speckles-figures.json) · [旧作正式元数据](./research/existing_speckle_formal_check.json) · [旧VOR访问边界](./research/existing_speckle_vor_access.json)

[运行结果](./run_results.json) · [旧索引修复保留](./research/index_rebuild_preservation.json) · [最终核验](./research/verification.json)
