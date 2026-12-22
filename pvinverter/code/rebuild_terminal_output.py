# -*- coding: utf-8 -*-
"""Rebuild terminal/output.md from data files + append new sections"""

import os
from datetime import datetime

base = r"C:\AI\knowledge-base\pvinverter"
data = os.path.join(base, "data")
term = os.path.join(base, "terminal")
os.makedirs(term, exist_ok=True)

now = datetime.now().strftime("%Y-%m-%d %H:%M")

sections = []

# Section 1: Sinexcel research summary
sections.append("""# terminal/output.md

---

## """ + now + """ — Sinexcel（盛弘股份 300693）公司调研

### 一、在欧洲有工厂吗？

**没有。** 盛弘在欧洲没有制造工厂。

- 德国欧洲总部 — 办公室 + 本地服务团队，负责销售、技术支持、认证对接
- 全球 10+ 服务中心 — 服务网络而非产能网络
- 真正的海外产能：**马来西亚代工厂** — 2025年5月底投产，用第三方代工模式规避关税，非自建工厂

盛弘目前是"中国研发+中国制造"模式，欧洲只有商务和服务存在。IAA 原产地要求是潜在软肋——马来西亚代工能否被认可为"非中国产"还是问号。

### 二、大老板是谁？

**方兴**，1972年生，盛弘股份创始人、董事长兼总经理。

| 阶段 | 经历 |
|------|------|
| 1994-2000 | 宝洁（广州）管理培训生 |
| 2000-2007 | 捷普电子（广州）业务运营负责人，管2000+人，产品线年销售10亿+ |
| 2007 | 中欧国际工商学院 EMBA |
| 2007.09 | 35岁放弃外企百万年薪，拿50万注册资本在深圳创立盛弘电气 |
| 2010 | 前瞻性部署充电桩（次年深圳大运会全用盛弘桩） |
| 2012 | 年营收从300万跃升至5000万 |
| 2017 | 创业板上市（300693） |
| 2023 | 获"安永企业家奖" |

关键标签：外企职业经理人出身 / 宝洁+捷普体系训练 / 西交大+中欧EMBA / 35岁裸辞创业 / "审势、明理、聚人成事"八字方针 / 创业第一天就想做全球化。不是技术出身，是管理+商业判断型创始人。

### 三、"全球第三方组串式 PCS 出货量第一"技术内涵

该排名来自 EESA 2024年榜单。"第三方"指非电池厂自供，"组串式"是与集中式相对的技术路线。五大技术支撑点：

1. **模块化架构** — 2008年国内首台模块化 APF，基因延伸至 PCS。功率模块热插拔，单机 215kW-1.72MW 全覆盖，支持 1/2/4/8 路电池簇独立接入。类比：传统集中式像大发动机坏一个全趴，组串式像多个小发动机并联坏一个只损失几分之一。

2. **多簇管理技术** — 组串式核心壁垒。多电池簇并联产生环流（簇间电压差导致电流回流）。盛弘"多分支"技术每个电池簇独立接一路 DC/DC + DC/AC，物理隔离，从拓扑上消灭环流问题。

3. **VSG 构网技术** — 全系列支持构网型（Grid-Forming）+ VSG：黑启动、惯量支撑 10ms 级响应、高低电压穿越（L/HVRT）、100+ 台离网并机。2025年参与国内构网储能技术团体标准制定。

4. **效率 98.5%** — DC 1070V 条件下最高效率。背后是三电平拓扑 + SiC/IGBT 混合方案 + 低损耗磁性器件设计。

5. **全球认证矩阵** — 累计 60+ 款产品通过国际认证。德国 VDE 4110/4120（全球最严，TR3-TR8 全流程），西班牙 NTS，北美 UL 1741 + IEEE 1547，澳洲 AS 4777.2，欧盟 CE + EN 50549。中国 PCS 厂里德国 VDE 全流程通过的不超过 3 家。

**一句话总结**：盛弘不做最便宜的 PCS，而是做全球标准适配最广、构网能力最强、模块化程度最高的组串式 PCS。技术壁垒在模块化架构+多簇管理+构网VSG+全球认证四层叠加形成的系统级优势。

---

## """ + now + """ — 11张小红书白底知识卡片生成 (Pillow)

生成 11 张纯白背景竖版知识卡片（1080x1440）：
- `00_开头.png` — 封面主标题 + 七色标签 + 核心矛盾
- `01_总览.png` — 七重政策壁垒总览表
- `02_NZIA.png` — NZIA 三大杀招
- `03_IAA上.png` — IAA 原产地要求两阶段
- `04_IAA下.png` — IAA 六选四审查
- `05_电池法规.png` — 电池法规时间线 + 碳足迹 + 绿证警告
- `06_FSR和关税.png` — FSR 五大案件 + 光伏关税
- `07_CBAM和CRMA.png` — 碳关税 + 关键原材料
- `08_PCS和头部企业.png` — PCS 限制 + 五家企业欧洲布局表
- `09_应对策略.png` — 五条策略
- `10_时间线.png` — 2023-2034 时间线 + 核心结论

工具：Pillow（Python），存放：`output/covers/notes_pillow/`
""")

# Section 2: JD analysis
sections.append("""

---

## """ + now + """ — 盛弘德国子公司 JD 分析 + 全网评价搜索

### JD 核心信息

- **职位**: 德语区储能销售经理 DACH
- **地点**: 杜塞尔多夫 (Dusseldorf)
- **公司背景**: 盛弘德国子公司 2024 年成立

### 11 项任职要求中的关键能力

| # | 要求 | 对应能力 | 难度 |
|---|------|---------|------|
| 1 | 3年+ DACH 大型能源项目销售经验 | 德语区能源人脉+项目型销售 | 四星 |
| 2 | 完整 BESS 项目操盘经验（从市场进入-签约） | 储能全流程操盘 | 五星 |
| 3 | 成功销售过 PCS 或中压系统 | 技术型销售 | 五星 |
| 4 | 熟悉 DACH 电网规范及并网流程 | VDE标准、并网审批 | 四星 |
| 5 | 理解能源市场机制（辅助服务、容量市场） | FCR/aFRR/mFRR、PICASSO/MARI | 四星 |
| 6 | 拥有 Utility/IPP/EPC 高层客户资源 | 德语区能源C-level人脉 | 五星 |
| 7 | 精通德语及商务英语 | 双语商务级 | 三星 |
| 8 | 与 EPC/系统集成商/开发商合作经验 | 交付链多方协调 | 三星 |
| 9 | 熟悉 EMS/SCADA 及系统集成技术（Modbus/IEC） | 通讯协议、电站监控 | 四星 |
| 10 | 了解 IEC/EN 安全标准 | 电气安全合规 | 三星 |
| 11 | B类驾照 + 频繁出差 | DACH三国实地覆盖 | 二星 |

### 人才画像: 50%商务 + 30%技术 + 20%人脉

- DACH 区域此类人才极度稀缺（估计不超过200-300人）
- 盛弘作为中国公司叠加"愿意加入"筛选，薪酬/职业发展吸引力是变量
- JD 反映了德国子公司在 0-1 攻坚阶段

### 全网评价搜索结果

| 平台 | 结果 |
|------|------|
| Kununu | 无条目 - 未创建公司页面 |
| Glassdoor | 无条目 - 无公司页面、无员工评价 |
| Google Maps / Indeed / LinkedIn | 无独立评价 |
| 正面信息 | Brandon Hall 奖项、VDE 4110/4120 认证、"湾区行"媒体报道、菲尼克斯战略合作、拉脱维亚 20MW 风储项目落地 |
| 负面/空白 | 公开渠道未找到任何员工/客户负面评价，但主要是因为公司太新规模太小 |
""")

# Section 3: DACH players
sections.append("""

---

## """ + now + """ — 德语区储能行业玩家全解

### EPC / 系统集成商 / 开发商 / Utility / IPP 清单

| 角色 | 德语区代表公司 |
|------|-------------|
| EPC | BELECTRIC, maxsolar, Greentech, GOLDBECK SOLAR, KRAFTWERK, Swiss Solar |
| 系统集成商 | Siemens, Fluence, Nidec, NHOA, Intilion, Tesvolt |
| 开发商 | ABO Wind, JUWI, BayWa r.e., PNE AG, Ib Vogt, Solarcentury |
| Utility | E.ON, RWE, EnBW, Vattenfall, Stadtwerke (900+), Verbund, Axpo, Alpiq, BKW |
| IPP | Aquila Capital, Blue Elephant Energy, Luxcara, Encavis, KGAL, Octopus Energy, Foresight, Gore Street, SUSI Partners, EIP |

### C-level 人脉含义

| 角色 | 采购决策位置 |
|------|------------|
| Utility 的 VP of Renewables | 拍板储能战略，批准大额采购 |
| IPP 的 Investment Director | 决定投不投一个 BESS 项目 |
| EPC 的 CTO | 决定项目技术路线用什么设备 |
| 开发商 CEO | 项目源头，早期介入锁定设备选型 |

JD 要的不是"打电话推销"的销售，是已经在德语区能源圈子里有人脉的、能直接给 E.ON 储能负责人打电话约饭的人。这种人多在 SMA / Siemens / ABB / KACO / Fluence / Nidec 做过 5-10 年销售总监——盛弘就是在这些人才池里钓鱼。
""")

# Section 4: Certification guide
sections.append("""

---

## """ + now + """ — 中国储能PCS逆变器出口德国认证全指南

### 必须认证

| 层级 | 标准 | 强制 |
|------|------|------|
| CE-LVD | EN 62477-1 / EN 62109-1/-2 | YES |
| CE-EMC | EN 61000-6-1/-3, EN 55011 | YES |
| RoHS | EN 50581 | YES |
| REACH | EC 1907/2006 | YES |
| 德国低压并网 | VDE-AR-N 4105:2018 (<135kW) | YES |
| 德国中压并网 | VDE-AR-N 4110 (>135kW) | YES |
| 德国高压并网 | VDE-AR-N 4120 (>110kV) | YES |
| 欧洲并网基础 | EN 50549-1/-2/-10 | YES |

### 推荐认证

IEC 62619 / VDE 2510-50 / ErP 2019/1782 / IEC 61508 功能安全 / C5防腐

### 中国做 vs 德国做

- **全部实验室认证可在中国完成**: TUV 南德广州 6MW 平台有 DAkkS 资质，可完成 VDE 4110/4120 TR3-TR4-TR8 全流程并发证
- **必须在德国的**: ZEREZ 在线注册（远程即可）+ 电网运营商现场验收（项目 EPC 负责，非厂家责任）
- **原理**: DAkkS 认可 = 德国法律效力，广州实验室出的 DAkkS 证书与慕尼黑出的在法律上完全等效
- **强烈推荐在中国做**: 成本低 50-70%、中文沟通、盛弘/禾望/恩玖已走通

### 认证路径

- 时间: 6-8 个月（最低）至 10-14 个月（最佳）
- 费用: 40-90 万
- 出差德国: 0 次
""")

# Section 5: 500MW plan
sections.append("""

---

## """ + now + """ — 500MW目标：中国PCS厂商在德国建分支机构的必要性与方案

### 核心判断：必须要建

500MW 级买家（RWE、E.ON、EnBW、Vattenfall、Aquila Capital、Encavis）不会通过远程销售下单。没有德国实体 = RFQ（询价单）都收不到。

### 核心团队（8-13人）

| 职能 | 为什么必须 | 人数 |
|------|----------|------|
| 销售/BD | 对接 Utility 采购总监、IPP 投资经理。德语母语。 | 2-3人 |
| 技术方案/售前 | 项目投标：PCS 方案、并网分析、EMS/SCADA 对接。中德之间的技术翻译器。 | 2-3人 |
| 项目交付/现场服务 | FAT/SAT、调试、并网配合。500MW 相当于每年 10-20 个项目同时跑。 | 3-5人 |
| 法务/合规/商务合同 | 德国合同 200 页德语版；VDE/CE 维护；ZEREZ 注册；银行保函。 | 1-2人 |

### 第一年费用估计

| 项目 | 年度费用（EUR） |
|------|-------------|
| 德国销售总监（1人） | 120,000-180,000 |
| 技术方案工程师（2人） | 90,000-130,000 x 2 |
| 现场服务工程师（3人） | 70,000-100,000 x 3 |
| 法务/合规（1人） | 80,000-120,000 |
| 办公室租赁（杜塞 ~80sqm） | 25,000-40,000 |
| 律所常年顾问 | 30,000-50,000 |
| 差旅+展会+杂费 | 50,000-80,000 |
| **合计** | **600,000-900,000/年** |

### ROI

500MW x EUR 0.08/W = **40,000,000 年收入** vs 团队成本 **1.5-2.3%**

### 结论

**必须建。第一年投入约 EUR 60-90 万，进入 500MW 俱乐部的入场券。**
""")

# Section 6: Solution Engineer Role
sections.append("""

---

## """ + now + """ — PCS技术方案/售前工程师岗位详解

### 职责范围

| 职责 | 具体内容 | 交付物 |
|------|---------|--------|
| 投标技术方案 | 读德语招标书(200页+)，配置PCS型号/数量/连接方式 | 技术标书/单线图 |
| 并网兼容性分析 | 按VDE 4105/4110/4120/EN 50549判断合规需求 | 并网合规评估报告 |
| 系统方案设计 | PCS+变压器+BESS+EMS/SCADA接口对接 | 系统架构图/接口规范表 |
| FAT/SAT技术支持 | 工厂验收+现场验收技术代表 | 测试报告审核 |

### 为什么必须在德国（5个理由）

1. **时差**: 30分钟响应(德国) vs 6小时后(中国)
2. **法域**: 德国 StromNEV/EEG 条款不是语言问题是jurisdiction
3. **现场**: 并网评估/技术答辩/FAT必须面对面
4. **跨文化中介**: 两国技术逻辑的唯一翻译器
5. **信任**: 电网是国安级基础设施

文件: `data/solution_engineer_role_deep_dive.md`
速查图: `output/solution_engineer_cheatsheet.png`
""")

# Section 7: Sales vs Presales
sections.append("""

---

## """ + now + """ — 销售 vs 售前 vs 方案工程师：区别与协作

### 称呼澄清

方案工程师 = 售前工程师 = Solution Engineer（同岗位不同叫法）

### 8维度核心差异

| 维度 | 销售 | 售前/方案 |
|------|------|---------|
| 核心KPI | 签了多少MW/多少钱 | 技术标得分/技术澄清完成数 |
| 工作产出 | 合同 | 技术标书/单线图/配置表/合规报告 |
| 面对的人 | 采购总监/VP/财务 | 电网工程师/系统集成/电气设计 |
| 语言 | 商业：ROI IRR TCO 付款 违约金 | 技术：kW kVAr ms 百分比 IEC 61850 Modbus |
| 性格 | 外向 关系驱动 抗拒绝 谈判型 | 内向中向 逻辑驱动 细节强迫 分析型 |
| 知识结构 | 三成技术 七成商务 满级人脉 | 七成技术 三成商务 足够沟通 |
| 出差 | 展会 客户拜访 签约仪式 | 技术澄清会 FAT SAT 电网对接 |
| 收入 | 底薪+提成 高风险高回报 | 底薪+项目奖金 低风险稳定 |

### 为什么不能合并

1. 写技术标书是全职工种——200页德语招标书需要2-3周逐条回复
2. 能力的天然矛盾——人际vs逻辑，商务嗅觉vs技术深度
3. 客户有两个接口——采购部门和工程部门各需要一个对口人
4. 签字责任不同——技术参数承诺 vs 商务条款承诺
""")

# Section 8: Encoding fix + global rules
sections.append("""

---

## """ + now + """ — 中文图片编码问题彻底修复 + 全局规则更新

### 问题根源

PowerShell 5.1 内联执行含中文Python代码时编码损坏。Pillow字体路径错误（.ttf vs .ttc）。PowerShell Set-Content/Out-File 写入含中文变量同样损坏编码。

### 修复方案

1. 含中文图片：HTML meta charset=UTF-8 + CSS排版 + Playwright Chromium截图（device_scale_factor=2）
2. 含中文文本：Python open(path, "w", encoding="utf-8") 写入（禁止PowerShell Set-Content/Out-File）

### 全局规则更新 (C:\\AI\\cc\\CLAUDE.md)

**规则 10**：含中文字符的Python代码禁止通过PowerShell内联执行。必须先Write写.py再用python运行。
**规则 11**：中文信息图首选HTML+Playwright截图方案。Pillow仅用于无中文图片。
**规则 12**：含中文文本禁止用PowerShell Set-Content/Out-File写入。必须用Python open(encoding="utf-8")写入。
""")

# Write final file
output_path = os.path.join(term, "output.md")
with open(output_path, "w", encoding="utf-8") as f:
    f.write("".join(sections))

print("OK: " + output_path)
print("Lines: " + str(sum(1 for _ in open(output_path, encoding="utf-8"))))
