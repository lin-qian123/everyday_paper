# 2026-12-14 每日论文

新增 **1篇12-12最终VOR全文／中文笔记**，台账 **636→637**；原636完成对象保持。本轮补入近期激光靶定常电双层解析研究，无新增预印本。另有1篇输运／燃耗耦合论文未获有效全文，重试 **90→91**，原90对象保持；未运行整队重试。

|论文|材料|实际证据与阅读范围|
|---|---|---|
|Bychenkov、Kovalev：激光照射靶面的定常电双层解析模型|[中文笔记](notes/bychenkov-2026-stationary-double-layer.md) · [最终PDF](pdfs/doublelayer-2026.pdf) · [出版社](https://doi.org/10.1134/S1063780X26602166)|10页、6图、式1–35与结论后的Mora比较；一维定常等温电子云＋有限受热斑能量闭合＋测试离子势降。无新实验或PIC，参考文献只核结构／关键入口|

## 检索与去重

Crossref十主题限定在线日期 **2026-12-13至14**，每主题最多40条，共 **262行／209 DOI**，十查询均一次HTTP200。覆盖激光等离子体、强场QED、HEDP／ICF、PIC／ML、转换靶／伽马、光核中子／核素、辐照／诊疗／防护、核反应材料及诊断；宽泛查询含大量同词异义项，本轮为相关元数据筛选，**不是全部候选全文审阅或穷尽检索**。入库双层论文取自前一日检索候选，发表日12-12，在本轮两日窗口之外；本轮重新核验出版社版本／日期及PDF。

官方arXiv **12类仍为12-11公告**：plasm-ph、acc-ph、comp-ph、optics、ins-det、med-ph、nucl-ex、nucl-th、hep-ph、cond-mat.mtrl-sci、cs.LG、app-ph。全部new／cross／replacement **654行／602 ID**，35分组条数与公告一致、654摘要非空。初始摘要选择器误用不存在的类，得到0个摘要；检查页面后改用p.mathjax并重新获取12类，最终文件及覆盖数只按修正结果。公告未更新，不称12-14新投稿。[解析诊断](research/arxiv_parser_diagnostic.json)。

双层论文按DOI、全量新算NFKC规范化标题、作者与物理场景去重；已有“双层材料靶贝叶斯优化”是另一作品，同题会议摘要不单列为新论文，未核实同作arXiv别名。EAST合成诊断、伴随束流、非平衡量子等离子体及两项相邻计算主题仅保留为未读元数据线索，无PDF请求。[检索范围](research/discovery_sources.json) · [Crossref](research/crossref_discovery.json) · [arXiv](research/arxiv_discovery.json) · [去重](research/dedup_checks.json) · [未读线索](research/deferred_candidates.json)。

## 全文验证与访问缺口

- 已取得双层论文最终PDF **10页／1,351,558字节**，MIME、%PDF签名、SHA-256、pdfinfo／pypdf／PyMuPDF页数和逐页非空文本核对通过。10页原页总览、关键公式原页及6份保留摘录均查看；图1初裁上缘和式32多余上下文已修正后重新打开。保存源坐标／尺度／哈希，覆盖全部6图及临界密度／式32原文，未重绘数据。[PDF验证](pdf_validation.json) · [下载报告](download_report.json) · [源页记录](research/figure_manifest.json)。PDF／layout文本按既有Git规则本地保留。
- MCNP–FISPACT耦合论文 **10.1515/kern-2026-0079**：Crossref在线日12-14，出版社搜索索引显示同题作者／提前发表列表；本轮live列表快照较旧，具体最终版本未核实。官方HTML与PDF均HTTP202、text/html、0字节；旧degruyter.com域名跳转后相同响应。HAL精确题名top5为0；有界题名／DOI检索未得验证同作PDF。**不能把202空响应诊断为订阅或付费限制**，不生成摘要式笔记，不计新增研究。[访问记录](research/kern_access.json) · [备用检索](research/kern_alternate_access.json) · [日期边界](research/kern_discovery_sources.json) · [重试字段／命令检查](research/retry_record_validation.json)。
- MinerU本轮零请求；历史2026-11-30认证401/A0211无恢复证据、未复测，沿用本地提取／原页查看回退。未下载作者代码、未复跑G求根／参数图、PIC或实验。

## 需要关注的科学边界

双层中的逃逸电荷比例δ不同于逃逸能量比例和归一化面电荷σ；总热电子数、逃逸数、受热面积与温度均需独立约束。远处平面电场平台和R=r+cτ有限几何截断不构成三维自洽验证；η热电子／场能口径、电子冷却、再循环和离子加载未闭合。

文中0.8 μm的n_c0印刷2.7×10²¹ cm⁻³，标准定义给1.74196×10²¹；静态单位核算发现a₀和式32系数也受影响，保留原文结果并要求作者输入澄清，未擅改图6。原文20／70 MeV是理论估计，与旧实验两例分别约高2和2.5倍，不称精确验证。两种模型形式比较不等于动态实验确认；没有新增转换靶伽马、光核中子／同位素、剂量或防护验收。[算术输入与数值](research/static_arithmetic.json)。

[本轮条目](research/selected_articles.json) · [运行记录](run_results.json) · [索引保留记录](research/index_rebuild_preservation.json) · [最终验证](research/verification.json)
