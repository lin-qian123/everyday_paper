# 每日论文：2026-12-21

本轮新增 **2篇经验证作者预印本全文／中文结构化笔记**，台账 **649→651**：12-17提交的IFE v1与12-17修订的辛网络v2，均属12-18公告，本次为周末后补读。没有将补读日期写成新发表日期。两篇12-20正式VOR候选未取得有效PDF，新增重试 **96→98**，不写摘要式笔记。

| 论文 | 实际版本与日期 | 中文笔记 | 本轮重点 |
| --- | --- | --- | --- |
| [Optimization of direct-drive implosions for economically feasible IFE systems](https://arxiv.org/abs/2612.28424v1) | 12-17提交、12-18公告；45页v1，期刊未核实 | [IFE靶／脉冲优化、稳定性与经济模型](notes/morozov-2026-direct-drive-ife-optimization.md) | 354为阈值10原始一维增益；两种绝热线定义的扫描最高修正增益154／257、最佳阈值不同；电价为条件模型 |
| [Symplectic neural network surrogate modeling of nonlinear magnetic elements for particle tracking](https://arxiv.org/abs/2612.17892v2) | 12-11首投、12-17修订、12-18 replacement；8页v2，期刊未核实 | [辛结构磁元件代理与千圈跟踪](notes/li-2026-sympnet-magnet-tracking.md) | 结构辛性不替代物理／长期误差测试；四维映射、ftable标签与两初始条件；100粒子较慢，5000粒子约5.73倍 |

## 检索与去重

- Crossref十主题，online窗口12-20至12-21、每题相关性前40条，共359行／231 DOI；五个主题各一次429、第二次200。正式来源优先检查OpenMC聚变中子学与ITER垂直中子相机，其余相关正式元数据线索继续延后。
- 官方arXiv十三类new／cross／replacement仍为12-18公告，共810行／770 ID、35组及810条非空摘要核对。初次分组选择器错取前一个标题，已按每个dl内部h3重取并计数通过；没有把选择器差错解释成公告变化。
- 标题、DOI、arXiv及台账显式同作别名去重；原649完成对象保持。辛网络官方v2为四位作者，部分搜索／INSPIRE缓存仍列v1六位作者，本次按实际v2首页与元数据入库。
- 本轮有界检索不等于全球穷尽或全部候选全文精读。九条[延后线索](research/deferred_candidates.json)只查元数据、未请求PDF；没有整队重试或重开既有阻塞工作。
- 证据：[检索范围](research/discovery_sources.json)、[Crossref](research/crossref_discovery.json)、[arXiv](research/arxiv_discovery.json)、[来源／版本判定](research/source_status_decisions.json)、[去重核验](research/dedup_checks.json)。

## 正式候选全文缺口

[Modern Monte Carlo Neutronics Modelling of Fusion Facilities Using OpenMC](https://doi.org/10.1134/S1063780X26601987)与[Vertical Neutron Camera for Measurement of ITER Neutron Source Profile and Fusion Power Density](https://doi.org/10.1134/S1063780X26601975)的官网在线日期均为12-20，与Crossref一致。PDF入口均HTTP200重定向订阅HTML，分别334722／388412字节、无PDF签名；HAL精确标题各前5结果为0，有界网页检索未找到经验证同作全文。见[访问记录](research/formal_access.json)。不能把旧会议摘要、其他中子相机论文或“200”状态当作取得这两篇全文。

两条失败新增至[state重试台账](../../state/daily_retry_candidates.json)，原96对象未变；等待合法有效全文后再读，不反复自动探测整队。

## 全文核验与阅读边界

两PDF共 **53页、2831028字节**；官方HTTP200／application/pdf、PDF签名、SHA-256、file／pdfinfo、pypdf与PyMuPDF独立页数及逐页非空文字通过，见[核验报告](pdf_validation.json)。原文32图、6表和IFE附录A–D均按科学正文顺序阅读；参考文献只核结构和关键来源。30份未批注原页摘录已视觉检查，并核来源像素／SHA，见[图像manifest](research/image_manifest.json)与[最终核验](research/verification.json)。

MinerU12-20刚返回认证401/A0211，本轮不重复探测，零请求／零上传，采用本地提取与原页视觉核对。原始PDF、提取TXT依既有规则保存本地 `pdfs/` 并由Git忽略；远端提交笔记、原页及可追溯下载／验证记录，克隆后可依官方链接和SHA重新取得PDF。

没有取得IFE修改版程序、输入或可得性声明所称独立补充数据，也没有取得辛网络训练数据、权重、场图／服务代码。未运行作者流体、优化、经济扫描、ELEGANT、网络训练或实验；[静态算术](research/static_arithmetic.json)只检查印刷数字和公式关系。

## 应关注的物理边界

1. **IFE：**软IFAR惩罚不是多维稳定性约束；高燃耗分支不总是最高增益分支。OMEGA经验修正移到大靶属于外推，154与257的差异说明绝热线定义敏感。175美元/MWh以未来效率、靶价、氚增殖和90%利用率等为前提，不是商业／工程验收。
2. **辛网络：**结构辛性限正确正则坐标下的保守四维映射，仍需查δ、端场／矢势和归一化。简化FODO调谐差约10⁻⁵，wiggler替换为3×10⁻⁴–1.3×10⁻³；不能混用。计时只覆盖指定CPU、批量、1000圈，未含完整训练成本。

本轮没有新增转换靶γ／光核中子／同位素、临床剂量或防护全链实验验证。

## 完成记录

按规则运行 `python scripts/build_indexes.py`，相关测试、链接／数学块／图像与台账检查记录于[运行结果](run_results.json)。内容核验后提交并推送origin/master；实际提交与远端一致性以Git历史和自动化记忆为准。
