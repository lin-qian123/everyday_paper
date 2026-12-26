# 2026-12-27 每日论文

新增 **2 篇期刊正式版**，台账从 662 增至 **664**。两篇均为近期回溯补录，按在线发表日登记，卷期年均为 2027 年。今天从探测端看两个问题。未知中子谱会怎样影响计数？电子束打钽靶产生的韧致辐射，会让硅探测器的哪部分漏电流增长？

| 推荐顺序和原文 | 日期与版本 | 中文笔记 | 先看哪里 |
| --- | --- | --- | --- |
| 1. [Chung 等，硅 PIN 辐照](https://doi.org/10.3390/electronics0004776162) | 12-22，Electronics 16(1), 1，12 页 | [转换靶、剂量和漏电分解](notes/chung-2026-pin-bremsstrahlung-leakage.md) | 图 4 看实测增量的面积标度，图 6 和表 2 区分边缘占总量与占增量 |
| 2. [Wang 等，LHENA 氦三阵列](https://doi.org/10.3390/particles0004767882) | 12-24，Particles 10(1), 2，8 页 | [壁效应、环半径和平坦响应](notes/wang-2026-lhena-neutron-array.md) | 表 1 看各管一致性，图 4b 看 Geant4 整机预测 |

按本库两项主观评分，硅 PIN 和 LHENA 的平台影响力均为 6/10，专业相似度均为 9/10。两篇分别直接涉及转换靶辐照、核诊断与响应建模。评分用于阅读排序，不代表期刊 JIF 数值。

## 对束流和核诊断的启发

**先明确剂量介质。** 常规 7.5 MeV 电子束打钽靶，约 7 MeV 是光子谱端点，10 kGy 是表贴丙氨酸剂量计读数，未换算为硅吸收剂量。在 −10 V 读出时，小芯片的边缘漏电占比由照前 65% 降到照后 29%，但边缘只占新增漏电约 11.5%。后者来自两种尺寸的几何分解。把它用作电离效应贡献上限，还需面积项受电离影响可忽略、边缘两种损伤不互相抵消。

**再明确效率分母。** LHENA 用内外圈贡献相互补偿，在扫描至 3 MeV 的能区内得到约 25.2% 的模拟平均效率。作者对 21 根实物管逐支测试，计数的管间相对标准差为 0.45%。该值不能给整阵列效率定误差。对于脉冲光中子场，还需核对能谱尾部、方向、慢化时间和 γ 闪光恢复。两篇都没有给出激光驱动转换靶到探测器的完整产额标定。

## 检索、版本与去重

- 对 12-26 至 12-27 在线记录做十组 Crossref 主题查询，每组最多 40 条，得到 328 行、275 个 DOI。再按十组题名回溯 12-18 至 12-27 的期刊论文，每组最多 35 条，得到 282 行、247 个 DOI。两轮合并 **518 个不同 DOI**。按相关性有界筛选，未逐篇阅读全文。[检索式与有序命中](research/crossref_discovery.json)
- arXiv 十三个分类仍显示 12-25 公告。37 组计数和摘要核对通过，618 行、569 个 ID，逐类顺序、ID、题名和摘要均与[昨日快照](../2026-12-26/research/arxiv_discovery.json)相同，未重复保存清单或加入预印本。[覆盖与比对](research/discovery_sources.json)
- 排除已收的 Gamma Flash、微通道质子加速和同步 X 射线／中子双探针论文。新作核对 DOI、同作别名、NFKC 题名、来源、作者和物理场景，原 662 条完成记录不变。[去重检查](research/dedup_checks.json)
- 两份 MDPI 普通 PDF 路径在本地请求时均返回 403，出版社公开资源站提供了完整正式 PDF。LHENA 的 PDF 页眉、页脚卷号印为 1，采用官网与 Crossref 一致的第 10 卷，保留原件。图 2b 的实际坐标及壁效应图文差异见笔记。[出版元数据](research/publisher_metadata.json) · [访问记录](research/access.json)

## 待取得全文

[氙激光等离子体 EUV 虚拟探测器](https://doi.org/10.1088/1361-6501/aecfa4)的 IOP 页面已确认 12-16 接受、12-24 发表。PDF 入口返回 HTTP 200、197020 字节订阅 HTML，无 PDF 签名。HAL 精确题名查询为零，Unpaywall 辅助函数未返回网址，网页筛查未取得经验证的同作全文。仅加入[重试台账](../../state/daily_retry_candidates.json)，**107 → 108**，原队列未重试。未根据摘要撰写科学笔记。[失败记录](euv.download.json) · [作者稿检索](research/euv_author_search.json)

## 验证与可复查材料

两份 PDF 共 20 页、1,731,488 字节。校验来源、类型、签名、独立下载 SHA-256、三种页数读取和逐页文本。按项目约定，PDF 及布局文本留在本地，跟踪中文笔记、10 张图表原页及证据记录。已读正文、10 图、4 表与数据声明，参考文献选查。MinerU 上次认证过期，本次未上传，采用本地提取和原页目检。仅按印刷数据复核算术，未取得原始样本或复跑模拟和实验。

[运行汇总](run_results.json) · [全文验证](pdf_validation.json) · [PIN 原页](research/pin_image_manifest.json) · [LHENA 原页](research/lhena_image_manifest.json) · [数值复核](research/static_arithmetic.json) · [索引保护](research/index_rebuild_preservation.json) · [验证汇总](research/verification.json)
