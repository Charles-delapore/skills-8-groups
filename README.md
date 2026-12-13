# geo-atlas-skills

`geo-atlas-skills`（v0.1.0，MIT 许可证）是地理工具图谱的领域 Skill 仓库，按三层渐进式披露架构组织：

- **Tier 1（常驻导航面）**：8 组 `SKILL.md` Frontmatter（每条 `description` ≤60 tokens）。
- **Tier 2（按需载入）**：命中后载入对应组的 `SKILL.md` 正文（适用范围与格子、决策树、CRS 纪律、典型链条、避坑清单）。
- **Tier 3（按需查阅/执行）**：`references/catalog.md`（参数与工具目录）与 `scripts/`（高频多步组合脚本骨架）。

## 8 组 Skill 一览与触发语总表

| Skill 组 | 安全标记 | 覆盖行域 | 触发语 | 组合脚本 |
|---|---|---|---|---|
| `geo-terrain` | VERIFIED | A 行 + H2-3 | 地形、高程、DEM、坡度、地貌、SRTM | `scripts/chain_dem_to_ls.py` |
| `geo-hydro` | VERIFIED | B 行 | 水文、潮位、流量、洪涝、径流 | `scripts/chain_tide_to_flood.py` |
| `geo-mobility` | VERIFIED | C 行 + H2-3 | 交通、GTFS、公交、轨迹、路网、社区发现 | `scripts/chain_gtfs_to_access.py` |
| `geo-socio-health` | VERIFIED | D 行 | 人口、普查、医疗可达、空间聚类、健康地理 | `scripts/chain_scan_to_cluster.py` |
| `geo-hgis-narrative` | VERIFIED | E 行 | 明史、CBDB、CHGIS、古舆图配准、故事地图、数字人文 | `scripts/chain_archive_to_story.py` |
| `geo-ecology` | VERIFIED | F 行 | 生态、景观格局、连通性、土地覆盖、土壤 | `scripts/chain_lulc_to_metrics.py` |
| `geo-multimodal-fusion` | VERIFIED | 贯穿线 ① | 多源、多模态、融合、配准、锐化、点云 | `scripts/chain_raster_to_fusion.py` |
| `geo-publish-qgis` | VERIFIED | H3-5/6 + ⑥ 列 | 发布、制图、QGIS、出版、元数据、服务 | `scripts/chain_result_to_publish.py` |

## 安全标记规则（VERIFIED / UNTRUSTED）

- **VERIFIED**：本仓库内全部 8 组自有 Skill 均标记为 `VERIFIED`。
- **UNTRUSTED**：凡来自外部社区的 Skill 一律标记为 `UNTRUSTED`；**本仓库不收录任何外部社区 Skill**。

## 与注册表的同步说明

本包与 `registry-atlas-build` 并行开发，当前各组 `references/catalog.md` 仅收录本包附录的 10 个示范工具（未覆盖组留空并注明待第 2–5 批补齐）。合入时将以 `geo-atlas-registry` 为单一事实源统一刷新全部 `catalog.md`。

## 许可证

MIT License，详见 [LICENSE](LICENSE)。
