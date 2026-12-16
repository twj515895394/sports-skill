# Sports Skill / 运动动作导演 Skill

一个模型无关、可逐步扩展的运动动作知识库与 AI 视频提示词 Skill。不是固定的提示词集合：先检索真实运动技术，再拆解动作、组合成可读的动作链，并根据实际平台适配输出。

A model-independent Agent Skill for sports action research, biomechanics-inspired visual decomposition, choreography, video prompts and quality checks. Initial coverage: basketball and association football (soccer).

## Current coverage / 首期范围

| 运动 | 基础及高级原子 | 组合 | 球星动作/风格索引 |
|---|---:|---:|---:|
| 篮球 Basketball | 202 | 46 | 54 |
| 足球 Football | 79 | 18 | 20 |
| 合计 Total | 281 | 64 | 74 |

篮球：控运/脚步24、投篮/终结33、传接与防守18、特色脚步/街球30、接球与无球进攻32、后卫特色18、街球/表演6、防守专项状态与变体26、假动作及三威胁变体15（原有BT防守动作不重复新增）。v0.3.0 支持正式、正式3×3、非正式街球和花式表演四种规则档位；球星索引为技术/风格条目数，同一球员可有多条。v0.2.0 新增比赛合法性规则与中英文俗称映射；南斯拉夫步正式档位只收录合法替代，计作一个检索及替代条目，并非独立标准技术。足球：盘带过人28、射门终结26、传接与防守25。部分球员风格索引为B类，尚未逐项核验；动作条目是文本知识，尚未在视频模型实际渲染验收。

## v0.6.0 / 瞬时攻防、终结球路与完整提示词交付

- 活球拜佛：同次反弹内短促肩眼欺骗、手在球上侧、立即前拍；禁止托举停球等待。
- 共享攻防反应窗口、动作重叠与优势累积；所有高级技巧必须保留独有视觉机制。
- 终结球路：空心、擦板、触框、扣篮、失投、盖帽等明确分支；完整出手、实际接触、入框穿网或反弹及独立落地。
- 全运动成品默认完整详细；跨技能严格保真，禁止下游删减、简化、概括或替换描述。模型硬限制须报告并保留完整原稿；合同不是第三方权限锁。
- 动作数量不变；针对第二次用户视频测试新增回归，尚未实机验证本版本。

## v0.5.0 / 双人攻防与动作连续性

- 通用运动连续性协议：共享事件时钟、状态桥接、动量、球态、支撑、消除无意义停顿。
- 篮球：26条防守专项状态/技术变体（含失位、被骗起跳、扑防过冲、晃倒）、15条假动作及三威胁变体、20条动作衔接规则、双人攻防因果与位置状态、节奏编排及专项QC；不将衔接规则计入动作原子或组合数。
- 所有篮球动作执行前置条件检查；必要铺垫与可选铺垫分离，不能为炫技无意义堆叠运球。高光拜佛优先前置变向或变速，三威胁与活球假投分开。
- 每个有对手的篮球视频先编排双方空间路线与主动防守，再选择镜头；部分突破、完全摆脱、恢复截路区分；正式/街球规则档位维持不变。
- AUTO默认直接生成，INTERACTIVE按需确认防守风格、结果或对抗强度；已锁定人物、动作及终结不擅自替换。足球共享通用连续性协议，篮球专项不直接套用。
- 针对用户已有哈登/詹姆斯1v1测试问题新增导演示例和回归用例；新版本视频尚未实测。

## v0.4.0 / 摄影导演与交互模式

- 默认 AUTO：直接生成完整提示词，自动补全合理细节，不强制选择动作或镜头。
- 主动开启 INTERACTIVE：按需确认场景、动作、摄影、时长/比例/模型和素材；推荐候选并说明取舍，已确定项不重复询问，可随时说“剩下你决定”回到自动完成。
- 篮球专项摄影库：8类机位、12种运镜、5套摄影风格、8套分镜模板，以及摄影QC、声音设计。镜头编号用于内部选型，最终提示词描述可见效果。
- 足球暂使用通用摄影规则与相同交互协议；独立足球摄影库预留。v0.4当时未改变动作条目与组合数量；不代表当前版本的视频模型已实测。

## Install / 安装
```bash
npx skills add https://github.com/twj515895394/sports-skill
```
也可将本仓库克隆到 Agent 支持的技能目录下，目录名为 sports-skill，根入口 [SKILL.md](SKILL.md)。安装器是否支持根目录技能由客户端版本决定；必要时使用客户端文档的本地安装方式。无需安装额外模型或 Python 才能使用文本 Skill。

## Progressive disclosure
```text
SKILL.md
references/
  basketball-handling.md
  basketball-advanced.md
  basketball-guard-moves.md
  basketball-rule-profiles.md
  basketball-streetball.md
  basketball-receiving.md
  basketball-legality.md
  sports-aliases.md
  basketball-shooting.md
  basketball-team.md
  basketball-combos.md
  basketball-signatures.md
  football-dribbling.md
  football-finishing.md
  football-team.md
  football-combos.md
  football-signatures.md
  motion-grammar.md
  motion-continuity.md
  basketball-defense.md
  basketball-deception.md
  basketball-action-prerequisites.md
  basketball-action-transitions.md
  basketball-momentum-physics.md
  basketball-offense-defense-causality.md
  basketball-action-timing.md
  basketball-reaction-windows.md
  basketball-visual-signatures.md
  basketball-scoring-ball-lifecycle.md
  prompt-delivery-contract.md
  basketball-continuity-qc.md
  video-directing.md
  interaction-mode.md
  basketball-camera-angles.md
  basketball-camera-movement.md
  basketball-cinematography.md
  basketball-shot-sequences.md
  basketball-camera-qc.md
  basketball-sound-design.md
  model-adapters.md
  qc.md
  resources.md
  sources.md
  examples.md
  extension.md
scripts/
  validate.py
```

入口按运动/任务选择文件；默认输出模型无关描述，指定 H3、Seedance 等时再适配。其他运动可按 extension 规范追加。

## Usage / 用法
- “给我设计一个篮球一对一，艾弗森式体前变向接左手上篮，8秒写实，H3。”
- “足球右路内切远角射门，像罗本的技术风格，不要复刻本人。”
- “我不懂足球，帮我选3–5种好看的过人接射门方案。”（主动请求候选）
- “交互模式，洛克公园两人单挑，10秒，最终扣篮。”（按需确认动作与摄影）
- “NBA赛场球员变向突破暴扣，直接生成H3提示词。”（自动模式，场边合法机位）
- “这段运球视频有球体瞬移，帮我检查提示词并修复。”
- “搜H3适合运动的LoRA，给我候选、兼容性和A/B测试方法。”

## Verification
```bash
python3 scripts/validate.py
```
静态检查引用、动作ID、数量及路由；不能替代人体/球路视频实测或赛事规则核验。来源见 [sources](references/sources.md)，LoRA和外部资源见 [resources](references/resources.md)。本仓库只含知识与说明，不分发第三方模型权重或视频素材。
