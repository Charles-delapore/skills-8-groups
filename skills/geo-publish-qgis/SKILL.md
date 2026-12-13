---
name: geo-publish-qgis
description: "VERIFIED 发布、制图、QGIS、出版、元数据与地理服务交付任务导航。"
trust_level: VERIFIED
triggers:
  - 发布
  - 制图
  - QGIS
  - 出版
  - 元数据
  - 服务
---

# geo-publish-qgis（VERIFIED）

## 1. 适用范围与格子

- 覆盖行域：H3-5/6 + ⑥ 列（制图出版、元数据打包、QGIS 交付与服务发布）
- 安全标记：`VERIFIED`（自有领域 Skill，不收录外部社区 Skill）。
- 状态说明：本 Skill 中标注“（在途/提名，未完成）”或“（采纳/未核验）”的工具尚未在本批完成或未独立核验，调用前须先经注册表确认可用性。

## 2. 决策树

接到本领域任务时，先向用户或上游上下文确认以下三个问题：

1. 交付目标是科研可复现 FAIR 发布包、开放标准容器（GeoPackage/COG/PMTiles），还是 QGIS 桌面审图与出版布局？
2. 是否已备齐项目元数据（作者、版本、许可证、坐标系与数据来源说明）？
3. 当前环境是否具备可用 QGIS 实例（离线沙箱无 QGIS 时须跳过桌面渲染，仅生成中间成果）？

## 3. CRS 与坐标纪律

- 出版制图须根据区域尺度选择合适的投影（避免用 Web Mercator 做面积对比专题图），并在图面元数据中写明 EPSG 编码。
- 交付容器（GeoPackage/COG/PMTiles）必须内嵌完整 CRS 定义（WKT2/EPSG），禁止输出无 CRS 的裸图层。
- 元数据文件（CodeMeta、CITATION.cff、MCF/ISO 19139）中记录的空间范围（bbox）应统一换算为 WGS-84 经纬度。

## 4. 典型链条

1. 决策至发布出图链：`spatial-mcda`（在途/提名，未完成）多准则空间决策 → `geo-fair-publish`（在途/提名，未完成）生成 FAIR 元数据与容器清单 → QGIS（线下桌面环境）审图与出版出图。
2. 标准容器质检与打包链：校验 GeoPackage/COG/PMTiles 魔数与 CRS → 输出 `manifest.json` 与引文元数据（未核验：完整 ISO 19139 合规性需线下验证）。

## 5. 避坑清单

- 大批量栅格处理、海量地址清洗、远程抓取任务走 context: fork 派子智能体执行，不得在主会话里跑。
- 将仅完成骨架生成的 ISO 19139 / GeoDCAT-AP 元数据宣称为已通过完整标准合规校验，属于严重失实。
- 在无 QGIS 的离线环境中强行调用桌面桥接而不降级处理，会导致流程中断。
