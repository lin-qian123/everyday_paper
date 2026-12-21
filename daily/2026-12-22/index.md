# 每日论文：2026-12-22

新增 **2篇经验证全文／中文笔记**，台账 **651→653**：12-21在线的Gamma Flash正式VOR，以及12-18提交、12-21公告的ICF产额比作者v1。原651个完成对象保持。新增1条正式PIC论文全文重试，**98→99**，未作摘要式入库或整队重试。

| 论文 | 版本与日期 | 中文笔记 | 主要阅读结论 |
| --- | --- | --- | --- |
| [Demonstration of a laser-driven nano-size Gamma Flash](https://doi.org/10.1038/s41566-026-02057-0) | Nature Photonics，12-21在线／VOR；26页官方PDF | [厚度分离、吸收谱仪与源属性](notes/pirozhkov-2026-nano-gamma-flash.md) | 实验分离Gamma Flash与韧致辐射；纳米／阿秒／亮度来自模拟，本文模拟全角效率约0.3%，非引言30–40% |
| [Impact of profile effects on yield ratios from shock driven DT³He-gas-filled inertial confinement fusion implosions](https://arxiv.org/abs/2612.30965v1) | 12-18提交、12-21公告；17页作者v1，已投Nuclear Fusion，期刊版未核实 | [反应产额比与流体剖面修正](notes/gatu-johnson-2026-icf-yield-profiles.md) | 既有实验重分析＋1D HYADES后处理；修正多数算例，但73599的D³He仍偏23%，未唯一识别非流体机制 |

## 检索、版本与去重

Crossref十主题按online日期12-21至22、每主题相关性前40条，400行／317 DOI；转换靶、核诊断两查询各一次429后200。有界网页检索另发现Gamma Flash，随后按官方DOI核Crossref，说明前40检索存在覆盖缺口。

arXiv十三类官方new／cross／replacement为**12-21公告**，733行／681 ID、38分组，组数与733条非空摘要核对通过；没有把公告日期写成作者提交日期。九条[延后线索](research/deferred_candidates.json)仅元数据、未请求PDF。不是全球穷尽或所有候选全文精读。

Gamma Flash官网明确Published及Version of record均12-21，Crossref一致；实际PDF首页仍有在线日期占位符、内部题名较短，正文题名／作者／DOI匹配，异常保留。ICF官方作者列表与PDF均7人，网页PDF链接alt少计一人，不依模板文字记作者；arXiv DOI仍标pending registration。见[来源判定](research/source_status_decisions.json)、[检索范围](research/discovery_sources.json)、[Crossref](research/crossref_discovery.json)、[arXiv](research/arxiv_discovery.json)及[去重](research/dedup_checks.json)。

## 全文获取缺口

[A Reduced Two-Dimensional Particle-in-Cell Model for Laser-Driven Electron Acceleration in Underdense Hydrogen Plasma](https://doi.org/10.1134/S1063776126602703)官网及Crossref在线日期12-21；PDF入口HTTP200重定向订阅HTML，296977字节、text/html、无PDF签名。HAL精确标题前5结果为0，有界网页检索未找到可验证同作全文。记录于[访问报告](research/access.json)与[state重试](../../state/daily_retry_candidates.json)，原98条保持，不凭摘要写科学笔记。

## 阅读与验证边界

两PDF共**43页、6365843字节**，HTTP／MIME／PDF签名、SHA、file／pdfinfo、pypdf与PyMuPDF页数及逐页非空文字通过，见[PDF验证](pdf_validation.json)。profiles文字提取保留字体类型不匹配警告，未改原件。科学正文、14幅正文图、10幅Extended Data、5表均阅读；参考文献核结构／关键项。24份未批注原页已视觉检查、按PDF重渲染核像素与SHA，见[图像manifest](research/image_manifest.json)。

Gamma Flash官方[1.92 MB源数据XLSX](research/gamma-source-data.xlsx)取得并检查17个工作表的结构／表头／前7行；[记录](research/source-data-inspection.json)不代表重做全部逐发拟合。eData只取得DSpace前端页面，未取得其完整原始档案、输入或源码；视频／同行评审文件未下载。ICF原始诊断数据、HYADES输出和优化脚本未取得。未运行作者模型或新实验；[静态算术](research/static_arithmetic.json)仅核印刷数字和定义。

MinerU沿用12-20认证401/A0211不可用，本轮零请求／零上传，采用本地提取和原页核对。PDF及有用TXT依现有规则本地保存、Git忽略，远端保留笔记、原页、XLSX和可追溯下载验证记录。

## 应关注的物理问题

1. 伽马闪厚度截距依赖相同前表面、薄靶线性和回流受控；8个宽响应通道反演采用谱族。240 as是窄角高能主子脉冲FWHM，不是整个源的rms宽度；两个功率档的指数不能无限外推。尚无光核中子／同位素、核材料识别或剂量／屏蔽验收。
2. ICF需统一局部、燃烧平均及谱宽温度；图7与图9温度口径不同。剖面修正仍受假定形状和五参数反演约束，DD计数因子及稿件表格差异需作者澄清；剩余偏差不是某一非麦氏机制的唯一证据。

## 完成记录

按规则运行 `python scripts/build_indexes.py`；测试、台账、链接、公式和图像检查见[最终验证](research/verification.json)与[运行结果](run_results.json)。索引构建覆盖的12个无关旧论文页已逐字节恢复，并保留PIC旧链接的空格编码修复。内容验证后提交、推送origin/master；实际提交／远端一致性以Git历史和自动化记忆为准。
