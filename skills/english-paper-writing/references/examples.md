# 改写示例

以下均为表达练习，模型、实验和数字仅用于示范，不代表任何论文的实证结果。学习信息组织方式，不把示例事实搬进稿件。

## 1. 方法：目的、操作、比较连续推进

原句：

> In order to examine whether the later observations were useful, the model parameters were kept fixed, and the later observations were masked, after which the prediction errors obtained with the original and masked inputs were compared.

改写：

> We tested whether observations collected later in the season improved prediction. We kept the model parameters fixed and masked those observations. We then compared prediction errors for the original and masked inputs.

第一句说目的，第二句说怎样做，第三句接着说比较什么。“固定参数”的条件保留，不能改成重新训练模型。

## 2. 结果：发现、对照、控制条件、证据

原句：

> Under identical conditions regarding the encoder, prediction-head structure, and number of parameters, replacing the constant gain with a gain computed from local environmental data increased R² from 0.61 to 0.65, while reducing RMSE from 1.20 to 1.05 units, indicating that using local environmental information in the prediction head improved accuracy.

改写：

> Local environmental conditioning improved prediction accuracy. We compared gains computed from local environmental data with a constant-gain control. Both configurations used the same encoder architecture and prediction-head structure and had the same number of parameters. R² increased from 0.61 to 0.65, while RMSE decreased from 1.20 to 1.05 units.

发现先行，随后说明比较方式与控制条件，最后给数字。参数量相同不等于模型权重固定，改写时要保留这一差别。这里的数值为演示用数值；实际写作必须使用核定结果和真实单位。

## 3. 少辩护，但保留必要信息

原句：

> Although this experiment does not address every possible operating condition, it may potentially provide some evidence that the model could be useful in the evaluated regions.

仅凭这句话不能确定具体发现。若提供的事实是“模型在四个评价区域中有三个区域的RMSE低于对照”，可以写：

> The model achieved a lower RMSE than the baseline in three of the four evaluated regions.

具体事实直接说明支持范围。没有给出这项事实时，不能自行补成“三个区域”或“模型有效”。

## 4. 连接词不能代替真实逻辑

不佳：

> The model uses satellite observations. Therefore, we divided the data into five spatial folds.

两句没有建立因果关系。若本段需要同时介绍输入和评价，可以写：

> The model uses satellite observations to characterize crop growth. To evaluate its performance across regions, we used five spatial folds.

后句明确从模型输入转向评价目的。如果当前段只讲输入，应把第二句移到评价设计段，而不是硬加过渡。

## 5. 短句不能丢掉对象

不佳：

> The encoder extracts features. We calculate weights. The results improve.

读者不知道权重作用于什么，也不知道与谁比较。已知的实际流程若为“对各时段特征加权，产生季节表征，再用于预测”，可写：

> The encoder extracts a feature vector for each observation period. A pooling layer weights these vectors and combines them into a seasonal representation. The prediction head uses this representation to estimate yield.

没有给出性能证据，就不保留空泛的“结果改善”。结构说明也不自动证明某个模块带来了增益。

## 6. 保留尺度和量词

原意：模型在两年合并评价中R²较高，并且网格空间排序与遥感长势大体一致。

可以写：

> The model achieved a higher R² in the pooled two-year county-level evaluation. Its grid-level yield rankings were also broadly consistent with remotely sensed crop conditions.

不能改成“每年都更好”或“网格精度经过实测验证”。数字没变，不代表科学含义就没有变化。
