# 徽章设计 Skills

13 项技能以同级目录组织。先读[总流程](badge-vector-fabrication/SKILL.md)，再按部件选择专项。每个目录中的 SKILL.md 描述操作与验收方法。建模、渲染需要另备相应软件和可访问的工程文件。

[9∶16 手机图解](M62-guide.pdf) · [部署指令 TXT](deploy.txt)

![封面](figures/mobile-1.jpg)

## 安装与输入

1. 下载仓库并解压。使用 Codex 时，在目标项目根目录创建 `.agents/skills/`，把本目录下的 13 个技能文件夹直接复制进去，保留内部目录。在新会话中输入 `$badge-vector-fabrication`。其他支持 SKILL.md 的工具可按其技能目录规则安装。
2. 各专项共享总流程中的 references，并有跨目录引用，建议整套安装。已有同名技能时先备份并比较差异。仅阅读或运行检查时无需安装技能。
3. 提供原图、分层 PSD 或当前模型，写明尺寸单位、外廓、厚度口径、材料、标准钻表和允许修改的部位。保留上次确认版，另存工作副本。缺少图层时记录推断的遮挡关系。
4. 要求 Rhino 9 时才使用对应的专用出图流程。仓库 3DM 是 Rhino 8 网格，STL 按毫米导入。现有文件适合审阅，无法还原完整参数化历史。

## 选择技能

### 设计入口与校核

- [分层与浮雕总流程](badge-vector-fabrication/SKILL.md)　拆分原图、建立几何母版，管理多尺寸交付。
- [原图差异核查](badge-reference-audit/SKILL.md)　对齐原图和设计，区分缺件、误遮挡和明暗差异。
- [金属底座](badge-metal-base/SKILL.md)　独立处理外环、竖栅、支撑与镂空。

### 人物与装饰

- [头发](badge-hair-vectorization/SKILL.md)　按发束走向配对轮廓，分清刘海、后发与月牙的前后关系。
- [面部](badge-portrait-vectorization/SKILL.md)　校正眉睫、眼尾、下颌和领口填色接缝。
- [服饰](badge-garment-vectorization/SKILL.md)　沿前倾姿态拉伸不规则四边形，复核肩线。
- [花卉](badge-floral-vectorization/SKILL.md)　区分叠瓣、花蕊、散瓣和内勾边。
- [茎叶与饰带](badge-stem-leaf-vectorization/SKILL.md)　处理卷叶转折、叶缘连续性与内部划分。
- [饰件与水晶](badge-ornament-vectorization/SKILL.md)　核查六叶发饰、细环、中心钻和钻托。

### 工艺与出图

- [勾边](badge-print-outlines/SKILL.md)　区分印刷线、金属边与几何刻线。
- [材质分色](badge-material-color-map/SKILL.md)　统一色板，分离材质反光与实际色块。
- [Rhino 三视图](rhino-badge-three-views/SKILL.md)　按款标注外形、厚度和正投影视图。
- [方案册排版](badge-design-atlas-layout/SKILL.md)　编排分层、局部对照、钻位和剖面，检查图号与页码。

## 项目图解

[八页手机图解 PDF](M62-guide.pdf) · [复制 Codex / WorkBuddy 部署指令](deploy.txt)

这套技能把原画中的遮挡、勾边与饰品拆成可检查的建模任务。输入原图、尺寸和工艺条件，配合建模软件交付浮雕网格、图纸和用料表。M62 目前可交厂家评审，开模前须确认厚度。

### 原图和厂家输入条件

![原图和厂家输入条件](figures/mobile-2.jpg)

### 七组图层与前后遮挡

![七组图层与前后遮挡](figures/mobile-3.jpg)

### 面部边界修订

![面部边界修订](figures/mobile-4.jpg)

### 衣纹与花瓣雕刻

![衣纹与花瓣雕刻](figures/mobile-5.jpg)

### 裸件刻线对比

![裸件刻线对比](figures/mobile-6.jpg)

### 双尺寸标准钻选型

![双尺寸标准钻选型](figures/mobile-7.jpg)

### 模型和加工文件交付

![模型和加工文件交付](figures/mobile-8.jpg)

## 可直接使用的提示词

在仓库根目录试用，第一条只需现有公开文件。

> $badge-reference-audit 对照 assets/story.jpg、assets/Full43.png 和设计册第 18–20 页，逐项检查左肩分格、右下卷叶和百合内沿。列出部位、证据、差异及需从模型复查的项。不要改动文件。

提供自己的分层稿与模型后使用第二条。

> $badge-vector-fabrication 读取我提供的 PSD、上一版 3DM 和厂家规格。调用服饰与花卉专项，只补左肩可见断线和花瓣内勾边。锁定脸、发型和钻位。先输出遮挡关系及修改范围，再在副本中修形，交付前后同尺度对照、裸件斜光图和尺寸表。

## 验证

在仓库根目录执行以下命令。第一条使用 Python 3.9 以上标准库，检查技能索引、相对链接、两款 STL 外廓和钻位表。第二条需安装 Poppler 的 pdftotext，按独立清单核对 25 页图题。图像、字形及裁切仍需目视检查。

```sh
python3 smoke.py
python3 skills/badge-design-atlas-layout/scripts/check_atlas.py design/M62-R29-Complete.pdf skills/badge-design-atlas-layout/R29.tsv
```

[R29 验收要点](badge-vector-fabrication/references/r29.md)覆盖两款裸件。[R25 负面清单](badge-vector-fabrication/references/M62-R25/negative-list.md)保留面部边界对照。仓库 R25 彩图用于展示过程，下颌与归档定稿有差别，不用于像素验收。

只有持有 R23 或 R25 原版交付目录时才运行历史检查。建议在 Python 3.12 虚拟环境安装依赖。输入目录需含 Flat.png、Spec.csv、BOM.csv、Badge43.stl、Badge55.stl，R25 另需 Lashes.svg。公开仓库未附完整旧版模型。不要用 R29 替代历史稿或覆盖预期哈希。

```sh
python3 -m pip install -r requirements.txt
python3 skills/badge-vector-fabrication/scripts/check_r23.py /path/to/R23
python3 skills/badge-vector-fabrication/scripts/check_r25.py /path/to/R25
```
