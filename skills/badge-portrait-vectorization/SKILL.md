---
name: badge-portrait-vectorization
description: 按分层 PSD 重描徽章人物的面部五官、颌颈浅影，保留人物比例并交付局部对照。
---

# 徽章面部与颌颈

**出图入口**　按项目选择工具，执行[统一出图规则](../badge-vector-fabrication/references/rhino9-output.md)。

## 使用范围

先确认本次输入、尺寸、允许改动的图层和交付格式。M62 按 [R29 验收要点](../badge-vector-fabrication/references/r29.md) 执行，保留 [R25 边界检查](../badge-vector-fabrication/references/M62-R25/negative-list.md)。下文旧版尺寸、色数、页数和造型只用于案例复查，新项目按实际要求替换。

## 工作方法

保留已确认的脸型和颌颈起伏。眉尾按刘海断开，睫毛、眼圈、瞳孔、耳廓、鼻唇沿表面浅刻。局部修改限定在目标区域，保留眼内反光。裸件放大检查眼鼻粘连及孤立碎线。

参阅 [M62 项目基准与检查方法](../badge-vector-fabrication/references/M62-R23/guide.md)。同案以最新委托及本节为准，历史参数仅供追溯。



- 从 PSD 人物层取结构，从合成图核对可见区。用户圈注用于定位，曲线取原图实际边界。ControlNet 可作人物线稿起点，再用原图定位眼角、瞳孔、眉峰、鼻翼、唇角与下颌。保持整件等比缩放，锁定已验收五官。
- 放大核对图右眼下缘与鼻梁。眼线收于眼白外缘，鼻侧线独立起笔，按原图留下肤色间隔。下颌及颈侧按实际接界勾边，颈侧在立领处收口。颌下暖影从下颌边起，内部用平涂色界。
- 面部默认用底肤色、一档低反差高光和一档近肤色浅阴影。脸颊大面平涂，发缘阴影贴发丝连续收窄。按用户圈注补刘海下、眉眼窝、鼻侧和颊边的真实阴影。唇下特例按 PSD 取局部暖色，保留上宽下收及与下唇间的浅肤色间隔。多档像素明暗稿可用于定位，印刷稿用少量平滑色区。比较去除碎色块后保留的主要形态。
- 衣领与颈部交界按[独立服饰专项](../badge-garment-vectorization/SKILL.md)协同核对。
- 面部章节提供同尺度对照，按需附眼鼻、颌颈、唇下放大图。描边按 [徽章描边专题](../badge-print-outlines/SKILL.md)，比较方法按 [原图差异核查](../badge-reference-audit/SKILL.md)。

## 建模与验收

鼻、唇和耳廓用独立矢量母线或填色带，核对曲率及与肤色共面时的可见性。 执行[M28 几何母版与 M49 设计验收](../badge-vector-fabrication/references/m28-geometry.md)。
