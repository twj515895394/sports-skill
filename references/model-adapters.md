# 模型适配 / Model adapters

运动知识是共享中间层，平台格式只是输出适配。默认模型无关；用户指定平台再转换。交互模式只在用户主动开启时确认必要制作规格；AUTO不因缺少可合理推断的模型版本而强制提问，未指定模型直接给通用格式。保持已确定摄影方案，动作时间段不是切镜。不得为了符合平台结构改变原动作链。模型能力、时长、输入格式、参考数依用户实际版本和接口核实。

## MiniMax H3
官方 [h3-prompt-writing](https://github.com/MiniMax-AI/MiniMax-H3/tree/main/skills/h3-prompt-writing) 是优先参考；可选安装：
```bash
npx skills add https://github.com/MiniMax-AI/MiniMax-H3 --skill h3-prompt-writing
```
用户未要求安装时仅提供命令，不执行。读取官方当前 guide；此处保留核心路由，避免替代其完整格式。官方要求重写主体为英文，角色对白/可见文字保持原语言；可附中文解释但不混进机器输入。

| 模式 | 动作适配 |
|---|---|
| T2VA 文生音视频 | 描述场地、初态、完整动作、镜头与音频；不引用不存在的素材 |
| I2VA 首帧 | 锚定实际首图已有姿态、球位置、手脚、场地和风格，再向未来发展 |
| FL2VA 首尾帧 | 确保首尾状态能经合法动作连接；单镜头优先；若末帧与初态矛盾则指出 |
| L2VA 尾帧 | 从可行前态逐步收敛到指定尾帧；不从结果凭空反推动作保证 |
| Ref2VA 全参考 | 明确每一张图/视频/音频的功能：人物、场地、运动参考或风格；参考运动与身份独立 |

基础模式按官方顺序：integrated_multimodal_description、overall_soundscape、non_diegetic_music。首帧/尾帧模式另按官方 base-en.txt 添加其要求的首行对齐说明。首个 [Shot 1] 不加镜头切换时戳；后续切镜如 [Shot 2] At 00:03.500，时间必须递增且不超出目标时长；单镜头内部用自然语言阶段过渡，不把动作节拍误写成切镜。
Ref2VA 依官方 ref-en.txt 使用六个字段：subject_definitions、summary、retention_analysis、detailed_description、overall_soundscape、non_diegetic_music。引用素材用当前官方规定的标签，不虚构未提交的参考。若已安装官方 skill，可委托它做保真最终格式化，但必须传入完整原稿及 [prompt-delivery-contract](prompt-delivery-contract.md)，禁止其删减、简化、总结或替换原始描述；拿回适配结果后逐事件检查原文语义，恢复遗漏。summary字段不代替详细正文。

### T2VA 8-second basketball example
```text
integrated_multimodal_description: [Shot 1] Live-action cinematic sports footage, one continuous medium-wide three-quarter side tracking shot. An adult player in a plain blue jersey faces a defender in gray on an indoor court, the basket visible ahead. The attacker dribbles low with the right hand, plants the right foot and shifts the hips left, pushing the single ball diagonally down across the body. The ball visibly bounces once before the left hand receives it. The defender shifts toward the old driving lane, then turns to recover. The attacker accelerates to the left, gathers after the last dribble and takes a legal left-right layup sequence, jumping from the right foot with the left knee rising. The left hand releases the ball toward the backboard; the ball touches the board, falls through the rim and net, and the player lands with bent knees. Keep both players, their feet, the ball and the basket readable; realistic speed and gravity.
overall_soundscape: Synchronized basketball bounces, quick shoe squeaks, a brief breath, the ball striking the backboard and the net rustling, with light indoor court ambience.
non_diegetic_music: N/A
```
此示例为 BC01 镜像左手终结，文本示范未实际生成。若用户选择失败结果则改球路与后续反应。

## Seedance
使用自然语言时间区间和参考素材职责；若该版本接口支持素材标签，按实际接口绑定。示例见 examples.md。可借鉴 LearnPrompt 的 sports-extreme-stunts/seedance-sports-extreme 技能；不强制依赖。球路和动作保持通用中间层，不能把所有小节当镜头切换。

## Kling / Wan / Veo / LTX 等
按用户指定的具体版本与模式适配；若未知且不影响通用提示词则直接输出，只有接口格式确实依赖缺失信息时才确认；一般输出可直接阅读的主体、动作、连续镜头、场景、风格、物理与约束。若接口有独立负面词则单独提供，否则将必要约束改为正向描述。参考图不等于精确动作视频；若支持动作参考，说明参考仅用于动作或镜头，不默认复制参考中的身份。没有验证的接口参数不编造。

## LoRA & ComfyUI
不自动将 LoRA 写进提示词，不把通用动作 LoRA 称为球类专用。先从 resources.md 查原作者、base checkpoint、支持模式、目标模块、版本、推荐权重、许可和兼容性。加速权重不是动作修复；风格迁移不是体育动作学习。建立 baseline 再单变量比较 LoRA；工作流不能仅凭 H3 名称推断可加载。

## v0.5 动作与攻防适配
模型格式化不得拆散共享反弹、攻防响应及支撑事件。最终提示词按实际时间交织双方动作和相对路线，保留必要铺垫、核心动作、终结与恢复；初次撰写避免无关重复，但不允许下游压缩或删减已输出的任何描述；不将内部ID/状态表直接作为模型输入。单镜头的动作拍点不是切镜，未指定具体模型仍输出通用成品。

## v0.6 强制保真
任何下游技能遵循 [prompt-delivery-contract](prompt-delivery-contract.md)，保留全部描述、事件顺序、攻防反应窗口、技术视觉指纹、球路及声音；H3单Shot可包含完整详细多段自然语言。平台有硬限制时保留完整原稿并报告冲突，不静默截断。