# 文献索引 · R01–R174

按原工作簿的稳定编号排列。下表列出文献应用的方法；实测专题卡的检验单位、量纲和原文定位见各编号。

常用的单细胞和通道实例见 [R18](papers/R18.md)、[R104](papers/R104.md)、[R113](papers/R113.md)。突触重复试次见 [R141](papers/R141.md)、[R143](papers/R143.md)、[R165](papers/R165.md)。群体与全脑模型见 [R119](papers/R119.md)、[R148](papers/R148.md)、[R153](papers/R153.md)。参数不确定性见 [R27](papers/R27.md)、[R30](papers/R30.md)、[R75](papers/R75.md)。

[22 项拟合方法](../patterns.md) · [材料范围与指标口径](sources.md)

## 算法基础、统计设计与单细胞实例（R01–R39）

| 序号 | 年份与论文 | 算法 | 本次材料 |
|---|---|---|---|
| [R01](papers/R01.md) | 2024 · Evaluation and comparison of methods for neuronal parameter optimization using the Neuroptimus software framework | CMA-ES、PSO、DE 等比较 | 论文正文 |
| [R02](papers/R02.md) | 2022 · Towards an efficient validation of dynamical whole-brain models | 网格、Nelder–Mead、PSO、CMA-ES、BO | 论文正文 |
| [R03](papers/R03.md) | 2016 · BluePyOpt: Leveraging Open Source Software and Cloud Infrastructure to Optimise Model Parameters in Neuroscience | 指标型进化算法（IBEA） | 论文正文 |
| [R04](papers/R04.md) | 2007 · Neurofitter: a parameter tuning package for a wide range of electrophysiological neuron models | 进化策略（ES）→ NOMAD | 论文正文 |
| [R05](papers/R05.md) | 2008 · Automated neuron model optimization techniques: a review | 综述：手动与自动寻参方法 | 公开摘要 |
| [R06](papers/R06.md) | 1979 · A Comparison of Three Methods for Selecting Values of Input Variables in the Analysis of Output from a Computer Code | 拉丁超立方抽样（LHS） | 论文正文 |
| [R07](papers/R07.md) | 1991 · Factorial Sampling Plans for Preliminary Computational Experiments | Morris 基本效应法 | 论文正文 |
| [R08](papers/R08.md) | 2007 · An effective screening design for sensitivity analysis of large models | 改进 Morris（μ*、轨迹筛选） | 论文正文 |
| [R09](papers/R09.md) | 2002 · Making best use of model evaluations to compute sensitivity indices | Saltelli 换列采样与估计 | 作者稿正文 |
| [R10](papers/R10.md) | 2012 · Practical Bayesian Optimization of Machine Learning Algorithms | 高斯过程贝叶斯优化（GP-BO） | 论文正文 |
| [R11](papers/R11.md) | 1989 · Design and Analysis of Computer Experiments | 高斯过程代理、BLUP 预测 | 公开摘要 |
| [R12](papers/R12.md) | 2001 · Completely Derandomized Self-Adaptation in Evolution Strategies | 协方差矩阵自适应进化策略（CMA-ES） | 作者稿正文 |
| [R13](papers/R13.md) | 2002 · A Fast and Elitist Multiobjective Genetic Algorithm: NSGA-II | 非支配排序遗传算法（NSGA-II） | 论文正文 |
| [R14](papers/R14.md) | 2018 · Survey of Multifidelity Methods in Uncertainty Propagation, Inference, and Optimization | 综述：多保真模型方法 | 作者稿正文 |
| [R15](papers/R15.md) | 2026 · Multi-Fidelity Methods for Optimization: A Survey | 综述：多保真优化方法 | 作者稿正文 |
| [R16](papers/R16.md) | 2006 · Variability, compensation and homeostasis in neuron and network function | 综述：参数变异与代偿 | 公开摘要 |
| [R17](papers/R17.md) | 2020 · Batch simulations and uncertainty quantification in Gaussian process surrogate approximate Bayesian computation | 高斯过程代理、批量 ABC | 论文正文 |
| [R18](papers/R18.md) | 2007 · A novel multiple objective optimization framework for constraining conductance-based neuron models by experimental data | 改进 NSGA-II | 论文正文 |
| [R19](papers/R19.md) | 2011 · Models of neocortical layer 5b pyramidal cells capturing a wide range of dendritic and perisomatic active properties | 精英非支配排序进化算法 | 论文正文 |
| [R20](papers/R20.md) | 2022 · Scaling and Benchmarking an Evolutionary Algorithm for Constructing Biophysical Neuronal Models | IBEA、CPU/GPU 并行评价 | 论文正文 |
| [R21](papers/R21.md) | 2001 · Global sensitivity indices for nonlinear mathematical models and their Monte Carlo estimates | Sobol 方差分解 | 论文正文 |
| [R22](papers/R22.md) | 2010 · Variance based sensitivity analysis of model output. Design and estimator for the total sensitivity index | Jansen 总效应估计、换列设计 | 论文正文 |
| [R23](papers/R23.md) | 2000 · Predicting the output from a complex computer code when fast approximations are available | 多层高斯过程（协同克里金） | 论文正文 |
| [R24](papers/R24.md) | 2016 · Optimal Model Management for Multifidelity Monte Carlo Estimation | 多保真蒙特卡洛（MFMC） | 论文正文 |
| [R25](papers/R25.md) | 2016 · Gaussian Process Bandit Optimisation with Multi-fidelity Evaluations | 多保真 GP-UCB | 论文正文 |
| [R26](papers/R26.md) | 2004 · Similar network activity from disparate circuit parameters | 网格枚举、节律特征筛选 | 公开摘要 |
| [R27](papers/R27.md) | 2020 · Training deep neural density estimators to identify mechanistic models of neural dynamics | 神经密度估计（SNPE） | 论文正文 |
| [R28](papers/R28.md) | 2018 · Uncertainpy: A Python Toolbox for Uncertainty Quantification and Sensitivity Analysis in Computational Neuroscience | 多项式混沌、Sobol 分析 | 论文正文 |
| [R29](papers/R29.md) | 2014 · A solution to dependency: using multilevel analysis to accommodate nested data | 多层模型、分组与逐观察 t 检验 | 论文正文 |
| [R30](papers/R30.md) | 2009 · Structural and practical identifiability analysis of partially observed dynamical models by exploiting the profile likelihood | 剖面似然、约束重优化 | 公开摘要 |
| [R31](papers/R31.md) | 2018 · Systematic generation of biophysically detailed models for diverse cortical neuron types | 遗传算法、分阶段参数拟合 | 论文正文 |
| [R32](papers/R32.md) | 2019 · Inferring synaptic inputs from spikes with a conductance-based neural encoding model | 最大似然估计（CBEM） | 论文正文 |
| [R33](papers/R33.md) | 2024 · Automated customization of large-scale spiking network models to neuronal population activity | 贝叶斯优化（SNOPS） | 作者稿正文 |
| [R34](papers/R34.md) | 2026 · Multifidelity Simulation-based Inference for Computationally Expensive Simulators | 多保真神经后验估计（MF-NPE） | 论文正文 |
| [R35](papers/R35.md) | 1997 · Differential Evolution – A Simple and Efficient Heuristic for Global Optimization over Continuous Spaces | 差分进化（DE） | 论文正文 |
| [R36](papers/R36.md) | 1995 · Particle swarm optimization | 粒子群优化（PSO） | 公开摘要 |
| [R37](papers/R37.md) | 2021 · Parallel Bayesian Optimization of Multiple Noisy Objectives with Expected Hypervolume Improvement | 多目标贝叶斯优化（qNEHVI） | 论文正文 |
| [R38](papers/R38.md) | 1992 · Some Guidelines and Guarantees for Common Random Numbers | 共同随机数（CRN） | 公开摘要 |
| [R39](papers/R39.md) | 2025 · Exploring dynamical whole-brain models in high-dimensional parameter spaces | 贝叶斯优化、CMA-ES | 论文正文 |

## 神经元估参与模拟推断（R40–R65）

| 序号 | 年份与论文 | 算法 | 本次材料 |
|---|---|---|---|
| [R40](papers/R40.md) | 1999 · A Comparative Survey of Automated Parameter-Search Methods for Compartmental Neural Models | 共轭梯度、遗传算法、模拟退火、随机搜索 | 论文正文 |
| [R41](papers/R41.md) | 2003 · Alternative to Hand-Tuning Conductance-Based Models: Construction and Analysis of Databases of Model Neurons | 网格枚举、数据库与 PRC 筛选 | 公开摘要 |
| [R42](papers/R42.md) | 2005 · Constraining Compartmental Models Using Multiple Voltage Recordings and Genetic Algorithms | 遗传算法（GA）、组合误差 | 公开摘要 |
| [R43](papers/R43.md) | 2006 · Complex Parameter Landscape for a Complex Neuron Model | 进化策略（ES） | 论文正文 |
| [R44](papers/R44.md) | 2006 · Efficient Estimation of Detailed Single-Neuron Models | 非负回归、二次规划（QP） | 公开摘要 |
| [R45](papers/R45.md) | 2009 · Smoothing of, and Parameter Estimation from, Noisy Biophysical Recordings | 粒子平滑（SMC）、EM | 论文正文 |
| [R46](papers/R46.md) | 2009 · Experimentally guided modelling of dendritic excitability in rat neocortical pyramidal neurones | 遗传算法、分阶段拟合 | 论文正文 |
| [R47](papers/R47.md) | 2011 · Effective Stimuli for Constructing Reliable Neuron Models | NSGA-II 多目标进化搜索 | 论文正文 |
| [R48](papers/R48.md) | 2012 · A Self-Organizing State-Space-Model Approach for Parameter Estimation in Hodgkin-Huxley-Type Models of Single Neurons | 固定滞后粒子平滑、自适应采样 | 论文正文 |
| [R49](papers/R49.md) | 2014 · Estimating parameters and predicting membrane voltages with conductance-based neuron models | 变分数据同化、MCMC | 论文正文 |
| [R50](papers/R50.md) | 2015 · Hodgkin–Huxley revisited: reparametrization and identifiability analysis of the classic action potential model with approximate Bayesian methods | 序贯近似贝叶斯（ABC-SMC） | 论文正文 |
| [R51](papers/R51.md) | 2022 · Single-neuron models linking electrophysiology, morphology, and transcriptomics across cortical cell types | BluePyOpt 多目标进化优化 | 作者稿正文 |
| [R52](papers/R52.md) | 2023 · A universal workflow for creation, validation, and generalization of detailed neuronal models | IBEA、BluePyOpt | 作者稿正文 |
| [R53](papers/R53.md) | 2024 · A Multimodal Fitting Approach to Construct Single-Neuron Models With Patch Clamp and High-Density Microelectrode Arrays | 混合 CMA、BluePyOpt | 论文正文 |
| [R54](papers/R54.md) | 2024 · Inferring the Dynamics of Ionic Currents from Recursive Piecewise Data Assimilation of Approximate Neuron Models | 递归分段数据同化（RPDA） | 作者稿正文 |
| [R55](papers/R55.md) | 2025 · Combined statistical-biophysical modeling links ion channel genes to physiology of cortical neuron types | NPE、NPE-N、sRRR | 作者稿正文 |
| [R56](papers/R56.md) | 2025 · Rapid, interpretable data-driven models of neural dynamics using recurrent mechanistic models | RMM、TF、BPTT | 作者稿正文 |
| [R57](papers/R57.md) | 2025 · Jaxley: differentiable simulation enables large-scale training of detailed biophysical models of neural dynamics | 自动微分、梯度下降、IBEA、HMC | 论文正文 |
| [R58](papers/R58.md) | 2025 · Generation of biophysical neuron model parameters from recorded electrophysiological responses | EP-GAN、NSGA-II、DEMO、NSDE、GDE3 | 论文正文 |
| [R59](papers/R59.md) | 2026 · Fast reconstruction of degenerate populations of conductance-based neuron models from spike times | DIC、RealNVP、迭代补偿 | 论文正文 |
| [R60](papers/R60.md) | 2008 · Neuronal Firing Sensitivity to Morphologic and Active Membrane Parameters | 归一化局部敏感性＋参数空间比较 | 论文正文 |
| [R61](papers/R61.md) | 2011 · Automating the design of informative sequences of sensory stimuli | 信息最大化的主动实验设计＋点过程广义线性模型 | 公开摘要 |
| [R62](papers/R62.md) | 2016 · Automatic Construction of Predictive Neuron Models through Large Scale Assimilation of Electrophysiological Data | 内点法（IPOPT）约束数据同化 | 论文正文 |
| [R63](papers/R63.md) | 2020 · Identifiability of a Binomial Synapse | 相关观测的 BIC＋实际可辨识域 | 论文正文 |
| [R64](papers/R64.md) | 2016 · Parameter identifiability and identifiable combinations in generalized Hodgkin–Huxley models | 缩放不变性＋输入–输出微分方程 | 作者稿正文 |
| [R65](papers/R65.md) | 2006 · ParEGO: A hybrid algorithm with on-line landscape approximation for expensive multiobjective optimization problems | ParEGO 代理辅助多目标优化 | 公开摘要 |

## 微回路、群体与全脑模型（R66–R97）

| 序号 | 年份与论文 | 算法 | 本次材料 |
|---|---|---|---|
| [R66](papers/R66.md) | 2019 · Inferring and validating mechanistic models of neural microcircuits based on spike-train data | Fokker–Planck 似然、最大似然 | 论文正文 |
| [R67](papers/R67.md) | 2020 · Estimation of neural network model parameters from local field potentials (LFPs) | 卷积神经网络（CNN）回归 | 论文正文 |
| [R68](papers/R68.md) | 2021 · Fitting summary statistics of neural data with a differentiable spiking network simulator | 可微脉冲模拟、反向传播 | 论文正文 |
| [R69](papers/R69.md) | 2021 · Multi-Objective Optimisation of Cortical Spiking Neural Networks With Genetic Algorithms | NSGA-III | 作者稿正文 |
| [R70](papers/R70.md) | 2023 · Meta-learning families of plasticity rules in recurrent spiking networks using simulation-based inference | 逐轮过滤的模拟推断（fSBI） | 论文正文 |
| [R71](papers/R71.md) | 2024 · Methods and considerations for estimating parameters in biophysically detailed neural models with simulation based inference | 掩码自回归流（MAF）、PCA | 论文正文 |
| [R72](papers/R72.md) | 2025 · A Python toolbox for neural circuit parameter inference | MLP 回归、线性回归、神经后验估计 | 论文正文 |
| [R73](papers/R73.md) | 2026 · A Framework Integrating Spiking Cortical Circuit Modeling and Simulation-Based Inference to Probe Biomarkers of Cortical Dysfunction in Alzheimer's Disease | 模拟推断（SBI）、多特征回归 | 论文正文 |
| [R74](papers/R74.md) | 2008 · Bayesian estimation of synaptic physiology from the spectral responses of neural masses | 变分 EM、最大后验估计 | 论文正文 |
| [R75](papers/R75.md) | 2019 · Parameter estimation and identifiability in a neural population model for electro-cortical activity | PSO、MCMC、Fisher 信息 | 论文正文 |
| [R76](papers/R76.md) | 2024 · Sensitivity-analysis-guided Bayesian parameter estimation for neural mass models: Applications in epilepsy | Morris、Sobol、UKS-EM | 公开摘要 |
| [R77](papers/R77.md) | 2020 · 一类耦合Jansen-Rit模型中突变参数的非线性辨识 | 强跟踪容积卡尔曼滤波（STCKF） | 公开摘要 |
| [R78](papers/R78.md) | 2025 · 融合药理效应的丙泊酚宏观尺度神经计算模型仿真 | 无迹卡尔曼滤波（UKF） | 公开摘要 |
| [R79](papers/R79.md) | 2025 · A parameter estimation method for neural mass model based on the improved chimp optimization algorithm and Riemannian geometry | AOChOA、黎曼几何损失（LRSPD） | 公开摘要 |
| [R80](papers/R80.md) | 2026 · State and parameter estimation for a neural model of local field potentials | 嵌套粒子滤波（NPF） | 论文正文 |
| [R81](papers/R81.md) | 2025 · Network inference via approximate Bayesian computation. Illustration on a stochastic multipopulation neural mass model | 网络序贯蒙特卡洛近似贝叶斯（nSMC-ABC） | 作者稿正文 |
| [R82](papers/R82.md) | 2014 · A DCM for resting state fMRI | 频谱 DCM、变分 Laplace | 论文正文 |
| [R83](papers/R83.md) | 2019 · Inversion of a large-scale circuit model reveals a cortical hierarchy in the dynamic resting human brain | 基于 EM 的随机模型反演 | 论文正文 |
| [R84](papers/R84.md) | 2019 · Hierarchical Heterogeneity across Human Cortex Shapes Large-Scale Neural Dynamics | 分层群体蒙特卡洛（hPMC） | 论文正文 |
| [R85](papers/R85.md) | 2021 · Sensory-motor cortices shape functional connectivity dynamics in the human brain | CMA-ES、SOMA、径向基函数优化 | 论文正文 |
| [R86](papers/R86.md) | 2022 · Spatiotemporal Patterns of Adaptation-Induced Slow Oscillations in a Whole-Brain Model of Slow-Wave Sleep | NSGA-II 多目标进化优化 | 论文正文 |
| [R87](papers/R87.md) | 2020 · The Bayesian Virtual Epileptic Patient: A probabilistic framework designed to infer the spatial map of epileptogenicity in a personalized large-scale brain model of epilepsy spread | NUTS、自动微分变分推断（ADVI） | 公开摘要 |
| [R88](papers/R88.md) | 2021 · On the influence of prior information evaluated by fully Bayesian criteria in a personalized whole-brain model of epilepsy spread | NUTS、WAIC、近似留一验证 | 论文正文 |
| [R89](papers/R89.md) | 2021 · Data-driven method to infer the seizure propagation patterns in an epileptic brain from intracranial electroencephalography | NUTS、留一脑区交叉验证 | 论文正文 |
| [R90](papers/R90.md) | 2025 · Virtual epilepsy patient cohort: Generation and evaluation | 个体化 Epileptor 前向模拟、参数扰动 | 论文正文 |
| [R91](papers/R91.md) | 2023 · Characterization of regional differences in resting-state fMRI with a data-driven network model of brain dynamics | 摊销变分推断（VAE） | 论文正文 |
| [R92](papers/R92.md) | 2024 · Simulation-based inference on virtual brain models of disorders | 深度密度估计、模拟推断（SBI） | 作者稿正文 |
| [R93](papers/R93.md) | 2025 · Virtual Brain Inference (VBI), a flexible and integrative toolkit for efficient probabilistic inference on whole-brain models | 正规化流、神经后验估计 | 论文正文 |
| [R94](papers/R94.md) | 2026 · Data-driven mean-field within whole-brain models | 多层感知机（MLP）、模拟推断（SBI） | 论文正文 |
| [R95](papers/R95.md) | 2026 · What we fit determines what we can explain: empirical constraints in biophysical whole-brain modeling | 综述：多目标优化、概率推断 | 论文正文 |
| [R96](papers/R96.md) | 2026 · An Optimization Framework for Spiking Neuron Models: Parameter Estimation, Network Validation, and Pattern Separation | 差分进化（DE）→ Nelder–Mead | 公开摘要 |
| [R97](papers/R97.md) | 2026 · A genetic algorithm for self-supervised models of oscillatory neurodynamics | 遗传随机增量规则（GSDR） | 论文正文 |

## 电生理、观测模型与独立验证（R98–R128）

| 序号 | 年份与论文 | 算法 | 本次材料 |
|---|---|---|---|
| [R98](papers/R98.md) | 1952 · A quantitative description of membrane current and its application to conduction and excitation in nerve | 电压钳曲线分步拟合、速率方程参数化 | 论文正文 |
| [R99](papers/R99.md) | 2009 · How multiple conductances determine electrophysiological properties in a multicompartment model | 电导参数空间抽样、表型阈值筛选、三次多项式拟合 | 论文正文 |
| [R100](papers/R100.md) | 2010 · Automatic fitting of spiking neuron models to electrophysiological recordings | 粒子群优化（PSO）、脉冲重合因子 Γ | 论文正文 |
| [R101](papers/R101.md) | 2014 · A flexible, interactive software tool for fitting the parameters of neuronal models | 经典进化优化（Classical EO）、四项等权误差 | 论文正文 |
| [R102](papers/R102.md) | 2015 · Parameter estimation of neuron models using in-vitro and in-vivo electrophysiological data | 混合进化算法、基于脉冲列距离的目标函数 | 论文正文 |
| [R103](papers/R103.md) | 2015 · Automated High-Throughput Characterization of Single Neurons by Means of Simplified Spiking Models | 分步线性回归、条件放电强度最大似然估计 | 论文正文 |
| [R104](papers/R104.md) | 2018 · Generalized leaky integrate-and-fire models classify multiple neuron types | 分步线性回归、事后阈值优化（GLIF） | 论文正文 |
| [R105](papers/R105.md) | 2016 · Unique membrane properties and enhanced signal processing in human neocortical neurons | 形态约束的被动电缆模型、电压衰减曲线拟合 | 论文正文 |
| [R106](papers/R106.md) | 2018 · The physiological variability of channel density in hippocampal CA1 pyramidal cells and interneurons explored using a unified data-driven modeling workflow | BluePyOpt 多目标进化搜索、特征误差评分 | 论文正文 |
| [R107](papers/R107.md) | 2026 · How to train your neuron: developing a detailed, up-to-date, multipurpose model of hippocampal CA1 pyramidal cells | CMA-ES（Neuroptimus）、HippoUnit 检验 | 论文正文 |
| [R108](papers/R108.md) | 2021 · Bidirectional synaptic plasticity rapidly modifies hippocampal representations | 有界随机搜索、模拟退火 | 论文正文 |
| [R109](papers/R109.md) | 2016 · Inferring Neuronal Dynamics from Calcium Imaging Data Using Biophysical Models and Bayesian Inference | 变分贝叶斯–Laplace 状态空间反演（CaBBI） | 论文正文 |
| [R110](papers/R110.md) | 2016 · Accurate spike estimation from noisy calcium signals for ultrafast three-dimensional imaging of large neuronal populations in vivo | MLspike 动态规划、单细胞荧光参数自动校准 | 论文正文 |
| [R111](papers/R111.md) | 1995 · 细胞膜单通道非平衡态离子动力学研究 | 单纯形法、非平衡态速率模型 | 公开摘要 |
| [R112](papers/R112.md) | 2009 · 味觉感受细胞离子通道和动作电位的建模与仿真 | 分步门控曲线拟合、Hodgkin–Huxley 型电导模型 | 论文正文 |
| [R113](papers/R113.md) | 2018 · Sinusoidal voltage protocols for rapid characterisation of ion channel kinetics | 正弦电压钳时间序列拟合、细胞特异门控参数估计 | 论文正文 |
| [R114](papers/R114.md) | 2019 · Four Ways to Fit an Ion Channel Model | 门控曲线分步拟合、CMA-ES（方法 2–4） | 论文正文 |
| [R115](papers/R115.md) | 2015 · Cell-specific cardiac electrophysiology models | 遗传算法（GA）、组合电流钳和电压钳目标 | 论文正文 |
| [R116](papers/R116.md) | 2025 · Evaluating the predictive accuracy of ion-channel models using data from multiple experimental designs | CMA-ES、多起点高斯噪声最大似然拟合 | 论文正文 |
| [R117](papers/R117.md) | 1994 · An active membrane model of the cerebellar Purkinje cell. I. Simulation of current clamps in slice | 分区电导密度迭代调整、分室 Hodgkin–Huxley 模型 | 公开摘要 |
| [R118](papers/R118.md) | 2015 · Reconstruction and Simulation of Neocortical Microcircuitry | 基于电生理特征的多目标优化、按形态类型移植电导 | 作者稿正文 |
| [R119](papers/R119.md) | 2020 · Human Neocortical Neurosolver (HNN), a new software tool for interpreting the cellular and network origin of human MEG/EEG data | COBYLA 有约束无导数优化、分时间窗加权 RMSE | 论文正文 |
| [R120](papers/R120.md) | 2018 · Differentiation of Alzheimer's disease based on local and global parameters in personalized Virtual Brain models | 逐个参数渐进搜索、功能连接匹配、偏最小二乘分析 | 论文正文 |
| [R121](papers/R121.md) | 2016 · Estimation of Directed Effective Connectivity from fMRI Functional Connectivity Hints at Asymmetries of Cortical Connectome | Lyapunov 方程优化、零滞后与延时协方差匹配 | 论文正文 |
| [R122](papers/R122.md) | 2015 · Functional connectivity dynamics: modeling the switching behavior of the resting state | 平均场网络参数扫描、静态功能连接拟合与动态比较 | 论文正文 |
| [R123](papers/R123.md) | 2008 · A benchmark test for a quantitative assessment of simple neuron models | 模型特定的参数估计、脉冲重合因子 Γ 评测 | 公开摘要 |
| [R124](papers/R124.md) | 2021 · Inter-subject and inter-parcellation variability of resting-state whole-brain dynamical modeling | 双参数空间扫描、模拟与实测功能连接相关 | 论文正文 |
| [R125](papers/R125.md) | 2021 · Tractography density affects whole-brain structural architecture and resting-state dynamical modeling | 耦合与延时参数扫描、扩散纤维束密度敏感性比较 | 作者稿正文 |
| [R126](papers/R126.md) | 2017 · Single Neuron Optimization as a Basis for Accurate Biophysical Modeling: The Case of Cerebellar Granule Cells | IBEA 多目标进化优化 | 论文正文 |
| [R127](papers/R127.md) | 2020 · Parameter tuning differentiates granule cell subtypes enriching transmission properties at the cerebellum input stage | BluePyOpt / IBEA，多目标电导拟合 | 论文正文 |
| [R128](papers/R128.md) | 2018 · Complex Dynamics in Simplified Neuronal Models: Reproducing Golgi Cell Electroresponsiveness | 约束序列二次规划（SQP） | 论文正文 |

## 回路、突触与个体化全脑拟合（R129–R155）

| 序号 | 年份与论文 | 算法 | 本次材料 |
|---|---|---|---|
| [R129](papers/R129.md) | 2022 · Model simulations unveil the structure-function-dynamics relationship of the cerebellar cortical microcircuit | 形态约束下按在体放电逐步调节连接数 | 论文正文 |
| [R130](papers/R130.md) | 2025 · A computational model of the cerebellar granular layer calibrated to experimental data for studying inhibition and sensory encoding | 突触权重组合扫描与输入参数匹配 | 论文正文 |
| [R131](papers/R131.md) | 2026 · Cerebellar tonic inhibition orchestrates the maturation of information processing and motor coordination | 电流自协方差拟合与分步电导校准 | 论文正文 |
| [R132](papers/R132.md) | 2020 · Systematic Integration of Structural and Functional Data into Multi-scale Models of Mouse Primary Visual Cortex | 分层迭代网格搜索与突触电流/电位匹配 | 论文正文 |
| [R133](papers/R133.md) | 2023 · Data-driven multiscale model of macaque auditory thalamocortical circuits reproduces in vivo dynamics | Optuna 树结构 Parzen 估计（TPE），分层搜索 | 论文正文 |
| [R134](papers/R134.md) | 2023 · Multiscale model of primary motor cortex circuits predicts in vivo cell-type-specific, behavioral state-dependent dynamics | 迭代网格搜索，人工选取满足预设范围的解 | 作者稿正文 |
| [R135](papers/R135.md) | 2017 · Model-Driven Analysis of Eyeblink Classical Conditioning Reveals the Underlying Structure of Cerebellar Plasticity and Neuronal Activity | 遗传算法（GA），分实验阶段拟合 | 论文正文 |
| [R136](papers/R136.md) | 2025 · Enhanced beta power emerges from simulated parkinsonian primary motor cortex | 依据电流–放电曲线手动调节两种离子电导 | 论文正文 |
| [R137](papers/R137.md) | 1997 · The neural code between neocortical pyramidal neurons depends on neurotransmitter release probability | 恢复曲线单指数拟合、波形迭代匹配 | 公开摘要 |
| [R138](papers/R138.md) | 1997 · A quantitative description of short-term plasticity at excitatory synapses in layer 2/3 of rat primary visual cortex | 最小相对均方根误差的自动搜索 | 论文正文 |
| [R139](papers/R139.md) | 2013 · Probabilistic inference of short-term synaptic plasticity in neocortical microcircuits | 贝叶斯切片采样、AIC 模型比较 | 论文正文 |
| [R140](papers/R140.md) | 2013 · Reliable evaluation of the quantal determinants of synaptic efficacy using Bayesian analysis | 贝叶斯量子分析、网格后验边缘化 | 论文正文 |
| [R141](papers/R141.md) | 2016 · Quantifying Repetitive Transmission at Chemical Synapses: A Generative-Model Approach | 期望最大化、离散位点数搜索 | 论文正文 |
| [R142](papers/R142.md) | 2016 · Bayesian Inference of Synaptic Quantal Parameters from Correlated Vesicle Release | 串行释放精确似然、Metropolis–Hastings 采样 | 论文正文 |
| [R143](papers/R143.md) | 2021 · Linear-nonlinear cascades capture synaptic dynamics | 多起点 L-BFGS-B 极大似然、网格比较 | 论文正文 |
| [R144](papers/R144.md) | 2022 · Vesicular release probability sets the strength of individual Schaffer collateral synapses | 跨条件二项分布联合网格拟合 | 论文正文 |
| [R145](papers/R145.md) | 2023 · Efficient sampling-based Bayesian Active Learning for synaptic characterization | 嵌套粒子滤波、贝叶斯主动实验设计 | 论文正文 |
| [R146](papers/R146.md) | 2023 · Strong and reliable synaptic communication between pyramidal neurons in adult human cerebral cortex | 区室模型梯度拟合、BluePyOpt 遗传算法 | 论文正文 |
| [R147](papers/R147.md) | 2014 · How Local Excitation–Inhibition Ratio Impacts the Whole Brain Dynamics | 反馈抑制迭代、全局耦合扫描 | 论文正文 |
| [R148](papers/R148.md) | 2018 · Bayesian Optimisation of Large-Scale Biophysical Networks | 高斯过程代理优化（GPSO）、网格搜索 | 论文正文 |
| [R149](papers/R149.md) | 2018 · Optimal Model Parameter Estimation from EEG Power Spectrum Features Observed during General Anesthesia | 粒子群优化（PSO）、频带加权卡方 | 作者稿正文 |
| [R150](papers/R150.md) | 2022 · Reliability and subject specificity of personalized whole-brain dynamical models | 二维密集网格、组内相关系数（ICC） | 论文正文 |
| [R151](papers/R151.md) | 2023 · Bayesian inference of a spectral graph model for brain oscillations | 基于模拟的贝叶斯推断（神经样条流）、模拟退火 | 作者稿正文 |
| [R152](papers/R152.md) | 2023 · Delineating epileptogenic networks using brain imaging data and personalized modeling in drug-resistant epilepsy | L-BFGS最大后验估计、哈密顿蒙特卡洛采样（HMC） | 论文正文 |
| [R153](papers/R153.md) | 2024 · In vivo whole-cortex marker of excitation-inhibition ratio indexes cortical maturation and cognitive ability in youth | CMA-ES、参数化反馈抑制控制（pFIC） | 论文正文 |
| [R154](papers/R154.md) | 2024 · Neural mass modeling for the masses: Democratizing access to whole-brain biophysical modeling with FastDMF | 解析近似反馈抑制、贝叶斯优化 | 论文正文 |
| [R155](papers/R155.md) | 2025 · Computational modelling reveals neurobiological contributions to static and dynamic functional connectivity patterns | 四参数网格搜索、静态与动态连接联合目标 | 论文正文 |

## 小脑、突触动力学及跨尺度实例（R156–R174）

| 序号 | 年份与论文 | 算法 | 本次材料 |
|---|---|---|---|
| [R156](papers/R156.md) | 2021 · On the Use of a Multimodal Optimizer for Fitting Neuron Models. Application to the Cerebellar Granule Cell | UEGO 多峰全局搜索，SASS 随机局部搜索。与常规遗传算法比较 | 论文正文 |
| [R157](papers/R157.md) | 2020 · Optimization of Efficient Neuron Models With Realistic Firing Dynamics. The Case of the Cerebellar Granule Cell | 遗传算法，比较四种适应度函数 | 论文正文 |
| [R158](papers/R158.md) | 2019 · Complex Electroresponsive Dynamics in Olivocerebellar Neurons Represented With Extended-Generalized Leaky Integrate and Fire Models | 基于解析解的梯度优化，多次随机初始化 | 论文正文 |
| [R159](papers/R159.md) | 2019 · Response Dynamics in an Olivocerebellar Spiking Neural Network With Non-linear Neuron Properties | 按细胞群放电频率逐项试调突触权重 | 论文正文 |
| [R160](papers/R160.md) | 2019 · Reconstruction and Simulation of a Scaffold Model of the Cerebellar Network | 文献生理目标下的细胞参数调节，配合解剖连接规则 | 论文正文 |
| [R161](papers/R161.md) | 2023 · A multi-layer mean-field model of the cerebellum embedding microstructure and population-specific dynamics | 实测 LFP 上扫描时间常数并最小化平均绝对误差 | 论文正文 |
| [R162](papers/R162.md) | 2026 · Simulation of evoked responses to transcranial magnetic stimulation using a multiscale cortical circuit model | 四类突触权重缩放因子的分步迭代调节 | 作者稿正文 |
| [R163](papers/R163.md) | 2025 · Cerebellar contribution to multisensory integration: A computational modeling exploration | 黑箱迭代校准输入放电率及细胞群规模，配合小脑突触可塑性学习 | 论文正文 |
| [R164](papers/R164.md) | 1998 · Differential signaling via the same axon of neocortical pyramidal neurons | EPSP 相对误差平方和的迭代最小化 | 论文正文 |
| [R165](papers/R165.md) | 2026 · A Fast Synaptic Parameter Estimation Method Based on First- and Second-Order Moments for Short-Term Facilitating Synapses | 均值、方差与跨脉冲协方差的矩估计，Tsodyks–Markram 模型校准 | 论文正文 |
| [R166](papers/R166.md) | 2014 · Exploring mechanisms of spontaneous functional connectivity in MEG: How delayed network interactions lead to structured amplitude envelopes of band-pass filtered oscillations | 全局耦合和平均传导时延的二维参数扫描 | 论文正文 |
| [R167](papers/R167.md) | 2017 · The dynamics of resting fluctuations in the brain: metastability and its dynamical cortical core | 全局参数扫描、各脑区谱功率误差的并行迭代更新 | 论文正文 |
| [R168](papers/R168.md) | 2020 · Spectral graph theory of brain oscillations | 有界模拟退火，均匀先验下的最大后验点估计 | 论文正文 |
| [R169](papers/R169.md) | 2024 · Homeodynamic feedback inhibition control in whole-brain simulations | 全局耦合与目标活动的二维网格搜索，结合局部梯度下降反馈控制 | 论文正文 |
| [R170](papers/R170.md) | 1959 · Branching dendritic trees and motoneuron membrane resistivity | 分支电缆方程解析反演、输入电阻匹配 | 公开摘要 |
| [R171](papers/R171.md) | 2003 · Arithmetic of subthreshold synaptic summation in a model CA1 pyramidal cell | 多室模型的分项生理校准与刺激组合比较 | 公开摘要 |
| [R172](papers/R172.md) | 2016 · Inhibitory control of correlated intrinsic variability in cortical networks | 蒙特卡洛参数空间采样、Gibbs 采样结合模拟退火作对照 | 论文正文 |
| [R173](papers/R173.md) | 2018 · Inferring multi-scale neural mechanisms with brain network modelling | 参数空间穷举、经验 EEG 输入的混合平均场模型 | 论文正文 |
| [R174](papers/R174.md) | 2011 · Parameter estimation with bio-inspired meta-heuristic optimization: modeling the dynamics of endocytosis | 差分进化、粒子群、连续蚁群（DASA）、局部导数法比较 | 论文正文 |
