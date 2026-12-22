# 每日论文：2026-12-23

新增 **2篇验证全文／中文笔记**，台账 **653→655**，原653个对象保持。两篇为新公告的作者v1；正式来源优先筛查后，两份不可达全文转入精确重试，**99→101**，原99个对象保持。无摘要式入库或整队重试。

| 论文 | 实际版本 | 中文笔记 | 阅读结论 |
| --- | --- | --- | --- |
| [1 Hz激光多物种离子源的逐发波动与漂移](https://arxiv.org/abs/2612.34495v1) | Bachhammer等，12-21提交／12-22公告，15页作者v1，已投稿、期刊版未核 | [连续1300发与局部谱回归](notes/bachhammer-2026-hz-ion-source-fluctuations.md) | 真正连续实验；R²=0.59是局部对数谱、450发分段标定与850点评估，非闭环或全束产额稳定验收 |
| [包含光子统计的确定性辐射反作用模型](https://arxiv.org/abs/2612.32554v1) | Kostyukov、Artemenko，12-19提交／12-22公告，41页作者v1；PDF题页日期12-22 | [矩闭合、光子数与非泊松性](notes/kostyukov-2026-radiation-reaction-photon-statistics.md) | 理论／有限MC对照；平均光子数与方差／二阶累积量精度分开，末页图5图注存在原件截断 |

## 检索与去重

Crossref十主题，online日期12-22至23，每主题相关性前40条，**400行／328 DOI**；QED、HEDP主题各一次429后200。arXiv十三类官方new／cross／replacement为**12-22公告**，**1578行／1458 ID、38组**；逐组实际数与公告数、dt/dd对应及所有摘要非空核对通过。筛查是有界元数据检索，不代表全球穷尽或所有候选全文阅读。

按主DOI／arXiv标识、重新NFKC规范化题名、作者和物理场景去重。离子源不是其引用的2025液体靶旧实验；QED新作专门推导联合能量—光子数矩。九条[延后线索](research/deferred_candidates.json)仅元数据，未请求PDF。见[检索范围](research/discovery_sources.json)、[Crossref](research/crossref_discovery.json)、[arXiv](research/arxiv_discovery.json)、[去重记录](research/dedup_checks.json)。

## 正式全文缺口与版本边界

- [Gabor透镜增强激光质子束聚焦](https://doi.org/10.1103/qtd1-nvhc)：Crossref12-22接受登记，published-online与接受日期相同；未独立确认正式发表／最终VOR。官方accepted页403 HTML95752B、PDF403 HTML95731B、harvest404 JSON52B，无验证全文。
- [DCU保结构PIC大规模并行实现](https://doi.org/10.1360/SSPMA-2026-0467)：Crossrefonline12-22、print11-01，正式记录的PDF链接标VOR，但实际HTTP200为0字节、无MIME／PDF签名；文章页仅3357B应用壳。出版社实际版本与日期未独立核实。

两者HAL精确题名各取前5项，均0；有界网页搜索未找到验证的同作作者全文。新增重试保留原候选和实际失败，不以相近Gabor／保结构旧作替代。见[访问](research/access.json)、[作者稿查询](research/author-fulltext-search.json)、[来源判定](research/source_status_decisions.json)和[重试台账](../../state/daily_retry_candidates.json)。

## 全文与阅读边界

两PDF合计**56页、3986763字节**，HTTP／MIME／PDF签名、SHA-256、file、pdfinfo、pypdf与PyMuPDF独立页数、逐页非空文字通过，见[PDF验证](pdf_validation.json)。pypdf对ions原件报告若干对象指针修复读取警告，15页与其他解析器一致；未重写原PDF。QED末页图5双面板完整可见，但图注末尾超出纸页，缺失部分不可凭空补全；图1时间归一化文字与横轴标注差异保留。

离子源正文／内含补充和4图、QED正文／附录A–C和5图均阅读；参考文献只核结构与关键项。原页图插在对应段落，页码与哈希见[图像清单](research/image_manifest.json)。未取得作者逐发原始数据、回归程序、MC源码或输入；未运行作者模型或新实验。[静态算术](research/static_arithmetic.json)只核印刷数字、单位与定义。

MinerU沿用12-20 HTTP401/A0211认证失效，本轮零请求／零上传；采用本地布局文本和原页视觉核验。PDF与有用TXT依仓库规则本地保存、Git忽略；远端保留笔记、原页和来源／下载记录。

## 应关注的物理问题

离子源应先取得逐发五输入、完整谱响应／饱和、分段拟合窗及触发规则，补严格时间留出、全锥角分布与实际反馈；局部高能谱下降不能直接归因总产额衰退。未测转换靶中子、核反应或临床剂量。

QED应固定发射核、归一化与闭合阶次，补MC统计误差及大χ高阶矩；平均光子数误差小不保证光子方差／二阶阶乘累积量或谱形同精度。线性Compton多光子概率增强是模型／MC结果，不是新实验量子光源验收。

## 完成记录

按规则运行 `python scripts/build_indexes.py`；测试、身份／路径／图像／公式检查见[最终验证](research/verification.json)和[运行结果](run_results.json)。生成器覆盖的无关旧页恢复至本轮前状态，保留用户原有AGENTS修改。内容验证后提交并推送origin/master；实际提交／远端一致性以Git历史与自动化记忆为准。
