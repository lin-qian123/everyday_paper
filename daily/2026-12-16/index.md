# 2026-12-16 每日论文维护

本轮新增 **2篇全文／中文笔记**，完成台账 **639→641**；另把2篇既有预印本原位关联正式期刊记录，不重复计数。原637个其余完成对象不变，92项重试文件逐字节保持；没有整队重试。

|新增作品|版本／日期|阅读与验证|
|---|---|---|
|[循环液态金属真空正电子转换靶](notes/kostroun-2026-liquid-metal-converter.md)|EPJ Plus最终VOR，2026-12-01，正式论文补漏|[11页PDF](pdfs/liquid-2026.pdf)；15图、2表、4式；9份原页|
|[纳米结构增强TNSA重离子加速](notes/rajawat-2026-nanostructure-heavy-ion.md)|arXiv2612.19577v1，12-12提交／12-15公告；期刊状态未核实|[17页PDF含A–E附录](pdfs/heavy-2026.pdf)；9图、5表；9份原页|

PDF均完成MIME／签名、SHA256、file、pdfinfo、pypdf／PyMuPDF页数及逐页非空文本检查；28页总览和18份保留原页均经目视查看。[验证报告](pdf_validation.json) · [原页清单](research/figure_manifest.json)。本地PDF与布局文本按既有规则Git忽略，元数据／笔记／原图／验证记录随提交保存。

## 同作正式记录更新

- **Nunes 99Mo耦合优化**：原[8月作者稿笔记](<../2026-08-20/notes/Nunes et al. - 2026 - Mo-99 production laser wakefield.md>)与PDF保留，原位关联[10.1063/5.0357156](https://doi.org/10.1063/5.0357156)。Crossref在线日期12-15；出版社HTML／PDF403挑战，最终VOR及出版历史未独立核实。不能把旧全文笔记标为正式版重审。
- **Berceanu偏振betatron**：原[10月作者稿笔记](<../2026-10-01/notes/Berceanu et al. - 2026 - Polarization dependent betatron x rays.md>)保留，原位关联[10.1140/epjp/s13360-026-08498-4](https://doi.org/10.1140/epjp/s13360-026-08498-4)。出版社明确12-15最终VOR、10-24接收；PDF入口200重定向订阅HTML，未取得正式全文。

两篇只核对题名、作者、场景、元数据与原PDF文件身份，旧科学内容本轮未重审；已有作者全文不重复建立下载队列。[逐对象版本变更](research/version_updates.json) · [Mo访问](research/mo_pdf_access.json) · [betatron访问](research/betatron_pdf_access.json)。

## 检索范围与未读线索

Crossref十主题，在线日期12-15至12-16，每主题前40条，共400行／303个DOI；QED与光核查询各一次429后恢复200。官方arXiv12类12-15公告，全部new／cross／replacement共1448行／1333个ID、36组，1448行非空摘要与分组公告数量核对。初始分组取错前一个h3，已改取所属dl内h3，数量全部匹配；记录保留。[检索汇总](research/discovery_sources.json) · [Crossref](research/crossref_discovery.json) · [arXiv](research/arxiv_discovery.json) · [解析修正](research/arxiv_parser_diagnostic.json)。

这是有界主题／元数据筛选，不是全球穷尽检索，也不代表1448行均经过全文评审。7条低优先级候选仅作[未读线索](research/deferred_candidates.json)，不写摘要式入库笔记。aec9a1为专题Preface；自旋论文仅访问HTML遇403、没有请求PDF；其余未请求全文。液态靶来自窗口外正式论文补漏。2024 IPAC同题名是同项目早期记录，不另计或假定为2026期刊版同标识符。

## 科学证据与接续

液态靶是无束流原型流动／磁场兼容试验加辐射和CFD预测；100 kW／41.8 kW沉积未实测。图13温标约344 K与图15温升394.6 K、原型16 kW换热器／最终热负荷，以及10 MeV MCNP零中子与TALYS(γ,n)活化的口径待统一，不能当防护或带束运行验收。

重离子为ALEPH多物种能谱实验，DLA解释由偏振对照和PIC支持，未直接测电子谱。Si/O只有PSL30响应，表IV的57.61倍响应比不能当已标定总电荷；TPS图9四锚点0.60–2.08 MeV不能单独证明至20 MeV校准。污染层20／10 nm、模拟盒18／22 μm差异及逐发误差需作者原始输入核实。

MinerU本轮零请求，历史11-30认证401/A0211未复测，采用本地提取／原页查看。未取得作者代码／原始数据或复跑PIC、核输运、CFD及实验。未新增转换靶—光核中子／核素完整实测链、临床或防护验收。[可复算静态核算](research/static_arithmetic.json) · [脚本](research/check_printed_values.py)。

[新增台账对象](research/selected_articles.json) · [去重记录](research/dedup_checks.json) · [运行记录](run_results.json) · [索引保留记录](research/index_rebuild_preservation.json) · [最终验证](research/verification.json)
