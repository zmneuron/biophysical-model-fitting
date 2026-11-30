# 生物物理模型拟合算法的主要优势

总画布含七个可单独导航的画框。六张分图共整理 22 项代表拟合方法和 13 项补充方法或验证设计。每项均列出主要优势、适用场景及论文编号。示意曲线用于说明原理。图中的 R 编号链接到文献卡，卡内可查原文、图表位置及验证条件。

**[下载完整 Excalidraw 画布](https://github.com/zmneuron/biophysical-model-fitting/releases/download/v2026.11.30/fitting-algorithm-atlas.excalidraw)** · [浏览画布源文件](fitting-algorithm-atlas.excalidraw) · [查看选型总览](00-atlas.png) · [编辑总览单图](00-atlas.excalidraw)

| 研究问题 | PNG 预览 | 可编辑单图 |
|---|---|---|
| 损失能够分段计算，或模拟器能给出可靠梯度时，怎样高效估参？ | [分步估计、约束与梯度](01-local.png) | [Excalidraw](01-local.excalidraw) |
| 放电阈值使误差不光滑，或不同起点落入不同局部最优时，怎样搜索？ | [无梯度与多峰搜索](02-global.png) | [Excalidraw](02-global.excalidraw) |
| 电生理指标相互牵制，或每次运行都很慢时，怎样用好有限预算？ | [多目标与昂贵模拟](03-budget.png) | [Excalidraw](03-budget.excalidraw) |
| 除了一个最优解，还需要解释试次变异、隐藏过程或参数不确定性时，怎样估计？ | [随机观测、隐状态与后验](04-inference.png) | [Excalidraw](04-inference.excalidraw) |
| 正式优化之前，哪些参数、仿真精度和刺激最值得投入？ | [覆盖参数空间与设计实验](05-design.png) | [Excalidraw](05-design.excalidraw) |
| 实验能约束哪些参数，已经拟合的模型又能预测什么？ | [动态反演、可辨识性与独立检验](06-validation.png) | [Excalidraw](06-validation.excalidraw) |

## 分步估计、约束与梯度

![分步估计、约束与梯度。用同一细胞的新注入电流检验预测，分别报告阈下电压误差与放电时序。](01-local.png)

| 方法或检验设计 | 主要优势或实测示例 | 适用情形与出处 |
|---|---|---|
| GLIF 分步回归 | 先用阈下响应约束膜参数，再用放电记录估计阈值，便于解释每一步。 | 阶跃与噪声电流 · [R104](../.agents/skills/biophysical-model-fitting/references/papers/R104.md) |
| 多起点 L-BFGS-B | 在参数上下界内利用梯度和有限记忆近似曲率，适合平滑似然。 | 突触后电流峰值 · [R143](../.agents/skills/biophysical-model-fitting/references/papers/R143.md) |
| 序列二次规划（SQP） | 每步近似有约束问题，可把生理约束直接纳入连续参数估计。 | 小脑高尔基细胞 · [R128](../.agents/skills/biophysical-model-fitting/references/papers/R128.md) |
| COBYLA 分时窗搜索 | 用局部线性近似处理约束，难以求导时仍可依次调整不同时窗的输入。 | 诱发场波形 · [R119](../.agents/skills/biophysical-model-fitting/references/papers/R119.md) |
| 可微模拟与梯度下降 | 沿模拟轨迹反向求导，一次反传可获得许多电导的更新方向。 | 多室模型电流钳 · [R57](../.agents/skills/biophysical-model-fitting/references/papers/R57.md) |
| 怎样检验分步拟合？ | 用 noise 1 估参，再预测 noise 2。GLIF1 在 10 ms 窗下的归一化解释方差中位数为 70.2%。 | 645 个可拟合 GLIF1 的细胞 · [R104](../.agents/skills/biophysical-model-fitting/references/papers/R104.md) |

用同一细胞的新注入电流检验预测，分别报告阈下电压误差与放电时序。 [编辑本图](01-local.excalidraw)

## 无梯度与多峰搜索

![无梯度与多峰搜索。保留多次启动得到的候选参数，并在相同模拟次数下比较各项生理误差。](02-global.png)

| 方法或检验设计 | 主要优势或实测示例 | 适用情形与出处 |
|---|---|---|
| CMA-ES | 按优良解更新采样协方差，能沿彼此补偿的连续参数方向搜索。 | 海马 CA1 电导与放电特征 · [R107](../.agents/skills/biophysical-model-fitting/references/papers/R107.md) |
| 差分进化＋Nelder–Mead | 先用种群差向量寻找较好的区域，再用单纯形细化，无需梯度。 | 小脑点神经元电生理 · [R96](../.agents/skills/biophysical-model-fitting/references/papers/R96.md) |
| 粒子群优化（PSO） | 粒子共享有利位置，可并行评价难以求导的脉冲时刻重合指标。 | 波动电流下的放电时刻 · [R100](../.agents/skills/biophysical-model-fitting/references/papers/R100.md) |
| 遗传算法（GA） | 通过交叉、变异重组候选参数，适合可自定义编码的黑箱模型。 | 心肌细胞电压与离子电流 · [R115](../.agents/skills/biophysical-model-fitting/references/papers/R115.md) |
| 模拟退火 | 在较高温度下允许暂时接受较差解，有机会跳出当前局部谷底。 | 位置细胞电位坡形 · [R108](../.agents/skills/biophysical-model-fitting/references/papers/R108.md) |
| UEGO＋SASS | 同时维持多个搜索区域并逐区细化，便于比较能再现不同特征的解。 | 颗粒细胞阶跃响应与共振 · [R156](../.agents/skills/biophysical-model-fitting/references/papers/R156.md) |

保留多次启动得到的候选参数，并在相同模拟次数下比较各项生理误差。 [编辑本图](02-global.excalidraw)

## 多目标与昂贵模拟

![多目标与昂贵模拟。选定候选后回到完整模拟，同时报告每个实测输出的误差以及实际仿真次数。](03-budget.png)

| 方法或检验设计 | 主要优势或实测示例 | 适用情形与出处 |
|---|---|---|
| 指标型进化算法（IBEA） | 按个体对质量指标的贡献筛选种群，可同时兼顾放电率、峰宽和适应。 | 小脑细胞电生理特征 · [R126](../.agents/skills/biophysical-model-fitting/references/papers/R126.md) |
| NSGA-II | 非支配排序配合拥挤距离，可保留多个分布较均匀的折中解。 | 阶跃与斜坡刺激 · [R47](../.agents/skills/biophysical-model-fitting/references/papers/R47.md) |
| 高斯过程贝叶斯优化 | 代理模型同时描述目标值和预测不确定性，帮助选择下一次昂贵仿真。 | 六频带 MEG 功能连接 · [R148](../.agents/skills/biophysical-model-fitting/references/papers/R148.md) |
| 树结构 Parzen 估计（TPE） | 比较优良与其余候选的参数密度，便于在含条件分支的黑箱空间选点。 | 听觉皮层群体放电目标 · [R133](../.agents/skills/biophysical-model-fitting/references/papers/R133.md) |
| 二维参数网格 | 直接显示耦合与时延在哪些区域同样吻合，可观察边界与多解。 | MEG 包络相关 · [R166](../.agents/skills/biophysical-model-fitting/references/papers/R166.md) |
| 批量多目标 BO（qNEHVI） | 考虑含噪前沿的不确定性，一次选出一批有望改善超体积的候选。 | 方法原著 · 并行实验设计 · [R37](../.agents/skills/biophysical-model-fitting/references/papers/R37.md) |

选定候选后回到完整模拟，同时报告每个实测输出的误差以及实际仿真次数。 [编辑本图](03-budget.excalidraw)

## 随机观测、隐状态与后验

![随机观测、隐状态与后验。从联合后验抽样并重跑模型，比较实测分布、留出条件与各参数之间的补偿。](04-inference.png)

| 方法或检验设计 | 主要优势或实测示例 | 适用情形与出处 |
|---|---|---|
| Lyapunov 协方差匹配 | 在线性化、平稳近似下利用零时滞和有时滞协方差，约束连接与噪声。 | 静息态 BOLD 协方差 · [R121](../.agents/skills/biophysical-model-fitting/references/papers/R121.md) |
| EM 与离散参数搜索 | 对隐藏释放状态取条件期望，再估计参数，可直接利用逐试次响应。 | 重复突触后电位 · [R141](../.agents/skills/biophysical-model-fitting/references/papers/R141.md) |
| 精确似然＋MH 采样 | 整合未观察的释放历史后采样联合后验，可保留参数相关与不对称性。 | 药理前后的配对突触记录 · [R142](../.agents/skills/biophysical-model-fitting/references/papers/R142.md) |
| ABC-SMC | 没有可计算的似然时，用模拟摘要和逐轮收紧的容差近似后验。 | 轴突电压钳的电导时间程 · [R50](../.agents/skills/biophysical-model-fitting/references/papers/R50.md) |
| 样条流模拟后验估计 | 先用模拟训练条件密度，对多位受试者可重复使用同一套反演模型。 | 个体 MEG 功率谱 · [R151](../.agents/skills/biophysical-model-fitting/references/papers/R151.md) |
| 变分贝叶斯–Laplace | 用状态转移与观测方程共同约束隐状态和参数，可从荧光重建事件。 | 钙荧光与同步电记录 · [R109](../.agents/skills/biophysical-model-fitting/references/papers/R109.md) |

从联合后验抽样并重跑模型，比较实测分布、留出条件与各参数之间的补偿。 [编辑本图](04-inference.excalidraw)

## 覆盖参数空间与设计实验

![覆盖参数空间与设计实验。敏感性结论依赖指定的输入范围和分布。低成本模型需要在相同参数点与完整模型比较。](05-design.png)

| 方法或检验设计 | 主要优势或实测示例 | 适用情形与出处 |
|---|---|---|
| 随机搜索 | 固定范围与预算便可建立比较基准，易并行，也适合检查复杂算法的增益。 | 神经参数优化基准比较 · [R01](../.agents/skills/biophysical-model-fitting/references/papers/R01.md) |
| 拉丁超立方采样（LHS） | 每个输入的边际区间都被分层覆盖，有限样本能更均匀地探索各维。 | 方法原著 · 初始设计 · [R06](../.agents/skills/biophysical-model-fitting/references/papers/R06.md) |
| Morris 基本效应 | 沿多条轨迹逐维扰动，以较少的模拟筛出值得深入分析的因素。 | 方法原著 · 参数初筛 · [R07](../.agents/skills/biophysical-model-fitting/references/papers/R07.md) |
| Sobol 方差分解 | 在给定的独立输入分布下，用一阶和总效应区分主效应与交互贡献。 | 方法原著 · 全局敏感性 · [R21](../.agents/skills/biophysical-model-fitting/references/papers/R21.md) |
| 多保真代理优化 | 先用低成本模型排查低收益区域，把昂贵的高保真模拟集中到候选点。 | 方法原著 · 多保真 GP · [R25](../.agents/skills/biophysical-model-fitting/references/papers/R25.md) |
| 贝叶斯主动刺激设计 | 根据当前后验挑选可能区分参数的下一刺激，使有限试次更有针对性。 | 短时突触动力学 · [R145](../.agents/skills/biophysical-model-fitting/references/papers/R145.md) |

敏感性结论依赖指定的输入范围和分布。低成本模型需要在相同参数点与完整模型比较。 [编辑本图](05-design.excalidraw)

## 动态反演、可辨识性与独立检验

![动态反演、可辨识性与独立检验。明确哪些数据用于估参或选模型，再单独说明固定参数后用何种协议、细胞或测量作检验。](06-validation.png)

| 方法或检验设计 | 主要优势或实测示例 | 适用情形与出处 |
|---|---|---|
| 剖面似然 | 逐个固定参数并重估其余参数，可发现单侧无界区间和参数补偿。 | JAK–STAT 时序反演 · [R30](../.agents/skills/biophysical-model-fitting/references/papers/R30.md) |
| 无迹卡尔曼滤波（UKF） | 用采样点传播均值与协方差，可随含噪观测递推更新隐状态及参数。 | 丙泊酚下的实测脑电 · [R78](../.agents/skills/biophysical-model-fitting/references/papers/R78.md) |
| 分层群体蒙特卡洛（hPMC） | 迭代更新候选参数群体，便于检查多个近似解以及参数的共同变化。 | 皮层区域异质性与功能连接 · [R84](../.agents/skills/biophysical-model-fitting/references/papers/R84.md) |
| 生成式逆向代理（EP-GAN） | 训练后可从电生理读出迅速提出候选电导，再回放模拟逐项核对。 | 线虫神经元电压与电流 · [R58](../.agents/skills/biophysical-model-fitting/references/papers/R58.md) |
| 按刺激协议留一 | 把一种刺激的全部重复一起留出，直接检验固定参数能否预测新协议。 | CA3 苔藓纤维突触电流 · [R143](../.agents/skills/biophysical-model-fitting/references/papers/R143.md) |
| 跨测量方式核对 | 用另一种实验方法直接测同一物理量，检验模型估计的生理解释。 | 整细胞估计与核膜片测量 · [R105](../.agents/skills/biophysical-model-fitting/references/papers/R105.md) |

明确哪些数据用于估参或选模型，再单独说明固定参数后用何种协议、细胞或测量作检验。 [编辑本图](06-validation.excalidraw)

[返回资料首页](../README.md)
