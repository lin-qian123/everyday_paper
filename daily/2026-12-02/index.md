# 每日论文：2026-12-02

本轮新增 **2篇经全文核验的中文笔记**：1篇12-01正式VOR、1篇11-27首投/12-01公告作者v1。台账 **615→617**；旧XRD论文仅原位关联接收登记DOI，不重复计数，另614个旧完成对象保持。新增1条AIP全文失败，更新1条有新正式元数据的APS旧重试，队列 **83→84**，其余82个旧重试对象保持。

| 论文与实际版本 | 方法与重点 | 笔记/PDF | 证据边界 |
| --- | --- | --- | --- |
| [含硼铜柔性屏蔽泥](https://doi.org/10.3389/fnuen.2026.1990209)，Frontiers最终VOR，14页 | PUR-1/AmBe活化谱、TLD、MOSFET及MCNP；热场热通量约降十倍但光子剂量约升15% | [中文笔记](./notes/poon-2026-shield.md) · [PDF](./pdfs/poon-2026-shield.pdf) | 快场28%快通量降低依赖同位置空气MCNP对照；无同位置快场器件实测，不能视作激光源防护验收 |
| [自适应核PINN电子谱反演](https://arxiv.org/abs/2611.38198v1)，作者v1，19页 | 双网、Fourier表示、合成三峰/噪声/稀疏测试，RADAN主窗口与全波形24点衰减谱比较 | [中文笔记](./notes/kozhevnikov-2026-pinn.md) · [PDF](./pdfs/kozhevnikov-2026-pinn.pdf) | 与旧方法/二极管证据连续，不是独立实验复现；谱/核不唯一，厚度单位、指标定义与宽度口径待核清 |

## 去重与原位维护

- [既有Millot XRD论文](../2026-06-29/notes/Marius%20Millot%20et%20al.%20-%202026%20-%20Data%20analysis%20methods%20for%20powder%20x-ray%20diffraction%20intensity%20under%20laser-driven%20dynamic%20compression%20at%20Omega%20and%20NIF%20laser%20facilities.md)与新DOI **10.1103/84xg-k36b**题名、四作者和摘要身份一致。Crossref接收/online均12-01、只有am许可且无卷页；官方accepted页403/harvest404，**不认定最终VOR已发表**。保留原arXiv主DOI、6月首投日、PDF及科学笔记来源，仅追加身份/接收登记边界，不重读冒充新全文。
- PINN与8月2608.11628共享双网思路，新增ID本篇加入Fourier表示、合成扫描和不同真空二极管场景；RADAN实验又与9月2609.34350重叠。作为方法后续文献入库，明确数据/方法连续性，不累计为独立实验。旧谱占比与2 ns脉宽不搬入本篇3 ns口径。
- 按主DOI/别名、规范化标题、arXiv、URL、作者、摘要及物理场景核对；[去重记录](./research/dedup_checks.json)。

## 全文限制与重试

- [Ni等双激光变密度靶X射线，10.1063/5.0344679](https://doi.org/10.1063/5.0344679)：Crossref登记12-01、官方链接PDF **403 HTML，5,696字节**，文章页403；HAL精确标题前5为0，有界网页检索未核实同作作者PDF。新增重试，未写摘要式全文笔记；出版社发表日期仅有Crossref登记，未独立核实。
- 旧[薄膜相互作用10.1103/3dkl-vphp](https://doi.org/10.1103/3dkl-vphp)出现PRE114(6)最终版登记，Crossref在线12-01，接收仍11-05；这一新证据触发一次复查。文章页403、harvest **401 JSON，57字节**，没有取得PDF。原位更新同一重试及元数据证据，未重复建项，未整队探测。
- Poon网页提到article/supplementary material但本轮未见独立科学补充下载锚点；两篇都没有新取得/核验公开输入代码或原始数据集。声明可询问作者不等于数据已公开读过。

## 检索覆盖

Crossref十主题，online日期 **12-01至12-02**，每主题相关性前40，最终 **400行/327 DOI**；laser-plasma、beam-applications、target-diagnostics初次429，顺序有界重试后均200。宽泛匹配包含医学/工业激光等无关结果，不能称穷尽检索。

直接刷新官方arXiv十分类，最新公告 **12-01**，包含new、cross-list、replacement所有组，共 **1,194行/1,144 ID**；每组解析数与公告总数一致。初始分组标题取到前一组，已按各自enclosing dl内h3修正后刷新最终快照，没有把日期标题当作new组名称。

ALEPH高对比RPA、单点质子FLASH bolus、重联/磁场输运/层析/RL等只列元数据未读线索；旧活化24653、热层27760、W截面36107未重复探测。检索范围与入库/未读/失败状态分开记录。

## 核验与接续

两主PDF共 **33页/8,178,922字节**，文件签名/MIME/SHA-256、pdfinfo/pypdf/PyMuPDF三路页数及逐页文本通过；33页源页总览、12幅保留原图摘录已目视，最终裁图包含完整坐标/图例并与源PDF像素核对。两篇正文图表均已读，引用论文仅核参考结构。

MinerU本轮零请求，历史11-30实际401/A0211未复测，明确本地提取/渲染回退。只核算印刷标量比值，没有复跑MCNP、SAND-II、PINN或实验；本轮不新增激光转换靶产额、光核核素、临床或防护全链验收。

PDF/layout按仓库规则保留本地、Git忽略；中文笔记、12原图、来源/核验记录随仓库提交。索引重建为 **617篇/9类别**，7项测试通过（2.58 s）；最终链接/暂存文件审计见[核验记录](./research/verification.json)。

617是目录台账条目数，不代表历史所有条目都有全文：旧JCP 10.1016/j.jcp.2026.114707的PDF路径为空，原有重试继续保留，本轮没有把这一历史缺口当作新重复作品删除。

接续优先恢复AIP/PRE全文并核实接收/发表边界；屏蔽需同位置空气器件对照及完整混合场源项，PINN需原始衰减数据/核约束/独立真值谱、单位与指标定义。对未读线索不宣称已作科学评估。

## 可追溯记录

[检索范围](./research/discovery_sources.json) · [Crossref](./research/crossref_discovery.json) · [arXiv](./research/arxiv_discovery.json) · [正式候选](./research/formal_candidates.json) · [来源元数据](./research/source_metadata.json) · [原位关联](./research/existing_work_metadata.json) · [去重](./research/dedup_checks.json) · [未读线索](./research/deferred_candidates.json)

[全文访问](./research/fulltext_access.json) · [额外访问/正式版查询](./research/additional_access.json) · [下载汇总](./download_report.json) · [PDF校验](./pdf_validation.json) · [原图溯源](./research/figure_manifest.json) · [算术核对](./research/printed_arithmetic.json) · [运行结果](./run_results.json) · [索引保留](./research/index_rebuild_preservation.json) · [最终核验](./research/verification.json)
