---
name: badge-vector-fabrication
description: 将分层 PSD、原图或已有徽章 Rhino 模型转为可编辑矢量、分层浮雕和加工文件。用于发缕遮挡、饰件和水晶、花卉线稿、独立金属底座、整件材质分色及剖面，支持人物精修、独立服饰、卷曲茎叶、原图差异核查及 A3 图册编排。
---

# 徽章转矢量加工文件

**出图入口**　按项目选择工具，执行[统一出图规则](references/rhino9-output.md)。

## 使用范围

先确认本次输入、尺寸、允许改动的图层和交付格式。M62 按 [R29 验收要点](references/r29.md) 执行，保留 [R25 边界检查](references/M62-R25/negative-list.md)。下文旧版尺寸、色数、页数和造型只用于案例复查，新项目按实际要求替换。

## 工作方法

先确定本次验收版本、尺寸、遮挡和允许的变更。分别维护实体几何、分色及图册。裸件必须关掉纹理验证。每次改形后同步两款，回读 STL、3DM 和出图，禁止沿用旧版几何配新版图。

参阅 [M62 项目基准与检查方法](references/M62-R23/guide.md)。同案以最新委托及本节为准，历史参数仅供追溯。



## 浮雕必检流程（首次建模和改版均执行）

1. **先列部件。** 对照确认稿按每款建立清单，记录部件编号、来源、图层、对象名、遮挡顺序、承托对象和加工方式。人物徽章逐项核对头发（前后发束）、身体（脸、颈、服装及领片）、装饰（花叶、饰带、星饰等）、水钻（钻体与镶座分开）、眼睛、背景与支撑。按实际图案增补，缺项写明依据。可见眼部必须执行[眼部提线与雕刻](../badge-portrait-vectorization/SKILL.md)。
2. **逐件雕刻。** 每个部件先保存独立可编辑母线、面或刀体，再生成对应几何，按清单命名。局部高度场限于单件内部。禁止整图共用一张高度图直接生成主体后再按颜色拆层。保留独立分层母版，合件从副本生成，活动件和参考钻体按装配关系单独处理。
3. **合并前回读。** 逐款重开分层 3DM，按清单匹配真实对象，输出层名、对象名、ID、包围盒和几何有效性。逐组独显并隐藏，关贴图确认轮廓和起伏；对负刻刀体检查切削前后剖面。空层、重复整件占位、只有颜色或缺少独立编辑源均退回分件步骤。仅有合件时标记缺少母版并重建所需部件。
4. **合并后再验。** 逐件检查承托至主体的连续路径，重点查小星、睫尖和镶座，排除仅点线相触。逐款回读加工件，按预期活动件数量核对连通体、闭合、自交、外形、厚度及局部细节。附分件清单、独显图、接触检查与回读结果。任一项未核验不得标为通过。

回归反例：R05 仅有 Body 和 Drop，整件闭合也无法证明人物分件完成。以下为分层母版初筛，运行 `python3 check_parts.py 分层.3dm 清单.csv`，依赖 rhino3dm。清单须从设计阶段独立维护，按款列出所有预期几何的 Layer、Object 两列，使用唯一组合。初筛通过后仍须执行上述视觉与结构检查。

```python
import csv, sys, rhino3dm as rh
from collections import Counter
doc = rh.File3dm.Read(sys.argv[1])
if doc is None:
    sys.exit("无法读取母版")
with open(sys.argv[2], encoding="utf-8-sig", newline="") as f:
    expected = Counter((r["Layer"], r["Object"]) for r in csv.DictReader(f))
if not expected or any(n != 1 or not all(k) for k, n in expected.items()):
    sys.exit("清单为空、重名或缺少名称")
layers = {l.Index: l.Name for l in doc.Layers}
actual = Counter()
for obj in doc.Objects:
    a = obj.Attributes
    key = (layers.get(a.LayerIndex), a.Name)
    if key in expected:
        g = obj.Geometry
        if not g.IsValid or not isinstance(g, (rh.Mesh, rh.Brep, rh.Curve, rh.Surface, rh.Extrusion)):
            sys.exit(f"无效或非预期几何 {key}")
        actual[key] += 1
if actual != expected:
    sys.exit(f"缺失 {expected-actual} 重复 {actual-expected}")
print("清单匹配", len(actual))
```

## 专项技能

- 衣身三色四边形、黑领、白色分格与衣料遮挡，读[徽章服饰设计](../badge-garment-vectorization/SKILL.md)。
- 月牙花茎、卷叶生长及扭转切面饰带，读[徽章茎叶与饰带](../badge-stem-leaf-vectorization/SKILL.md)。
- 整册编排、封面章首页、页码迁移和缺页核验，读[徽章图册排版](../badge-design-atlas-layout/SKILL.md)。

- 发缕改形、补密度、调整遮挡时，读 [徽章发缕与遮挡](../badge-hair-vectorization/SKILL.md)。
- 金属饰件、海棠发饰或水晶的轮廓与剖面修订，读 [徽章饰件与水晶](../badge-ornament-vectorization/SKILL.md)。发饰与发缕的叠压由两项协同。
- 整朵花、散瓣、瓣尖函数曲线、叠瓣和花心重描，读 [徽章花卉与散瓣](../badge-floral-vectorization/SKILL.md)。
- 独立椭圆背板、竖栅、承托关系和底座单件图，读 [徽章独立金属底座](../badge-metal-base/SKILL.md)。
- 整件叠合俯视、下层轮廓透出和可见材质分色，读 [徽章整件材质分色](../badge-material-color-map/SKILL.md)。
- 五官、颌颈与肤色平涂，读 [徽章面部与颌颈](../badge-portrait-vectorization/SKILL.md)。
- 印刷线宽、原图断点及收口，读 [徽章描边专题](../badge-print-outlines/SKILL.md)。
- 检查整件或部件与原图的差异、统计差异和量化重合率，读 [徽章原图差异核查](../badge-reference-audit/SKILL.md)。局部修订交付前核对改动及相邻遮挡。
- 需要新建两款外廓、统一比例和正式三视图时，配合 `rhino-badge-three-views`。Mac 上操作 Rhino 时配合 `rhino9-official-guide`，先核验 MCP 文档和目标版本。

## 基准和交付

1. 确认用户指定或最后一次验收的 3DM、PSD 和加工图版次。优先读 PSD 的独立图层和透明边界，用合成图观察叠放，用源图局部判断造型。已确认的部件视为修订范围外，更新时保护其对象 ID、包围盒及图层。
2. 同一款的模型、分色和剖面共用坐标。多规格按同一 XY 比例整件缩放，标高、总厚和工艺余量独立确定。清理线稿时按作用区分外形、遮挡边、分色边和参考线。
3. 从同版 Rhino 几何导出标注正、俯、右视图。分色详图与局部剖面采用相同材料代号，标出剖切位置、基准和标高。厚度方向放大时分别写清横、竖比例。颜色处理线与带厚度的独立镶件以不同图例表达。具体材质或工艺参数未确认时，用建议或待定标记。
4. 保存后重读 3DM，检查两款外廓及总厚、实体闭合、层位和保留区域。放大核对发缕与叠瓣边、饰件轮廓、圆形水晶、独立底座及材质分区。整套 PDF 与 3DM 用相同版号，同时交付，局部预览按需提供。

本次案例的已确认要求包括保留发型、每缕双边成对、头顶疏而清楚、下半部发支更密、金属饰件的直边与对称形优先，以及圆心水晶为正圆。案例的配色、石径、标高和规格作为参考，按新任务的实际要求确认。

## 审阅文件编号

所有交付文件名、文档标题、章节标题和每张图均使用结构化序号，正文段落可不编号。同一部位在原图、当前稿及叠图间共用主编号，以 A、B、C 区分；编号直接印在对应图片旁，局部放大、剖面及独立预览也各有图号。后续修订保留部位编号，新增图顺延。

## 版本交接
局部修订先记下所用原图、最后确认的设计源、受影响部件和引用这些部件的图号。分开维护二维设计版、已回读的 Rhino 版及归档技术图；纯排版改版只迁移图页和引用。正式加工交付按同版模型回读，审阅合册允许含归档图并逐页标注。已确认曲线、蒙版、坐标变换、装配关系和出图入口随项目保存为可重用源文件；临时目录或导出 PDF 里的局部截图仅供预览。最终状态以实际核验的产物为准。

## 建模与验收

由几何母版重建并从同版模型出图。 执行[M28 几何母版与 M49 设计验收](references/m28-geometry.md)。
