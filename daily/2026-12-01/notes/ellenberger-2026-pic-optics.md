# 四面体网格上的p自适应PIC离子光学：负氧束减速及性能口径

## 0. 论文信息与版本

- 原题：Accurate PIC Simulation of Ion Optics using p-Adaptation on Tetrahedral Meshes。
- 作者：Kim-Sophie Ellenberger、Tobias Ott、Lasse Voigt、Stefanos Fasoulas、Marcel Pfeiffer；斯图加特大学IRS。
- [arXiv:2611.37576v1](https://arxiv.org/abs/2611.37576v1)，2026-11-27首投，11-30分类公告，本轮12-01补读；[实际官方8页PDF](../pdfs/ellenberger-2026-pic-optics.pdf)。未核实同作期刊发表，不能以公告或入库日替代首投日。
- 已读摘要、正文第1–4节、图1–6与声明，参考文献仅核条目；未读取被引PICLas方法论文或运行源码。当前页面无独立科学补充链接。[元数据](../research/formal_and_arxiv_metadata.json)、[校验](../pdf_validation.json)、[原图溯源](../research/figure_manifest.json)。
- MinerU沿用上轮已知认证失效的本地回退，本轮零请求；全文按layout文本与源页复核。证据是作者三维静电PIC设计，实验比较被作者列为未来工作。

## 1. 摘要与引言：原子氧材料试验的上游束流设计

VLEO残余大气中的原子氧会侵蚀材料。作者希望先生成O⁻束，20 keV下进行选择与输运，再减速到约5 eV，经过激光光脱附中性化及磁过滤后照射样品。本论文只模拟减速单元，不是完整材料辐照实验，也不是激光加速离子源。

![图1：负离子束线的设计链](images/ellenberger-2026-pic-optics-fig-01.png)

来源PDF第2页图1，流程图无连续坐标；各阶段标能量20 keV及5 eV。灰色Wien过滤／中性化／磁过滤与样品段属于全束线构想；本文实际求解黑色ion optics对应减速段。图注末句印成“20 keV to 5 keV”，与摘要、正文和图内5 eV冲突，保留为待澄清的千倍单位差。

原设计含50多个带窄间隙弯曲电极，六面体网格场求解收敛／成本受限。作者同时改变了几何表示、网格类型、场求解器与多项式阶数，所以不能把全部收益单独归因于p自适应。

## 2. Numerical Method：几何、PIC循环与弱形式

![图2：简化四面体表面网格](images/ellenberger-2026-pic-optics-fig-02.png)

来源第3页图2，网格几何示意，无尺度轴；中部为施加连续线性电势的减速段，末端双栅用于确定出口能量。作者把离散电极的阶梯电势简化成同轴柱段上的线性变化，因此没有验证完整50电极细节。图注再次写5 keV，与正文5 eV不符。

### 2.1 Leapfrog time discretization

在第n步先解Poisson场并插值到粒子，再踢速度、移位置、沉积电荷，供下一步求场：

$$
\frac{\mathbf v_p^{n+1/2}-\mathbf v_p^{n-1/2}}{\Delta t}
=\frac{q_p}{m_p}\mathbf E_p^n,\quad
\frac{\mathbf x_p^{n+1}-\mathbf x_p^n}{\Delta t}=\mathbf v_p^{n+1/2},
\quad \nabla^2\phi=-\rho/\epsilon_0.
$$

负氧离子的q_p<0；电势能到动能的关系应保留电荷符号。对静电减速，若取氧原子质量约16 u且不计横向能，5 eV对应约7.77 km/s，5 keV则约246 km/s，二者不能互换。这只是单位核算，不是新PIC结果。

### 2.2 Continuous Galerkin field solver with p-adaption

以测试函数Φ乘Poisson方程、积分分部，并令E_N为边界法向电场，可得：

$$
\int_\Omega\nabla\phi\cdot\nabla\Phi\,dV
=\int_\Omega\frac{\rho}{\epsilon_0}\Phi\,dV
-\int_{\partial\Omega_N}E_N\Phi\,dS.
$$

电极为Dirichlet电势边界，其余为Neumann条件。原式(5)同时写∂φ/∂n=n·E=E_N；按通常E=−∇φ，前两者应相反号，而式(6)的负边界项对应E_N=n·E。本笔记指出印刷约定冲突，不能据此断言实际求解器有符号错误。

![图3：局部基函数示意](images/ellenberger-2026-pic-optics-fig-03.png)

来源第4页图3，示意p=1、2、3的Bernstein–Bézier基函数，没有物理量坐标。提高p使固定单元内场变化表达更精细；CG通过共享自由度保持连续。图是一维示意，未给出完整四面体高低阶界面约束算法或具体加阶阈值。

作者在电势／电荷密度梯度大处升阶，平滑区降阶，并称能量守恒在Δt→0极限成立；这不是有限步长下已测到零能量误差，更不是所有PIC算法自动守恒。

## 3. Results：速度分布、局部阶数与运行时间

### 3.1 Effect of uniform polynomial order

![图4：出口附近横向速度计数](images/ellenberger-2026-pic-optics-fig-04.png)

来源第5页图4。横轴v_x／m s⁻¹，纵轴Count/10⁴，为计数直方图而非归一概率密度或透过率。p=1曲线过平且宽；p≥2与自适应曲线集中在零附近，p=3、4更接近。p=2的峰值仍有可见差异，论文没有给出范数误差、独立解析解或误差棒，宜称“分布接近／阶数趋势”，不能称已证明所有束参量收敛。

作者报告p=1、2、3、4耗时分别24 min、2 h、5 h、15 h；缺少统一硬件／核数、自由度、粒子数、时间步及精度目标的完整表，因此不能据此预测任意PIC成本。

### 3.2 p-adapted simulation

![图5：局部阶数分布](images/ellenberger-2026-pic-optics-fig-05.png)

来源第6页图5，x、y单位m，色标p=1–4，无量纲。轴附近及入口过渡使用高阶，周边部分区域低阶；锯齿边缘据作者解释来自切片未沿四面体面。此图显示一次选定分布，不证明加阶阈值或网格对最优成本的稳定性。

自适应耗时约5 h，对照p=4为15 h。按这些印刷数值：

$$
T_{adapt}/T_4=1/3,\qquad
1-T_{adapt}/T_4=2/3\simeq66.7\%,\qquad
T_4/T_{adapt}=3.
$$

所以“剩余约33%耗时”或“减少约67%”与给出的小时数一致；摘要、结果和结论反复写“减少33%”，口径存在冲突。笔记不替作者悄改性能结论；无原始计时不能判断是百分比还是小时数出错。更值得比较的是满足应用误差的p=2／3或自适应方案，不能只选最昂贵的p=4作普适基线。

![图6：电势背景与减速后的粒子束](images/ellenberger-2026-pic-optics-fig-06.png)

来源第7页图6，x、y为m，背景电势Φ为kV，粒子速度色标为m/s。出口粒子减速后，空间电荷导致明显横向扩展，说明场数值趋稳不等于束流品质达标。正文称沿飞行方向v_y，图上标v_x且轴线为x；图4又以v_x指横向分量，坐标定义存在冲突，不能直接用两图同名分量计算发射度。图不提供终端能谱宽度、透过率或样品面均匀性。

## 4. Summary and Outlook：可借鉴的是验证方法

作者计划以后与束线测量比较并扩展其他部件，本轮没有实验验收。对材料辐照束线，可借鉴复杂几何下提高局部场表示精度的思路；迁移到激光PIC、光核输运或脉冲高电荷束前，需补足网格／时间步／PPC联合收敛和有限步长能量账。

下一步优先索取固定几何、电势／电流、初始相空间、粒子权重、求解容差和加阶指标，先澄清5 eV／5 keV、33%及坐标符号，再比较同误差全成本，最后以真实透过率、终端能谱和照射均匀性验证。[本轮算术记录](../research/printed_arithmetic.json)仅重算印刷量，没有复跑PICLas，也没有完成材料损伤或防护验证。
