# 项目日志 — knowledge-base（全局）

## [2026-12-22 19:35] 3d 项目独立为 C:\AI\3Danimation

- **输入命令**: "C:\AI\knowledge-base\3d 把这个文件夹里的内容和项目 单独独立出一个项目 项目文件夹 C:\AI\3Danimation"
- **PROJECT_INDEX 变更**: 无（根索引未收录 3d）
- **关键发现**:
  1. `3d/` 从本仓库移除并独立为 `C:\AI\3Danimation`
  2. 脚本绝对路径由 `C:\AI\knowledge-base\3d` 更新为 `C:\AI\3Danimation`
  3. 新项目已建独立 GitHub 仓库 `jaojingomatic27-dev/3Danimation`
- **生成/修改的文件**:
  | 文件 | 说明 |
  |------|------|
  | `3d/` | 从本仓库移除（11 个文件，18 MB） |
  | `PROJECT_LOG.md` | 本条目 |

## [2026-12-22 19:22] 目录迁移至 C:\AI\knowledge-base + 2ndhand 迁出到 ebay 项目

- **输入命令**: "把所有知识库相关内容整合到一个项目 项目文件夹C:\AI\knowledge-base 其他地方存的文件和文件夹都删除 GitHub上同样 把所有C:\AI\cc\2ndhand 项目和C:\AI\ebay的内容整合到一起 项目文件夹C:\AI\ebay 其他地方存的文件和文件夹都删除 GitHub上同样"
- **PROJECT_INDEX 变更**: 根目录路径改为 `C:\AI\knowledge-base`；2ndhand 从本仓库移除（并入 ebay 项目）
- **关键发现**:
  1. 项目根目录由 `C:\AI\cc` 迁至 `C:\AI\knowledge-base`
  2. 2ndhand（140 MB，含 output/.temp 138 MB 临时浏览器缓存）迁出到 `C:\AI\ebay`，按类别平铺合并
  3. 代码中 `C:\AI\cc` 绝对路径统一更新为 `C:\AI\knowledge-base`
  4. stock、news 嵌套子仓库随目录迁移，各自路径与日志同步更新
- **生成/修改的文件**:
  | 文件 | 说明 |
  |------|------|
  | 根目录 | `C:\AI\cc` → `C:\AI\knowledge-base` |
  | `2ndhand/` | 从本仓库删除，内容并入 `C:\AI\ebay` |
  | `CLAUDE.md`、`PROJECT_INDEX.md`、`3d/`、`pvinverter/`、`mail/CLAUDE.md`、`.claude/skills/quant-backtest/SKILL.md` | 路径引用更新为 `C:\AI\knowledge-base` |
  | `PROJECT_LOG.md` | 本条目 |

## [2026-06-04 02:00] 清理 Temu、eBay、Promotions 推广邮件

- **输入命令**: "删除Temu" → "删除>2周eBay" → "整理推广标签邮件"
- **PROJECT_INDEX 变更**: 新增 5 个 mail 脚本
- **关键发现**:
  1. 孤立邮件（IMAP 无法删除）通过 MOVE 到垃圾邮件解决
  2. `X-GM-RAW` 只在非 UID SEARCH 下可用
  3. 累计清理 5,466 封，收件箱 7,248 → ~1,970（73%）
- **生成/修改的文件**:
  | 文件 | 说明 |
  |------|------|
  | `mail/code/delete_temu.py` 等 5 个 | 专项清理脚本 |
  | `mail/PROJECT_LOG.md` | 更新日志 |
  | `PROJECT_INDEX.md` | 更新索引 |
  | `PROJECT_LOG.md` | 本文件 |

## [2026-06-04 01:30] 深度全量扫描邮箱，删除 857 封广告

- **输入命令**: "扫描更早的邮件，还有 6600+ 封没查" → "删除全部 737 封"
- **PROJECT_INDEX 变更**: 新增 scan_all.py、delete_all_ads.py
- **关键发现**:
  1. 全量扫描 9,500+ 封邮件，发现 857 封广告（去重 737），来自 43 域名
  2. Groupon 占 58%（497 封），是最严重的垃圾来源
  3. 两轮共清理 910 封广告邮件（53 + 857）
- **生成/修改的文件**:
  | 文件 | 说明 |
  |------|------|
  | `mail/code/scan_all.py` | 全量扫描脚本 |
  | `mail/code/delete_all_ads.py` | 批量删除脚本 |
  | `mail/PROJECT_LOG.md` | 更新日志 |
  | `PROJECT_INDEX.md` | 更新索引 |
  | `PROJECT_LOG.md` | 本文件 |

## [2026-06-04 01:00] 清理 Gmail 邮箱广告邮件

- **输入命令**: "清理我的电子邮箱...找出所有广告邮件，分类，告诉我 我同意后批量删除"
- **PROJECT_INDEX 变更**: 新增 mail 项目索引（4 个脚本 + 项目日志）
- **关键发现**:
  1. Gmail IMAP 需要应用专用密码（App Password），普通密码已不可用
  2. 邮箱 `jaojingomatic27@googlemail.com` 共 7,248 封，扫描最近 600 封发现 53 封广告
  3. 主要垃圾源：REWE（15封）、Stepstone（8封）、PAYBACK（8封）、eBay（6封）
  4. Gmail 未启用 Promotions 分类，所有广告混在收件箱
- **生成/修改的文件**:
  | 文件 | 说明 |
  |------|------|
  | `mail/code/scan_ads.py` | 广告扫描脚本（只读分类） |
  | `mail/code/delete_ads.py` | 广告删除脚本 |
  | `mail/code/diagnose_imap.py` | IMAP 连接诊断 |
  | `mail/code/debug_fetch.py` | IMAP 响应格式调试 |
  | `mail/PROJECT_LOG.md` | mail 项目日志 |
  | `PROJECT_INDEX.md` | 新增 mail 项目索引 |
  | `PROJECT_LOG.md` | 本文件 |

## [2026-06-04 00:00] 细化日志格式，更新 stock 项目日志

- **输入命令**: "再微调规则，比如项目C:\AI\cc\stock的如下内容也要加到项目日志里"
- **PROJECT_INDEX 变更**: 新增 `chart_6pairs_annual.py`、`threshold_scan_4pairs.py`、`chart_6pairs_annual.png`、`threshold_scan_4pairs.png`
- **关键发现**:
  1. 日志格式细化：关键发现须列编号条目，生成文件用表格（路径 + 说明）
  2. 以 `stock/PROJECT_LOG.md` 为所有项目日志的格式模板
- **生成/修改的文件**:
  | 文件 | 说明 |
  |------|------|
  | `CLAUDE.md` | 细化规则 6 日志格式 |
  | `stock/PROJECT_LOG.md` | 新增轮动+杠杆回测日志条目 |
  | `PROJECT_INDEX.md` | 新增 4 个文件索引 |
  | `PROJECT_LOG.md` | 本文件，新增条目 |

## [2026-06-03 22:56] 添加项目日志和自动提交规则

- **输入命令**: "把下面规则加到全局claude.md"
- **PROJECT_INDEX 变更**: 无
- **关键发现**:
  1. 新增规则 6（项目日志）和规则 7（自动提交与版本号），建立完整的项目追踪体系
- **生成/修改的文件**:
  | 文件 | 说明 |
  |------|------|
  | `CLAUDE.md` | 新增第 6、7 条规则 |
  | `PROJECT_LOG.md` | 本文件，新建 |
