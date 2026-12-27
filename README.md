# M62 · 花卉人物浮雕徽章

从一张 AI 概念图到两种尺寸的浮雕模型。沿着发丝、花瓣和衣褶，可以看到彩色插画怎样转化成裸件上可辨识的起伏和刻线。

![从左至右为概念图、R25 分色工作稿、R29 裸件](assets/story.jpg)

[完整设计册 · 25 页](design/M62-R29-Complete.pdf) · [修改详图](design/R29-details.pdf) · [分层与版本](docs/process.md) · [制造核对](docs/fabrication.md)

## 徽章设计 Skills

[13 项技能与使用说明](skills/README.md) · [安装清单](skills.txt) · [R29 验收要点](skills/badge-vector-fabrication/references/r29.md)

将 `skills/` 下的技能文件夹一起复制到项目的 `.agents/skills/`。从 [分层与浮雕](skills/badge-vector-fabrication/SKILL.md) 开始，按需选择人物、花卉、饰件与材质专项，最后用 [Rhino 三视图](skills/rhino-badge-three-views/SKILL.md) 和 [方案册排版](skills/badge-design-atlas-layout/SKILL.md) 交付。运行 `python3 smoke.py` 可检查技能索引、链接和两款示例模型。

## 选择模型

尺寸单位为毫米。下载 STL 时选择原始文件，导入后先核对外宽。两款孔径和水钻配置不同，请分别使用对应文件。

| 版本 | 裸件包围盒 | Rhino 8 | STL | 孔位图 |
|---|---|---|---|---|
| A | 43 × 60.448 × 0.480 | [3DM](models/43mm/Badge43.3dm) | [STL](models/43mm/Badge43.stl) | [SVG](manufacturing/Bore43.svg) |
| B | 55 × 77.317 × 0.480 | [3DM](models/55mm/Badge55.3dm) | [STL](models/55mm/Badge55.stl) | [SVG](manufacturing/Bore55.svg) |

[Blender 双款场景](models/Bare.blend) 适合检查整体起伏。[A 款正视图](assets/Full43.png) 和 [B 款正视图](assets/Full55.png) 可直接预览。3DM 保存网格和孔位辅助圆。这里提供定稿几何，没有完整参数化建模历史。STL 不含配色。

**打样前请暂停核对厚度。** R29 裸件实测 0.48 mm，厂家图标注 2.3 mm，尚无确认剖面。请勿直接据此开模。

## 本地核对

在仓库根目录运行 `python3 tools/check.py`。仅需 Python 3.9 及以上标准库。脚本检查二进制 STL 长度和外廓、两款各六处孔位的 SVG 与表格坐标、孔径及用钻数量。它不检测 STL 内的孔形、铸造公差或实际装配。

## 许可证

本项目采用 [MIT 许可证](LICENSE)。适用范围见[权利说明](RIGHTS.md)。
