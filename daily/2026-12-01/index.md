# 每日论文：2026-12-01

本轮新增 **3篇经全文核验的中文笔记**：2篇11-30发表的APS最终VOR、1篇11-27首投／11-30公告的arXiv v1。台账 **612→615**；612个旧完成对象保持。恢复1条同步离子加速旧重试，新增1条IOP全文失败，队列净值 **83→83**，其余82个旧对象保持。当前master分支维护，原有AGENTS.md修改保留并排除提交。

| 论文／实际版本 | 方法与结果 | 笔记／PDF | 证据边界 |
|---|---|---|---|
| [密度整形同步激光离子加速](https://doi.org/10.1103/79kq-8mpn)，PRE最终VOR，7页 | EPOCH二维＋有限三维、BO靶优化；二维7 PW截止2181 MeV，后段场扫掠延长耦合 | [中文笔记](./notes/kehoe-2026-synchronized.md) · [PDF](./pdfs/kehoe-2026-synchronized.pdf) | 数值设计；三维靶重新优化；补充403未读。公开脚本透明性判据与印刷乘号不同，2D谱含1 μm出平面约定，3 J／7.5%未复现 |
| [高流强直线加速器分数速度粒子／动量晕](https://doi.org/10.1103/znzk-8ryz)，PRAB最终VOR，12页 | 非相对论薄间隙映射、螺线管稳定带、作者零流强TraceWin对照；分数同步桶可持续加速慢粒子 | [中文笔记](./notes/takayama-2026-halos.md) · [PDF](./pdfs/takayama-2026-halos.pdf) | 解析／测试粒子研究，2.8%不是实机束损率；空间电荷未自洽，TraceWin交替π相移未闭环；准直为设计建议 |
| [四面体p自适应PIC离子光学](https://arxiv.org/abs/2611.37576v1)，作者v1，8页 | PICLas三维静电减速O⁻束20 keV→5 eV；提高局部场阶数改善横向速度分布 | [中文笔记](./notes/ellenberger-2026-pic-optics.md) · [PDF](./pdfs/ellenberger-2026-pic-optics.pdf) | 无束线／材料实验；15 h→5 h对应减少约67%，与作者33%冲突；图注5 keV、速度轴命名／Neumann符号需澄清 |

## 去重、恢复与全文缺口

- Kehoe旧队列含“ion surfing”标题，与正式标题同DOI／作者／HB加后密度尾物理方案；恢复为一个完成作品。最终PDF确认 **10-22接收、11-30发表**，旧队列接收日不沿作发表日；原失败对象完整保存在去重证据中。没有修改旧日记的历史失败记录。
- 三篇对照DOI及别名、规范化标题、arXiv／URL、作者、摘要和物理场景去重。Ellenberger引用的PICLas方法2604.00782是基础方法前作，不合并为当前具体离子光学应用；RF分数同步和激光前沿同步也是不同作品。
- [IOP焦斑参数散射标度，10.1088/1361-6587/aebb60](https://doi.org/10.1088/1361-6587/aebb60)：官方PDF入口200但返回187,478字节HTML，无PDF签名；HAL精确标题前5检索numFound=0，有界网页检索未核实同作作者PDF，新增结构化重试。网页明确11-30发表；Crossref的11-01卷期日期另记。未写摘要式全文笔记，未整队重复探测旧队列。
- PRE科学补充官方入口403，未取得／阅读；公开数据包有输入与绘图脚本，不等于该补充。PRAB无公开支持数据／代码；PIC预印本当前无独立科学补充链接。

## 检索覆盖与版本边界

Crossref十主题，online日期 **2026-11-30至12-01**、每主题相关性前40，返回 **400行／318独立DOI**，本轮均200。宽泛关键词包含医学血浆、图像融合等无关条目，结果不是全领域穷尽列表。

直接HTTP刷新官方arXiv十分类，最新 **11-30**；逐类包含new／cross-list／replacement全部分组，共 **934行／886独立ID**，各组公告数量与解析数一致。初次解析仅取new组，已在正式快照生成前修正；网页工具曾返回旧11-26缓存，以本轮直接抓取为准。

正式来源优先取得两篇最终稿，再选与PIC和材料束流相关的高质量新预印本。旧活化核数据2611.24653与热层点火2611.27760仅刷新元数据，尚未补读；新RL控制、边缘湍流ML、¹⁸⁴W(n,2nγ)等仅为未读线索，不把它们标成下载失败或已精读。

## 下载、阅读与核验

- 三主PDF共 **27页／4,642,879字节**，通过%PDF-、MIME、SHA-256、pdfinfo／pypdf／PyMuPDF三路页数及逐页非空文本检查；27源页总览和20幅原图摘录实际目视检查，源页／裁框／SHA可追溯。
- PRE表I、PRAB附录A/B已读；引用论文未逐篇阅读。20图按正文位置插入，并说明坐标／单位、归一化、趋势、意义和限制。
- MinerU本轮 **零请求**：上轮实测401／A0211令牌过期，无新凭据证据，未重复上传；明确采用本地layout／源页渲染回退。
- Kehoe三份公开文件校验远端MD5与本地SHA；仅目录、README及选定输入／脚本静态核查，没有执行脚本或EPOCH。数据包README加热参数与主文不同、三维输入功率／靶参数口径、二维谱长度约定均留证。
- 本轮只做印刷值算术，没有复跑EPOCH、BO、TraceWin、PICLas或实验；无新增转换靶光核／中子／核素全链、临床或防护验收。

PDF和layout文本按仓库规则仅保留本地，由Git忽略；笔记、原图、检索与核验记录随仓库提交。已重建615篇／9类别索引，pytest通过7项测试（85.23 s）；7个无关旧索引的空格路径包裹按原字节恢复，[保留记录](./research/index_rebuild_preservation.json)。最终验证见下方运行记录。

## 接续重点

恢复IOP同作全文与PRE科学补充；澄清激光靶输入版本／功率能量账，做固定输入三维及真实角能电荷验证。动量晕先解决同相位约定的逐粒子基准、真实RFQ注入和自洽空间电荷，再讨论准直／活化。负氧束先澄清单位、计时和速度坐标，补固定输入及同误差全成本，最后与终端能谱、透过率及样品照射均匀性比较。

## 可追溯记录

[检索范围](./research/discovery_sources.json) · [Crossref](./research/crossref_discovery.json) · [arXiv](./research/arxiv_discovery.json) · [正式候选](./research/formal_candidates.json) · [选定元数据](./research/selected_metadata.json) · [官方版本元数据](./research/formal_and_arxiv_metadata.json) · [预印本正式版／额外访问](./research/additional_access_and_formal_check.json) · [去重与重试恢复](./research/dedup_checks.json) · [未读线索](./research/deferred_candidates.json) · [旧线索刷新](./research/deferred_metadata_refresh.json)

[全文访问](./research/fulltext_access.json) · [补充访问限制](./research/supplement_access.json) · [公开输入静态核查](./research/kehoe_dataset_inspection.json) · [下载汇总](./download_report.json) · [PDF校验](./pdf_validation.json) · [原图溯源](./research/figure_manifest.json) · [印刷值算术](./research/printed_arithmetic.json) · [运行结果](./run_results.json) · [最终核验](./research/verification.json)
