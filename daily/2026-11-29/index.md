# 每日论文：2026-11-29

本轮补入 **2篇经全文核验的中文笔记**，均为2026-11-23首次提交的高相关作者v1；完成台账 **608→610**，旧608对象保持。1篇11-28在线的受限正式候选进入重试，**82→83**，旧82对象保持。现有master分支工作，原有AGENTS.md修改保留并排除提交。

| 论文／版本 | 方法与结果 | 笔记／PDF | 必须保留的边界 |
|---|---|---|---|
| [p–¹¹B低能共振厚靶](https://arxiv.org/abs/2611.30439v1)，11-23作者v1，9页 | 常规低能质子加速器实验＋事件级MC响应；已知峰E_r=148.0 keV(c.m.)、Γ=5.3 keV；75／100 keV标称入射点未见额外共振证据 | [中文笔记](./notes/luo-2026-boron.md) · [PDF](./pdfs/luo-2026-boron.pdf) | 没有经验2／3除数仍依赖响应／谱形／阻止本领；阈值下为模型外推；负差分点剔除、能量分箱权重及接受度定义需澄清；不是激光p–B增益或排除全部低能共振 |
| [多靶阶梯／V形冷中子源](https://arxiv.org/abs/2611.30086v1)，11-23作者v1，30页 | 解析近似＋PHITS；每小段配TP，固定总功率和包络下比较亮度／谱强；较真实输运加入间隙、多次碰撞与Be反射层 | [中文笔记](./notes/ioffe-2026-multitarget.md) · [PDF](./pdfs/ioffe-2026-multitarget.pdf) | 增益按能区、几何和模型分别引用；η非能量转换效率；原文41%积累、墙损失方向、Fig15能区等矛盾保留；未建造、未验证真实激光源或防护 |

## 检索、去重与受限来源

- Crossref十主题，online日期2026-11-28至29，各相关性前40（两主题不足40），共 **385行／269独立DOI**；converter和靶诊断查询各一次429，后续200恢复。查询为广义相关性，有大量医学血浆等无关结果，不当成主题精确收录或穷尽检索。
- 十个官方arXiv分类最新仍为11-26，共 **396行／382独立ID**，各分类标题计数与提取数一致。本轮在最新正式来源筛选及受限全文检查后，补读已有高相关预印本线索，不将其表述为11-29新发表。
- 两选中作品官方元数据无期刊DOI；Crossref标题各前3条未验证同作正式版，按预印本登记。对照DOI、规范化标题、arXiv／URL别名及研究场景；与已有激光p–B、阻止本领、α诊断和其他中子输运作品区分，未重复计数。
- 正式候选[HTSC-MAGLEV Accelerator for Injection Delivery of Fuel into the Laser Focus](https://link.springer.com/article/10.3103/S1068335626601421)，在线11-28、卷期封面2026-12、53(6)S548–S560。PDF入口HTTP200重定向289080字节订阅预览HTML，精确大小写入口复查亦为HTML；HAL精确标题前5结果0，有界网页未获已验证同作作者PDF。进入结构化重试，无摘要式全文笔记；相关10Hz HPLSE作品未作同作替代。
- 原82重试对象保持，不执行整队重复探测；仅构造检查新增候选重试命令。原OpenMC外置补充等未再请求。深纳秒烧蚀、磁尾PIC、交叉光束散斑等仍是未读线索。

## 下载、阅读与核验

2份官方PDF共 **39页／4,226,959字节**，通过签名、MIME、SHA-256、pdfinfo／pypdf／PyMuPDF独立页数及逐页非空文本；39源页总览、10幅原图裁剪均已实际重开，保留源页／裁框／图像哈希。冷源PDF有16条可恢复对象偏移警告，p–B有字体类型警告，均已记录；原文件未修写，三路页数和渲染读取正常，不将其说成完全无结构告警。

两篇正文、所列图表、冷源内置附录1／2已读；参考只核结构，没有另外的补充全文被宣称已读。MinerU本轮零请求，历史401认证失效未复测，本地文本／页面回退。少量印刷式算术复核不等于运行作者MC／PHITS／SRIM或实验；无新端到端激光核素、临床、热工或防护验收。

PDF／布局文本保留本地，按仓库规则由Git忽略；笔记、10图、元数据和验证报告随仓库提交。已运行索引重建，具体检查见下方运行／核验记录。

## 接续重点

恢复HTSC-MAGLEV同作全文；p–B补原始谱／电荷／背景／协方差、完整MC接受度与σ/S能量权重、全低能扫描和共振强度上限；冷源补固定输入／核数据／源项／tally、原文公式图注矛盾、仪器角接受度及真实靶热／低温核热／活化屏蔽。交叉散斑与旧活化线索仍待全文阅读。

## 可追溯记录

[检索范围](./research/discovery_sources.json) · [Crossref快照](./research/crossref_discovery.json) · [arXiv快照](./research/arxiv_discovery.json) · [补收线索元数据](./research/prior_leads_metadata.json) · [预印本正式版核查](./research/preprint_formal_checks.json) · [去重](./research/dedup_checks.json) · [选中元数据](./research/selected_metadata.json) · [正式候选元数据](./research/selected_formal_crossref.json) · [未读线索](./research/deferred_candidates.json)

[全文访问](./research/fulltext_access.json) · [作者稿检索](./research/formal_author_search.json) · [下载报告](./download_report.json) · [PDF核验](./pdf_validation.json) · [原图溯源](./research/figure_provenance.json) · [印刷式算术](./research/printed_arithmetic_checks.json) · [重试命令检查](./research/retry_command_check.json)

[运行结果](./run_results.json) · [旧索引修复保留](./research/index_rebuild_preservation.json) · [最终核验](./research/verification.json)
