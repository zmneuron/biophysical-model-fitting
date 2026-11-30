# 拟合与验证术语

| 术语 | 在实验拟合中的含义 | 文献 |
|---|---|---|
| 观测模型 | 把模拟状态转化为仪器可见的信号。例如钙动力学经荧光转换后才与影像比较 | [R109](references/papers/R109.md) |
| 刺激协议 | 给定的电流、电压、脉冲时序和采样安排。按协议留出时，该协议的全部重复一起进入测试 | [R143](references/papers/R143.md) |
| 实验重复与模拟重复 | 前者反映实验变异。后者反映同一组参数下随机模拟的变异。重启优化还包含计算搜索的变异 | [R104](references/papers/R104.md)、[R151](references/papers/R151.md) |
| 损失函数与似然 | 损失量化与观测的偏离。似然还指定给定参数时产生这些观测的概率。以负对数似然为损失可取极大似然估计 | [R142](references/papers/R142.md)、[R143](references/papers/R143.md) |
| 无量纲特征误差 | 特征偏差除以同量纲参照尺度。常用实验重复的标准差。均值标准误反映均值精度，二者用途不同 | [R18](references/papers/R18.md) |
| 帕累托前沿 | 每个保留解都没有被另一个解在全部目标上同时达到同等或更优且至少一项目标严格改善。呈现输出之间的取舍 | [R18](references/papers/R18.md)、[R47](references/papers/R47.md) |
| 代理模型与采集函数 | 代理模型用已计算的点估计参数空间的目标值。采集函数决定下一次昂贵仿真投放在哪里 | [R148](references/papers/R148.md) |
| 灵敏度与可辨识性 | 灵敏度衡量改变参数时预测改变多少。可辨识性衡量给定观测能否区分不同参数。参数间补偿可使二者的结论不同 | [R30](references/papers/R30.md)、[R75](references/papers/R75.md) |
| 结构性 / 实践可辨识性 | 结构性问题来自模型与观测方程允许等价参数。实践问题涉及现有协议、样本与噪声对参数的约束 | [R30](references/papers/R30.md) |
| 剖面似然 | 固定一个参数，重新优化其余参数，观察最优似然如何随固定值改变。可揭示单侧无界区间 | [R30](references/papers/R30.md) |
| 后验与后验预测 | 后验描述给定数据和先验后的参数不确定性。从联合后验抽样、运行模型并与观测比较可检验预测 | [R27](references/papers/R27.md)、[R151](references/papers/R151.md) |
| 模拟校准与真值恢复 | 用已知参数生成模拟观测，可检验估计偏差或区间覆盖率。实测细胞通常缺少全部参数真值 | [R57](references/papers/R57.md)、[R165](references/papers/R165.md) |
| FC / FCD | 功能连接是信号间统计依赖。时变功能连接进一步描述连接随时间的变化。静态和动态目标可分别计分 | [R153](references/papers/R153.md) |
| RMSE、相关与解释方差 | RMSE 有原信号单位。相关侧重共同变化，对整体倍率和偏移不敏感。解释方差的定义和是否以实验可靠性归一化需随论文注明 | [R104](references/papers/R104.md)、[R148](references/papers/R148.md) |
| 试次、协议、细胞和队列留出 | 依次对应相同刺激的新响应、新刺激条件、新个体细胞或新人群。应依据希望外推的对象选择拆分单位 | [R141](references/papers/R141.md)、[R143](references/papers/R143.md)、[R128](references/papers/R128.md)、[R153](references/papers/R153.md) |
