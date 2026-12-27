# 2026-12-28 每日论文

新增 **3 篇**，台账 **664 → 667**，待取全文 **108 条不变**。今天的两篇实验论文分别从飞行时间和脉冲形状判断中子信号，另有一篇数值论文研究如何在 PIC 中分辨微弱扰动。

| 建议阅读顺序 | 原文及所读版本 | 中文笔记 | 平台 / 专业 |
| --- | --- | --- | --- |
| 1. 钨靶光中子与锂六监测器 | [Chuprakov 等](https://doi.org/10.32523/2616-6836-2026-157-4-147-155)，12-25 正式版，9 页 | [图 1 与图 8 的飞行距离、吸收谷复算](notes/chuprakov-2026-iren-li6-tof.md) | 5 / 10 |
| 2. 微型光纤快中子探头 | [Dupont-Bembinoff 等](https://doi.org/10.1038/s41598-026-84884-3)，12-21 在线，[EPFL 在刊稿](https://infoscience.epfl.ch/entities/publication/aeb02cdf-0c6f-4643-ba6d-282fa1bcdc08)，32 页 | [从光损、粒子门到停堆验证](notes/dupont-bembinoff-2026-moss-fast-neutrons.md) | 7 / 9 |
| 3. 静电 VR-PIC 降噪 | [Windhab 等，JCP 571, 115637](https://doi.org/10.1016/j.jcp.2026.115637)，[12-23 作者 v2](https://arxiv.org/abs/2602.15041v2)，35 页 | [权重修正、算力复算与源码核对](notes/windhab-2026-vr-pic.md) | 8 / 9 |

两项主观评分各满 10 分，用于本库阅读排序。JCP 卷期为 2027 年 2 月，在线首发日期未核实。台账日期对应所读作者稿更新日，保留期刊 DOI 和同作 arXiv 别名。

## 三个值得复核的数字

1. **飞行距离影响能标。** IREN 直线加速器电子束打钨合金靶，经韧致辐射和光核反应出中子。图 1 监测器在 33 m，图 8 按 30 m 换算。相同飞行时间下，33 m 推算能量高 21%。吸收谷可辨，绝对通量、零点和实际有效距离仍需核实。
2. **约 75 cps 的含义。** 用 0.94 cps/W 乘 80 W 得到 0.32 mm³ 探头的估计计数率。和裂变室比较时在 10 W 归一。换管后调过门，达到更高通量的直线延伸是预测。两项实验均未测得激光转换靶的逐发绝对产额。
3. **约一万倍的比较条件。** VR-PIC 表 1 中 1% 初始扰动下，每次耗时由 0.18 s 增至 0.53 s，但作者比较的独立样本数由 300 万降至 100。此结论限于指定的弱扰动静电算例。电磁、强场和高能尾部精度未验证。

## 检索与去重

- [Crossref 检索式及有序命中](research/crossref_discovery.json)覆盖激光等离子体、强场 QED、高能量密度、PIC、机器学习、转换靶、光核与同位素、辐照诊疗、材料防护和诊断。12-27 至 12-28 先做十组主题查询，244 行、206 个 DOI。12-18 至 12-28 再按十六组期刊题名回溯，522 行、438 个 DOI。每组最多 40 条，两轮合并 640 个 DOI，按相关性筛选，未穷尽全部期刊。
- [arXiv 比对](research/arxiv_comparison.json)共 13 类、37 组、618 行、569 个 ID。仍显示 12-25 公告，分组数量、顺序、ID、题名和摘要与[上次保存的清单](../2026-12-26/research/arxiv_discovery.json)相符。VR-PIC 来自[前次保留的线索](../2026-12-26/research/deferred_candidates.json)，本次核实期刊标识和修订全文后补入。
- [去重记录](research/dedup_checks.json)核对 DOI、同作别名、规范题名、网址、已有哈希、作者与场景。已收录的 Gamma Flash、双探针、低相干热电子和泡沫靶 DLA 工作均未重复计数。老台账与待取队列原有一条交集未改动。
- [来源及版本](research/sources.json)记录光纤论文的 [Nature / Springer 503](research/fiber_publisher_attempts.json) 和 [EPFL 下载页 405](research/fiber_epfl_attempts.json)。公开馆藏接口给出的 PDF 与 EPFL 原始附件大小和 MD5 均一致，无需入重试队列。没有批量重试旧条目。

## 复核材料

3 份 PDF 共 76 页，13,606,671 字节。签名、类型、独立下载 SHA-256、三种页数读取及逐页文本已核。按本库约定，PDF 和布局文本保留在本地。MinerU 先前认证已失效，本次未上传。光纤稿部分文本提取有重字，系统 file 报 30 页，页树及实际渲染均为 32 页，末页只有刊头页脚。VR-PIC 有字体嵌入警告。关键式、图和表以原页为准。

主文共 51 幅编号图、5 张表、2 段算法，附 46 份原图表摘录。参考文献选查，未取独立补充文件和原始实验数据，未复跑作者实验或模拟。VR-PIC 另做了一处公开 CUDA 实现的静态核对。

[全文验证](pdf_validation.json) · [图源与哈希](research/figure_manifest.json) · [算术复核](research/static_arithmetic.json) · [索引保护](research/index_rebuild_preservation.json) · [验证结果](research/verification.json) · [运行汇总](run_results.json)
