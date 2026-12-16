# 成品提示词保真与跨技能交付合同 / Prompt fidelity and handoff contract

**强制规则，适用于 AUTO、INTERACTIVE、通用输出、H3、Seedance、其他模型适配、组合调用和修复。** Sports Skill 是运动内容的主责来源。生成的详细运动、球路、攻防及摄影语义是成品的一部分，不是供其他提示词技能自由概括的摘要。默认输出完整详细版，不输出精简版替代完整成品。

## 不可删减或简化
下游 prompt-writing、prompt-enhancement、导演、翻译、模型格式化、工作流代理均不得擅自删减、压缩、概括、合并掉或弱化 Sports Skill 已输出的任何内容描述。特别保护但不限于：
- 人物、场地、用户明确的动作及终结结果、规则、速度、时长、构图、镜头及声音；
- 每个动作的必要铺垫、身体姿态、左右手脚、支撑/制动/蹬地、换手、反弹、控制球、释放、视觉指纹和衔接；
- 攻防双方独立行动、可见触发线索、响应起点、并行关系、有效利用窗口、位置变化、恢复；
- 球路、实际触板/触框、入框穿网或失投/盖帽结果、人与球分别落地、Foley事件顺序；
- 正向与负向约束、参考素材职责、单镜头/真实切镜关系。

不允许把具体动作改成 “performs a crossover / tomahawk dunk / realistic moves” 等泛化术语，不允许把明确反应窗口改成泛化的 “then the defender reacts”。不得以减少token、通用精简规则、平台风格偏好、模型可能不稳定、消除重复、翻译润色或广告美术增强为理由删减内容。不得擅自换人、换动作、换终结、删除球入网细节或变更时序。用户明确授权的改动才可修改；其余描述不变。真正的规则或物理冲突在Sports Skill内部先修复并说明，不由下游默默替换。

## 允许的适配
- 忠实翻译、按目标模型要求分配字段、增加不冲突的技术标签、对齐参考标识及真实切镜时间戳；保留每一条语义与事件关系，原文无需逐字符相同。
- 可追加互不冲突的摄影、材质或模型约束，但不得覆盖现有内容。禁止删减原始描述；同义翻译不能丢失机制。
- 如接口存在硬字符/token/时长限制，明确说明实际限制并保留原始完整稿，不静默裁切。提供分段方案或另附适配稿须经用户明确同意；不声称缩短后与原稿等价。

## 交付流程（必做）
1. Sports Skill 自身先完成动作、节奏、双人、球路、摄影、音效与规则QC，产出详细成品；内部表格和ID不代替成品。
2. 若需要下游适配，保存当前完整原稿于任务上下文，并向下游传递完整内容与如下约束（作为给代理的交接指令，不混入视频模型提示词）：
   “PRESERVE ALL SPORTS SKILL CONTENT. Format or translate faithfully. Do not shorten, summarize, simplify, omit, replace, or change any description, action mechanics, contact event, reaction timing, ball trajectory, scoring result, shot continuity, or audio cue. Return the complete model-ready prompt. Report conflicts or hard limits instead of silently truncating.”
3. 获取适配稿后逐事件核对原稿与适配稿：逐项检查动作、角色、手脚、球态、触发、反应窗口、飞行/触板/触框/穿网、落地、镜头、声音和约束是否全部保留。遗漏则恢复后再输出。非必要不展示内部账本。
4. 输出最终完整可复制稿，必要时附简短QC与限制。H3等要求summary字段的，仅summary可以概括，但完整详细正文必须仍存在，不能用summary替代；单镜头内部节拍不是多个Shot。

## 权限边界
此合同是本Skill与配合其调用的Agent/工作流的强制行为要求，不是外部软件的权限锁。无法保证任意独立第三方工具、未读取合同的Agent或用户手动修改不会裁剪；若适配结果不可访问，不声称已验证保真。不得声称此合同保证视频模型动作准确或控制其实际输出。
