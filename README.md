# 生物物理模型与实测数据拟合

如何根据实验记录估计模型参数，并检验固定参数后能否预测新的实验输出？本仓库整理了 174 篇论文，研究对象包括单细胞、离子通道、突触、神经回路及全脑模型。实验数据涵盖电流钳、电压钳、钙成像、LFP、EEG、MEG 和 fMRI。

**[下载完整资料包](https://github.com/zmneuron/biophysical-model-fitting/releases/download/v2026.11.30/biophysical-model-fitting-research.zip)** · [最新版 Excel](Calibration/计算神经模型_实测数据拟合算法与文献查漏_20261130.xlsx) · [手绘算法图谱与逐项说明](figures/README.md) · [下载可编辑 Excalidraw 总画布](https://github.com/zmneuron/biophysical-model-fitting/releases/download/v2026.11.30/fitting-algorithm-atlas.excalidraw) · [174 篇文献索引](.agents/skills/biophysical-model-fitting/references/index.md)

![模型拟合算法选型总览。由实际刺激、观测读出、误差定义和数据划分，进入局部优化、无梯度搜索、多目标与预算、后验推断、实验设计或独立检验。](figures/00-atlas.png)

## 从自己的实验数据出发

| 数据或问题 | 可以先比较什么 | 算法手绘图与原著实例 |
|---|---|---|
| 已知注入电流，想预测阈下电压与脉冲时刻 | 分步回归可分别估计被动膜与发放阈值。多室模型可比较可微模拟与无梯度搜索 | [分步与梯度](figures/01-local.png) · [R104](.agents/skills/biophysical-model-fitting/references/papers/R104.md)、[R57](.agents/skills/biophysical-model-fitting/references/papers/R57.md) |
| 电导互相补偿，或尖峰令误差不光滑 | CMA-ES 可沿相关方向调整采样，保留多组近似解有助于发现参数补偿 | [无梯度搜索](figures/02-global.png) · [R107](.agents/skills/biophysical-model-fitting/references/papers/R107.md)、[R156](.agents/skills/biophysical-model-fitting/references/papers/R156.md) |
| 多个输出相互牵制，或完整模拟代价高 | 用 NSGA-II、IBEA 展示折中，用高斯过程贝叶斯优化选择下一次昂贵模拟 | [多目标与预算](figures/03-budget.png) · [R47](.agents/skills/biophysical-model-fitting/references/papers/R47.md)、[R148](.agents/skills/biophysical-model-fitting/references/papers/R148.md) |
| 有重复突触响应，想估计释放参数与范围 | 以试次似然推断隐状态，或对联合后验采样。若想预测新时序，可按整种刺激协议留出 | [隐状态与后验](figures/04-inference.png) · [R141](.agents/skills/biophysical-model-fitting/references/papers/R141.md)、[R142](.agents/skills/biophysical-model-fitting/references/papers/R142.md)、[R143](.agents/skills/biophysical-model-fitting/references/papers/R143.md) |
| 哪些参数值得拟合，怎样设计下一次实验 | 分层采样覆盖初始参数空间，敏感性分析筛选重要因素，主动实验设计寻找最能区分候选解的刺激 | [参数与实验设计](figures/05-design.png) · [R06](.agents/skills/biophysical-model-fitting/references/papers/R06.md)、[R07](.agents/skills/biophysical-model-fitting/references/papers/R07.md)、[R145](.agents/skills/biophysical-model-fitting/references/papers/R145.md) |
| 同一输出能被多组参数解释 | 剖面似然揭示单侧区间和补偿，留出刺激或独立测量可检验预测与生理解释 | [可辨识性与验证](figures/06-validation.png) · [R30](.agents/skills/biophysical-model-fitting/references/papers/R30.md)、[R105](.agents/skills/biophysical-model-fitting/references/papers/R105.md) |

例如，Rossbroich 等在七种刺激时序中，每次用六种拟合突触后电流，保留第七种的全部重复进行预测。若目标是研究同一连接面对新刺激的反应，可以沿用这种划分，再分别评价峰值及跨试次变异。[R143 文献卡](.agents/skills/biophysical-model-fitting/references/papers/R143.md) · [原论文](https://doi.org/10.1371/journal.pcbi.1008013)

## 工作簿、实施规范与技能

| 内容 | 用途 | 文件 |
|---|---|---|
| 174 篇实测拟合文献与查漏 | 22 项代表方法，112 篇有专门的实测拟合对照，262 条定量摘录。包含算法、JCR 分区、中科院分区、JIF、检验设计和原文定位 | [实测拟合工作簿](Calibration/计算神经模型_实测数据拟合算法与文献查漏_20261130.xlsx) |
| 97 篇扩展调研 | 联合校准、期刊指标、定量摘录和检索记录 | [扩展工作簿](Calibration/计算神经模型多参数联合校准_扩展文献与期刊指标_20261130.xlsx) |
| 39 篇初版调研 | 核心方法、初始统计与模型验证 | [初版工作簿](Calibration/计算神经模型多参数联合校准_文献调研与统计_20261130.xlsx) |
| 多参数联合优化实施规范 | 参数空间、评价预算、算法比较与结果报告 | [Word](Calibration/计算神经模型多参数联合优化方法调研与实施规范_20261130.docx) · [Markdown](Calibration/计算神经模型多参数联合优化方法调研与实施规范_20261130.md) |
| 生物物理模型拟合技能 | 按数据选算法，检索 174 张文献卡，查看目标函数、参数约束与验证实例 | [技能入口](.agents/skills/biophysical-model-fitting/SKILL.md) · [选型速查](.agents/skills/biophysical-model-fitting/cheatsheet.md) · [原版技能压缩包](Calibration/生物物理模型_实测拟合文献技能_20261130.zip) |

三版工作簿按调研进展递增，篇数有重叠。最新版的“拟合算法选型”“实测拟合对照”“文献目录”“定量摘录”固定表头与左侧六列，横向滚动时可继续查看序号、期刊、两种分区、影响因子和算法。期刊指标采用 2025 年 JIF、相应 JCR 最优学科分区和 2025 年 3 月中科院大类分区，工作簿列有具体学科与来源。

## 文献范围与使用方式

150 篇有可检索正文，其中 20 篇为作者稿或预印本。另 24 篇依据作者摘要及已有逐篇摘录整理。112 篇实测专题中，105 篇使用实验记录或其实验统计量，5 篇采用已发表的生理范围或经验目标，2 篇使用实测行为或肌电输出。定量值随比较组、单位、统计口径及原文位置提供。[来源与统计口径](.agents/skills/biophysical-model-fitting/references/sources.md)

在 Codex 中打开该仓库后，可输入下列请求。在 Excalidraw 中选择“打开”并载入画布，即可编辑文字、曲线或图形分组。画布上的曲线表达算法原理，实测数值见对应论文卡。[Excalidraw](https://excalidraw.com)

> 用 $biophysical-model-fitting，根据我的刺激协议、电流钳记录和现有模型，给出待估参数、带单位的误差指标、两种可比较的算法，以及固定参数后检验新刺激的方案。

文献技能采用 book-to-skill 的技术文档蒸馏方法。同账号的另一份文献库涵盖模型构建、实验对照和论文写作。[蒸馏工具](https://github.com/virgiliojr94/book-to-skill) · [计算神经建模与实验对照文献库](https://github.com/zmneuron/neuro-model-experiment)
