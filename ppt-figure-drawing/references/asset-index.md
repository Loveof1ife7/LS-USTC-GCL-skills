# 参考素材索引

先按图的用途选择相关预览，再按需打开 PDF 或编辑源文件。

| 分类 | 目录 | CVPR27 当前收录 |
| --- | --- | --- |
| teaser：论文首图与整体故事 | `assets/teaser/` | Fig.1 |
| meth：方法、架构、流程与系统界面 | `assets/meth/` | Fig.2 v20 |
| exp：实验结果、定性比较与数据布局 | `assets/exp/` | Fig.3–4 |
| gallery：多案例、迭代轨迹与样本网格 | `assets/gallery/` | Fig.7–13 |

CVPR27 素材于 **2026-11-17** 按当前论文引用收录为独立副本。PDF、PPTX 和 SVG 保留源文件原始字节，PNG 从对应 PDF 的指定页渲染；后续修改论文不会自动更新这些快照。多页 PDF 和 PPT 共用一份文件，表中页码与幻灯片编号均从 1 开始。来源路径、页码、LaTeX 标签和文件校验值见[来源清单](sources/cvpr27/manifest.json)。2026-11-09 已有的旧版参考列在后文。

## teaser：论文首图

| 素材 | 文件 | 可参考的排版 |
| --- | --- | --- |
| CVPR27 Fig.1，四面板 teaser v22 | [预览](../assets/teaser/cvpr27/fig01-teaser-v22.png) · [PDF](../assets/teaser/cvpr27/fig01-teaser-v22.pdf) · [PPT](../assets/teaser/cvpr27/fig01-teaser-v22.pptx) | 上方用短流程交代离线数据构建与条件生成，下方并列医学 CT 和 ABC flow 的意图、渲染及对应局部细节；四个面板建立从方法到效果的阅读顺序。 |

PPT 保留原生文字、面板标签和连接符。复用其叙事密度与对齐方式时，根据当前工作重新选择贡献、样本和标签。

## meth：方法图

| 素材 | 文件 | 可参考的排版 |
| --- | --- | --- |
| CVPR27 Fig.2，方法总览 v20 | [预览](../assets/meth/cvpr27/fig02-method-v20.png) · [PDF](../assets/meth/cvpr27/fig02-method-v20.pdf) · [PPT](../assets/meth/cvpr27/fig02-method-v20.pptx) | 上下两层区分 Agent 数据集构建与条件生成；空间、直方图和语言提供全局条件，系数对齐分支提供局部特征；特征融合、扩散、解码与训练损失分区清楚。 |
| 历史 A4 架构示例 | [预览](../assets/meth/a4-architecture-example.png) | 原生模块、连接符与概念图标的组合。 |
| 历史 WF3 架构示例 | [预览](../assets/meth/wf3-final-architecture.png) | 横向主流程、并行路线和反馈回路；历史字体及画布尺寸见 drawing-reference.md 的说明。 |
| HiLSVA：系统总览 | [PDF](../assets/meth/hilsva/overview.pdf) | 多模块系统架构与工作流。 |
| HiLSVA：能力示例 | [PDF](../assets/meth/hilsva/example-features.pdf) | 多面板展示不同交互能力。 |
| HiLSVA：交互界面 | [PDF](../assets/meth/hilsva/interface.pdf) | 界面区域标注及对应功能说明。 |

CVPR27 Fig.2 的可编辑对象包括模块、标签、特征条和连接线。需要沿用当前构图时优先查看 v20；其模块数、术语和公式属于 VLTF 方法，复用时核对当前任务的实际关系。该素材沿用源文件画布及公式字体，新图仍遵循 SKILL.md 的尺寸和字体约定。

## exp：实验结果

| 素材 | 文件 | 可参考的排版 |
| --- | --- | --- |
| CVPR27 Fig.3，医学测试场景定性结果，当前无 split 标签版 | [预览](../assets/exp/cvpr27/fig03-medical-qualitative-test.png) · [PDF](../assets/exp/cvpr27/fig03-medical-qualitative-test.pdf) | 两列三行案例；输入体数据、teacher/model 渲染、匹配局部放大图与 opacity TF 的对应关系。 |
| CVPR27 Fig.4，科学测试场景定性结果 | [预览](../assets/exp/cvpr27/fig04-scientific-qualitative.png) · [PDF](../assets/exp/cvpr27/fig04-scientific-qualitative.pdf) · [PPT](../assets/exp/cvpr27/fig04-scientific-qualitative.pptx) | 两行五列场景；每个场景对比两种意图，上方渲染与下方 TF 曲线配对，标签、曲线颜色和线型对应。 |
| 历史上图下数据示例 | [预览](../assets/exp/sample-performance-layout.png) | 样本可视化与同一样本性能数据的纵向配对。 |
| HiLSVA：Foot 案例 | [PDF](../assets/exp/hilsva/foot.pdf) | 案例结果与过程展示。 |
| HiLSVA：Isabel 案例 | [PDF](../assets/exp/hilsva/isabel.pdf) | 案例结果与过程展示。 |
| HiLSVA：Tornado 案例 | [PDF](../assets/exp/hilsva/tornado.pdf) | 案例结果与过程展示。 |
| HiLSVA：Combustion 案例 | [图像](../assets/exp/hilsva/combustion.jpg) | 案例结果展示。 |
| HiLSVA：Half-cylinder 案例 | [PDF](../assets/exp/hilsva/half-cylinder.pdf) | 案例结果与过程展示。 |
| HiLSVA：问卷分布 | [PDF](sources/hilsva/figs/questionnaire_distribution.pdf) | 用户研究统计图。 |

Fig.3–4 的测试场景说明以当前图注为准。Fig.3 收录当前引用的 `medical-qualitative-no-examples-label.pdf`，已有训练集标签版另存于历史参考；本次未找到 Fig.3 的对应 PPT。Fig.4 的 PDF/PPT 与既有导出记录一致，沿用原副本。

这些图下方的曲线是 **opacity TF**，借鉴的是渲染与对应曲线的布局，曲线本身不表示性能指标。保留原图的坐标、方法名称、线型、比较条件及上下对应关系。

## gallery：案例、轨迹与样本网格

| 素材 | 文件 | 可参考的排版 |
| --- | --- | --- |
| CVPR27 Fig.7，Agent 修改前后案例 01–04 | [预览](../assets/gallery/cvpr27/fig07-agent-refinement.png) · [PDF 第 1 页](../assets/gallery/cvpr27/fig07-09-agent-construction.pdf#page=1) · [PPT 第 1 页](../assets/gallery/cvpr27/fig07-09-agent-construction.pptx) | 2×2 案例，每例以意图、提案、初始渲染、修改后渲染、修订和评审卡片呈现一次修改。 |
| CVPR27 Fig.8，Agent 修改前后案例 05–08 | [预览](../assets/gallery/cvpr27/fig08-agent-refinement-continued.png) · [PDF 第 2 页](../assets/gallery/cvpr27/fig07-09-agent-construction.pdf#page=2) · [PPT 第 2 页](../assets/gallery/cvpr27/fig07-09-agent-construction.pptx) | 沿用 Fig.7 的等宽卡片、意图标题、语义配色和曲线位置，扩展到不同科学与医学案例。 |
| CVPR27 Fig.9，Agent 多轮决策轨迹 | [预览](../assets/gallery/cvpr27/fig09-agent-decision-traces.png) · [PDF 第 3 页](../assets/gallery/cvpr27/fig07-09-agent-construction.pdf#page=3) · [PPT 第 3 页](../assets/gallery/cvpr27/fig07-09-agent-construction.pptx) | 上下两条轨迹各跟踪一个观察意图；列按评审轮次展开，依次对应 Agent 提案、渲染与 TF、Reviewer 反馈。两条轨迹分别有五轮和四轮。 |
| CVPR27 Fig.10，医学训练样本 gallery，第一页 | [预览](../assets/gallery/cvpr27/fig10-medical-training-gallery.png) · [PDF 第 1 页](../assets/gallery/cvpr27/fig10-11-medical-training-gallery.pdf#page=1) · [SVG](../assets/gallery/cvpr27/fig10-medical-training-gallery.svg) | 4×4 网格，每格依次为短标题、意图、体渲染、预测 opacity TF 和标量色条；统一列宽与底部曲线基线。 |
| CVPR27 Fig.11，医学训练样本 gallery，第二页 | [预览](../assets/gallery/cvpr27/fig11-medical-training-gallery-continued.png) · [PDF 第 2 页](../assets/gallery/cvpr27/fig10-11-medical-training-gallery.pdf#page=2) · [SVG](../assets/gallery/cvpr27/fig11-medical-training-gallery-continued.svg) | 延续同一 4×4 网格与图文层次，展示更多解剖结构及观察意图。 |
| CVPR27 Fig.12，科学训练样本 gallery，第一页 | [预览](../assets/gallery/cvpr27/fig12-scientific-training-gallery.png) · [PDF 第 1 页](../assets/gallery/cvpr27/fig12-13-scientific-training-gallery.pdf#page=1) · [SVG](../assets/gallery/cvpr27/fig12-scientific-training-gallery.svg) | 4×4 多数据集网格，以一致面板尺寸组织不同形态的科学体数据、意图及对应 TF。 |
| CVPR27 Fig.13，科学训练样本 gallery，第二页 | [预览](../assets/gallery/cvpr27/fig13-scientific-training-gallery-continued.png) · [PDF 第 2 页](../assets/gallery/cvpr27/fig12-13-scientific-training-gallery.pdf#page=2) · [SVG](../assets/gallery/cvpr27/fig13-scientific-training-gallery-continued.svg) | 延续 Fig.12 的层次、留白和曲线位置，适合展示跨数据集的案例多样性。 |

Fig.7–9 共用三页原生 PPT，文字、卡片和连接线可编辑；蓝色和紫色卡片均表示同一个 TF Search Agent 的提案与修订，Reviewer 是另一个角色。复用布局时保留真实的轮次、反馈关系和案例对应。图中的搜索评审记录与正式 teacher 接纳条件各有其原始含义。

Fig.10–13 为回顾性选择的训练样本，视角、裁剪和 RGB map 用于展示；标量按体数据归一化，opacity 轴范围与显示尺度随面板变化。曲线和色条随其原样本一起使用，跨面板的视觉大小或颜色不直接表达统一的量化比较。该组未找到 PPT，收录原始多页 PDF 及项目中已有的四份自包含 SVG；SVG 保留其源图的矢量结构与嵌入图片。

## 既有 CVPR27 参考

以下为原有 2026-11-09 快照，保留文件与路径供历史版本或额外比较布局参考。当前方法图与医学结果图优先使用上文的 v20 和无 split 标签版。

| 素材 | 文件 | 来源 |
| --- | --- | --- |
| Fig.2，方法总览旧版 v19 | [预览](../assets/meth/cvpr27/fig02-method-v19.png) · [PDF](../assets/meth/cvpr27/fig02-method-v19.pdf) · [PPT](../assets/meth/cvpr27/fig02-method-v19.pptx) | `figures/Q3_ice_blue_fusion_v19.pdf`、`assets/Q3_ice_blue_fusion_v19.pptx`；收录时引用在 `sec/2_prelim.tex`。 |
| Fig.3，旧版医学结果图 | [预览](../assets/exp/cvpr27/fig03-medical-qualitative.png) · [PDF](../assets/exp/cvpr27/fig03-medical-qualitative.pdf) | `figures/train-qualitative-main.pdf`；收录时为回顾性筛选的训练集示例。 |
| Fig.5，GPT baseline 与 VLTF 比较，既有额外参考 | [预览](../assets/exp/cvpr27/fig05-baseline-comparison.png) · [PDF](../assets/exp/cvpr27/fig05-baseline-comparison.pdf) | `figures/gpt-vltf-three-scenes-wide.pdf`，标签 `fig:gpt_vltf_three_scenes`；图注在 `figures/gpt_vltf_three_scenes.tex`，未找到对应 PPT。三组场景、组内四种方法；全图、统一 ROI 与 TF 曲线纵向对齐。 |

## 来源与版本定位

CVPR27 项目：`/home/lqb7/project/overleaf/CVPR27`。图号核对自 `build/latex/main.aux`，并与当前 LaTeX 的图标签及引用文件对应；后续图号变化时以标签定位。[来源清单](sources/cvpr27/manifest.json)记录精确文件对应，相关图注源片段保存在 [sources/cvpr27/figures/teaser.tex](sources/cvpr27/figures/teaser.tex) 等相对路径中，供核对术语和使用条件。

| 图 | LaTeX 标签 | 原始文件，相对于项目根目录 |
| --- | --- | --- |
| Fig.1 | `fig:teaser` | `figures/vltf-teaser-panels-abcd-v22.pdf`；`assets/vltf-teaser-panels-abcd-v22.pptx`；[图注](sources/cvpr27/figures/teaser.tex)。 |
| Fig.2 | `fig:method_overview` | `figures/Q3_ice_blue_fusion_v20.pdf`；`assets/Q3_ice_blue_fusion_v20.pptx`；[图注](sources/cvpr27/figures/framework_overview_float.tex)。 |
| Fig.3 | `fig:medical_ct_qualitative` | `figures/medical-qualitative-no-examples-label.pdf`；[图注](sources/cvpr27/figures/medical_qualitative.tex)。 |
| Fig.4 | `fig:scientific_multi_intent` | `figures/scientific-layout-2x5.pdf`；`assets/scientific-layout-2x5.pptx`；[图注](sources/cvpr27/figures/scientific_qualitative.tex)。 |
| Fig.7 | `fig:dataset_agent_short_cases` | `figures/vltf-dataset-agent-cases-three-pages.pdf` 第 1 页；`assets/supp-agent-final/vltf-dataset-agent-cases-three-pages.pptx` 第 1 页；[图注](sources/cvpr27/figures/vltf_dataset_agent_traces.tex)。 |
| Fig.8 | `fig:dataset_agent_short_cases_continued` | 同一 Agent PDF/PPT 的第 2 页。 |
| Fig.9 | `fig:dataset_agent_long_cases` | 同一 Agent PDF/PPT 的第 3 页。 |
| Fig.10 | `fig:medical_training_gallery` | `figures/medical-nn-train-gallery-2pages-4x4-v2.pdf` 第 1 页；SVG 位于 `assets/medical-gallery-curation-20261029/`；[图注](sources/cvpr27/sec/C_additional_gallery.tex)。 |
| Fig.11 | `fig:medical_training_gallery_continued` | 同一医学 gallery PDF 的第 2 页；SVG 位于同一目录。 |
| Fig.12 | `fig:scientific_training_gallery` | `figures/scientific-nn-train-gallery-2pages-4x4-v1.pdf` 第 1 页；SVG 位于 `assets/scientific-gallery-sources-20261109/`；[图注](sources/cvpr27/sec/C_additional_gallery.tex)。 |
| Fig.13 | `fig:scientific_training_gallery_continued` | 同一科学 gallery PDF 的第 2 页；SVG 位于同一目录。 |

HiLSVA 原有完整论文源文件保留在 [references/sources/hilsva](sources/hilsva/main.tex)，其中 `figs/` 与 LaTeX 相对引用保持原样。分类目录中的 HiLSVA 图是这些原始图的副本；方法类依据其 overview、method 和 interface 内容，实验类依据 results 和 appendix 中的图用途划分。

WF3 示例的来源及历史样式差异见[样式、排版与编辑参考](drawing-reference.md)。这些素材用于选择构图与视觉表达；具体任务仍以用户当前文件、科学内容与最新要求为准。
