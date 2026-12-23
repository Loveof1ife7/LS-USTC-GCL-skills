**VVGT Introduction：通用叙事逻辑标注示例**

示例论文：**VVGT: Visual Volume-Grounded Transformer**。原文来自 `FeedforwardVolume-SIG2026/sections/intro.tex`。英文原文以引用块呈现，仅将 LaTeX 排版转换为 Markdown，保留原有措辞和引用键；叙事标注放在对应原文之后。

本例使用的通用推理链是：

**重要目标 → 现有瓶颈 → 突破契机 → 深层障碍 → 关键洞察 → 方案与验证。**

这条链用于逐步建立研究必要性与方案合理性。步骤可以跨越多个段落，一个段落也可以承担多个步骤。

| 步骤 | 需要建立的逻辑 | 在 VVGT 引言中的位置 |
| --- | --- | --- |
| 1. 重要目标 | 某种能力值得获得 | 第 1 段：体可视化的应用价值与效率需求 |
| 2. 现有瓶颈 | 已有进展仍依赖关键代价或限制条件 | 第 1–2 段：DVR 的成本，以及体数据 Gaussian 表示的逐场景优化成本 |
| 3. 突破契机 | 新进展使解除约束成为可能 | 第 3 段及研究问题：前馈重建带来单次推理的可能 |
| 4. 深层障碍 | 新进展的成立假设与目标问题存在失配 | 第 4 段：表面对应假设与体渲染的多位置累积机制不匹配 |
| 5. 关键洞察 | 找到解除失配所需改变的表示或关系 | 第 5 段：隐含于联合建模 2D 外观、3D 几何及其对齐关系的设计中 |
| 6. 方案与验证 | 将洞察落实为方法，并用结果回应初始目标 | 第 5 段与贡献列表：DTN、VGF，以及质量与转换时间的结果概述 |

**原文第 1 段**

> Volumetric visualization plays a central role in scientific discovery and engineering analysis, supporting applications ranging from medical imaging (e.g., CT and MRI) [`klacansky2017openscivis`, `niedermayr2024novel`] to large-scale simulations in fluid dynamics [`Jakob20`, `li2008public`], climate science [`athawale2024uncertainty`], and planetary-scale systems [`li2024paramsdrag`]. For decades, Direct Volume Rendering (DVR) has been a canonical approach to volumetric visualization. DVR is commonly applied to volumetric fields represented by dense voxel grids and can incur substantial memory, bandwidth, and sampling costs as data resolution and complexity grow. Although GPU hardware and algorithmic acceleration have substantially improved rendering performance, efficiently handling large and complex volumes remains an important challenge. [`niedermayr2024novel`].

**叙事标注：步骤 1「重要目标」，并引出步骤 2「现有瓶颈」。**

- **本段的推理：** 先通过科学研究、医学和工程应用建立体可视化的价值，再指出随着数据规模与复杂度增长，获得这种能力仍伴随内存、带宽和采样成本。
- **通用功能：** 建立一个值得追求、尚未充分实现的目标，使读者认可继续改进的必要性。
- **向下推进：** 既然现有主流路径仍有成本，就需要寻找新的技术路径。下一段由此引入 Gaussian 表示。

**原文第 2 段**

> Recent progress in explicit radiance representations, most notably 3D Gaussian Splatting (3DGS) [`kerbl3Dgaussians`], provides a complementary representation for efficient rendering. volumetric content can be transformed into a sparse, render-efficient representation that rendering cost depends primarily on the resulting primitive count rather than directly on the resolution of the source voxel grid, thereby enabling real-time rendering with high visual fidelity. This shift has sparked growing interest in applying Gaussian-based representations to volumetric visualization. However, existing 3DGS-based volumetric approaches commonly rely on per-scene iterative optimization [`tang2025ivrgs`, `TexGS-VolVis`, `VolSegGS`, `ai2025nli4volvis`, `niedermayr2024novel`]. They typically convert volumetric data into multi-view images and estimate Gaussian parameters via per-scene, iterative optimization. While effective in controlled settings, this process incurs substantial computational cost, scales poorly with data size, and precludes interactive workflows such as rapid exploration, transfer-function editing, or deployment on resource-limited platforms.

**叙事标注：步骤 2「现有瓶颈」的聚焦；段内包含一次「进展 → 剩余代价」的转折。**

- **本段的推理：** Gaussian 表示提供了高效渲染的可能，但构建这种表示仍依赖逐场景迭代优化。论证由宽泛的效率需求收窄到表示转换的成本。
- **通用功能：** 承认现有进展已经带来的收益，再识别获取这些收益仍需付出的关键代价。这样就能形成具体的改进目标：保留已有能力，同时降低其获取成本。
- **向下推进：** 当瓶颈被定位为逐场景优化，下一步便有理由寻找能够替代迭代优化的技术。

**原文第 3 段及独立列出的研究问题**

> In parallel, feed-forward reconstruction approaches [`wang2025vggt`, `jiang2025anysplat`, `tokengs2026`] have shown that explicit 3D representations can be inferred directly via a single network forward pass, eliminating the need for costly optimization. These methods have demonstrated efficient inference and generalization in surface-based reconstruction and view synthesis. These developments raise a fundamental question for visualization research:
>
> *Can a feed-forward Gaussian Splatting framework efficiently convert volumetric data into a renderable 3DGS representation while avoiding iterative per-scene optimization?*

**叙事标注：步骤 3「突破契机」，并将前面的需求转化为明确研究问题。**

- **本段的推理：** 前馈重建已经展示出单次网络推理构建三维表示的可能，因此有理由探索能否将这种能力用于体数据到 Gaussian 表示的转换。
- **通用功能：** 为前面的改进愿望提供技术依据，说明为什么现在可以重新尝试解决这个瓶颈。
- **研究问题的作用：** 把已有需求与新技术机会合并成一个可回答的命题：能否实现目标转换，同时避免逐场景迭代优化？
- **向下推进：** 一旦提出将新技术用于目标问题，就需要解释直接迁移仍会遇到什么困难。

**原文第 4 段**

> Answering this question is fundamentally non-trivial. First, a single pixel in volumetric rendering accumulates contributions from multiple spatial locations along a ray, rather than corresponding to a unique surface point. As a result, surface-centric priors—such as per-pixel Gaussian prediction or manifold-constrained geometry—are inadequate by construction. Second, faithfully capturing volumetric structure necessitates reasoning over distributed 3D density and appearance, demanding a tight coupling between multi-view observations and volumetric geometry. Directly applying existing surface-oriented feed-forward models to this setting is therefore challenging.

**叙事标注：步骤 4「深层障碍」。**

- **本段的推理：** 体渲染的一个像素会累积沿射线多个位置的贡献，这与已有表面导向方法所采用的对应关系和几何先验存在失配；体结构的重建还要求联合处理分布式几何与多视图外观。
- **通用功能：** 找到新技术的隐含假设与目标问题的实际机制之间的差异。这个差异说明，前面的技术机会需要进一步的研究与设计才能兑现。
- **向下推进：** 后续方案需要回应这里提出的障碍：如何表达体内分布式结构，以及如何将多视图观察与这些结构建立联系。挑战由此成为方法设计的依据。

**原文第 5 段**

> In this work, we propose Visual Volume-Grounded Transformer (VVGT), a feed-forward framework for converting a pre-classified RGBA volume and calibrated multi-view images into a 3DGS representation in a single forward pass, motivated by its its high-performance rendering capability (see Fig. `fig:teaser`). VVGT consists of two key components. First, we introduce a **Dual-Transformer Network (DTN)** architecture that effectively leverages both 2D appearance information and 3D geometric information. Specifically, we employ a 2D Transformer network to extract appearance features from multi-view images, and a 3D Transformer network to extract geometric features from Gaussians initialized via opacity-based sampling. Second, we propose **Volume Geometry Forcing (VGF)**, a simple yet effective mechanism that encourages multi-view 2D information to be internalized into 3D Gaussian representations. To this end, we introduce an epipolar attention mechanism that aligns the 2D and 3D representations, forcing the initialized Gaussians to learn accurate attributes and thereby enabling high-quality volumetric scene visualization. Experiments on simulated scientific and clinical CT volumes show that VVGT improves rendering quality over the evaluated feed-forward baselines and remains competitive with optimization-based 3DGS methods while substantially reducing conversion time. These results demonstrate the effectiveness of VVGT as a feed-forward approach for constructing volume-derived 3DGS representations.

**叙事标注：步骤 5「关键洞察」与步骤 6「方案与验证」集中出现。**

- **步骤 5，关键洞察：** 从方法描述可以归纳出，解决问题需要联合表达 3D 体几何与 2D 多视图外观，并建立二者的对齐关系。原文将这一层想法包含在组件说明中，没有单独用一句话提出；这里的洞察表述是对其设计逻辑的抽取。
- **步骤 6，方案：** DTN 分别提取外观与几何特征，VGF 通过 attention 建立二者之间的信息联系。这些组件分别回应前一段提出的结构表达与观察对齐需求。
- **步骤 6，验证：** 段末用实验结果概述回应前面的目标：相对于所评估的前馈基线改善质量，相对于优化方法保持有竞争力的质量，同时降低转换时间。具体证据由后文实验展开。
- **通用功能：** 先让读者理解需要改变什么，再解释设计如何实现这种改变，最后说明结果是否兑现了最初的承诺。

**原文贡献列表**

> Our main contributions are summarized as follows:
>
> - We present the **Visual Volume-Grounded Transformer**, the first feed-forward framework that directly maps volumetric data to a 3D Gaussian Splatting (3DGS) representation, enabling efficient Volume-to-Gaussians conversion without time-consuming per-scene optimization.
> - We propose **Volume Geometry Forcing (VGF)**, a novel epipolar attention mechanism that aligns 2D multi-view appearance features with 3D Gaussian representations, without assuming a unique surface correspondence for each pixel and enabling accurate volumetric 3DGS prediction.
> - We demonstrate that VVGT improves rendering quality over the evaluated feed-forward baselines, provides competitive quality relative to optimization-based 3DGS methods, and substantially reduces per-scene conversion time on the evaluated simulated scientific and clinical CT volumes.

**叙事标注：将步骤 5–6 收束为读者应记住的贡献。**

- **第一项，框架贡献：** 对应最初提出的研究问题，概括本文提供了什么能力。
- **第二项，机制贡献：** 对应深层障碍与关键洞察，概括实现这种能力所需的关键设计。
- **第三项，验证贡献：** 对应目标与瓶颈，概括实验表明获得了哪些收益。

贡献列表把前面已经建立的「问题—洞察—方案—结果」压缩成三个便于记忆的结论。

**抽离具体技术后的同一条叙事**

> 我们希望实现一个重要目标。现有方法已经带来某种收益，但获取这种收益仍受关键代价或条件限制。近期的一项技术进展提供了突破机会。然而，这项技术依赖的假设与目标问题的实际机制存在失配，因此需要新的设计。我们的关键洞察是改变某种表示或信息关系，以解除这种失配。据此形成的方法，最终需要通过证据表明：原来的约束得到缓解，所需能力得到保留或提升。

本例可复用的推进关系是：**目标赋予瓶颈意义，瓶颈决定寻找什么机会，机会引出迁移障碍，障碍约束关键洞察，洞察支撑方法设计，验证回到最初的目标。**
