# 2026-12-29 每日论文

今天新增 **3 篇期刊正式版**，均于 12 月 28 日上线，台账 **667 → 670**。另有 1 篇已有预印本补齐正式发表信息，2 篇未取得全文，重试队列 **108 → 110**。

| 阅读顺序 | 正式版与本地全文 | 中文笔记 | 平台 / 专业 |
| --- | --- | --- | --- |
| 1. 飞行焦点与电离注入 | [Zheng 等，HPL 14, e130](https://doi.org/10.1017/hpl.2026.10216) · [12 页](pdfs/focus.pdf) | [怎样把电子留在强加速相位](notes/zheng-2026-flying-focus-injection.md) | 8 / 10 |
| 2. 含硼非晶丝环氧板 | [Noh 等，AMM 71, 1121](https://doi.org/10.24425/amm.2026.7736) · [5 页](pdfs/wire.pdf) | [5 mm 板的镉差计数与力学对照](notes/noh-2026-wire-thermal-neutrons.md) | 5 / 8 |
| 3. 氧化钆弥散强化钢 | [Kim 等，AMM 71, 1095](https://doi.org/10.24425/amm.2026.7707) · [4 页](pdfs/steel.pdf) | [热轧成形、组织与高温屈服](notes/kim-2026-gadolinia-ods-steel.md) | 5 / 7 |

两项主观评分各满 10 分，仅供库内排序。页数链接指向本地 PDF，在线阅读请用论文 DOI。

## 三个数字的适用条件

- **2.90 GeV** 是准三维 FBPIC 的束团中心能量。图 6 在末态选取归一化纵向动量大于 4500 的电子，所报束荷为 11.68 pC。式（6）按 800 nm、15 fs 和 4 × 10¹⁸ cm⁻³ 复算后移距离约 9.23 mm，正文及图 4 采用 9.84 mm，输入细节待核。
- **90.6%** 是 308 K 热中子标准场下的计数衰减率。基准 88.4%，增加 2.2 个百分点，相当于剩余透射计数相对减少约 19%。表 4 写 3 wt.% B，正文写 3 wt.% B₄C，尚不能据此确定硼面密度。
- **2.10 倍** 是 700 ℃ 时含锆氧化钆钢与商用 316L 的屈服强度之比。作者未测钢板透射率。两篇材料研究均未给出激光混合辐射场中的剂量降幅。

## 已有论文和待取全文

- [TeV 再生级联的旧笔记](<../2026-07-11/notes/Chaojie Zhang and Chan Joshi - 2026 - TeV Electron Beams from Plasma Acceleration.md>)保留 arXiv v1。[APS](https://journals.aps.org/pre/abstract/10.1103/h8zp-n81h)已列出 Physical Review E 114, 065208，12-02 接收，12-28 发表。全文接口 401，仅核实[出版信息](research/sources.json)，不重复计数。
- [分幅相机时间标定](https://doi.org/10.1063/5.0349847)已列入 [RSI 第 97 卷第 12 期](https://pubs.aip.org/aip/rsi/issue/97/12)。[官方 PDF 请求](research/camera_access.json)返回 403 HTML，5229 字节。HAL 精确题名无结果，OpenAlex 请求 404，Unpaywall 辅助查询未返回链接。
- [SILEX-II 近临界气靶辐射源与剂量](https://doi.org/10.1016/j.radphyschem.2026.114211)属于 12 月卷期，在线首发日未核实。与 [SSRN 作者稿](https://doi.org/10.2139/ssrn.5955962)题名及八位作者一致。期刊和 SSRN 各下载路径均返回 [403 HTML](research/gas_access.json)，合并为一条待取记录。未为两项失败写科学笔记，未批量重试历史条目。

## 检索与验证

[Crossref 有界检索](research/crossref_discovery.json)按在线日期筛选，每组最多 40 条。12-28 至 12-29 的十组主题查询返回 400 行、309 个 DOI，12-21 至 12-29 的十六组期刊题名查询返回 522 行、432 个 DOI，合并 706 个 DOI。覆盖激光等离子体、强场 QED、高能量密度、PIC、机器学习、转换靶、光核与中子、同位素、辐照诊疗、材料防护和诊断。另按题名核对了 SILEX-II 的期刊与仓储版本。检索未穷尽所有期刊。

[arXiv 13 类](research/arxiv_comparison.json)仍显示 12-25 公告，37 组、618 行、569 个独立 ID，分组数量和逐类 ID、题名、摘要与[前次快照](../2026-12-26/research/arxiv_discovery.json)相符。[去重记录](research/dedup_checks.json)包含 DOI、同作别名、规范题名、链接、可用哈希和相近研究场景。原有一项台账与重试交集保留。

3 份 PDF 共 21 页、20,234,496 字节。两篇 AMM 独立下载哈希一致。剑桥文件含动态下载时间，逐页比较只有页脚时间文本不同，去掉底部 18 pt 后两次渲染的像素完全相同。MinerU 之前认证失效，本次未配置可用的命令或令牌，用本地文本和原页图表相互核对。按库约定，PDF 与布局文本仅保存在本地。原文 13 幅图、6 张表均有摘录。未取得原始事件数据，未复跑实验或模拟。

[下载和页数校验](pdf_validation.json) · [图表来源](research/figure_manifest.json) · [复算脚本](research/check_numbers.py) · [复算结果](research/static_arithmetic.json) · [索引保护](research/index_rebuild_preservation.json) · [检查结果](research/verification.json) · [运行汇总](run_results.json)
