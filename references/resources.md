# 外部资源与 LoRA 目录 / Resource catalog

检索日期：2026-12-16。这里只记录已检索到的资源及候选，未下载模型、未在 ComfyUI 实测。搜索覆盖 Hugging Face、GitHub 和 Civitai 的公开索引；Civitai 等可能有未索引、登录可见或新发布资源，因此不能证明专用 LoRA 不存在。当前未找到能够核实训练目标为 H3 篮球或足球专项动作的公开成品。后续新增资源必须记录原始卡片、模式与实测状态。

## H3 LoRA / workflow
| 名称与原始链接 | 性质与适用方向 | 验证状态与限制 |
|---|---|---|
| [Spatial & Physics](https://huggingface.co/Jojocodex/minimax-h3-spatial-physics-lora) | H3 空间/物体运动/物理类 LoRA；优先候选，用于球路与空间一致性测试 | 作者卡存在，标注T2V；其他模式勿默认兼容；没有本项目球类实测 |
| [General Motion Continuity Repair](https://huggingface.co/JOKER141/MiniMax-H3-General-Motion-Continuity-Repair) | 作者明确包含体育，V2偏旋转、起跳与恢复；一般动作连续性候选 | 作者称可泛用，单用约0.9是其建议而非球类最优；球路与触球提升未知 |
| [Speed Slider 1.1](https://huggingface.co/RunningHubAI/rh-h3-speed-slider-1.1-lora) | 调节动作节奏，适合排查不合理慢速 | 核对版本、符号和模式，不能修复球路或动作错误 |
| [H3 Style Transfer](https://huggingface.co/Ashmotv/H3-Style-Transfer-LoRA) | Ref2VA 风格迁移，卡片有篮球示例 | 篮球示例不证明篮球专项训练，不能把它当动作增强 |
| [Wushu Action](https://huggingface.co/Jojocodex/minimax-h3-wushu-action-lora) | 武术动作 LoRA，参考其训练设计；不是球类 | 不推荐作为球类默认叠加，可能引入错误武术先验 |
| [Wushu v7](https://huggingface.co/Jojocodex/wushu-action-v7-minimax-h3-fl2va-ref2va-lora) | FL2VA/Ref2VA 武术适配，训练方式参考 | 非球类，动作迁移未证实 |
| [H3 base](https://huggingface.co/MiniMaxAI/MiniMax-H3), [ComfyUI weights](https://huggingface.co/Comfy-Org/MiniMax-H3) | 官方底模与 ComfyUI 权重入口 | 区分 FL2VA、Ref2VA，依当前 loader 与硬件设置 |
| [H3 integrations](https://github.com/MiniMax-AI/awesome-minimax-h3-integration) | 官方社区集成索引 | 用于发现模型、节点、workflow；不将索引等同测试 |
| [H3 Ref2VA Space](https://huggingface.co/spaces/taowright/minimax-h3-ref2va) | 社区参考模式演示与工作流代码 | 不直接宣称可本地复用全部权重；核查README和模式 |
| [H3 LoRA mirror](https://huggingface.co/Alex995647/loras-minimax-h3) | 社区汇总，发现候选 | 优先原始作者，许可与版权随原始模型；不自动下载整个镜像 |

## 可借鉴的外部 Skills
| 资源 | 可复用思想 | 边界 |
|---|---|---|
| [官方 H3 prompt skill](https://github.com/MiniMax-AI/MiniMax-H3/tree/main/skills/h3-prompt-writing) | H3格式、参考标签、音频与切镜 | 平台适配，不提供全面体育动作库 |
| [LearnPrompt sports-extreme](https://github.com/LearnPrompt/awesome-seedance) | 体育动作链、物理约束、真实案例 | 不仅球类；命令见下方；作者测试数字不等于本项目实测 |
| [action-choreography-reference](https://github.com/snowfrost/skill-movie/tree/main/action-choreography-reference) | 身体支撑、动量、接触、恢复；从参考动作提取语法 | 通用动作知识；按本项目球权和比赛规则扩展 |
| [fight-prompt-director](https://github.com/irenerachel/fight-prompt-director) | 空间关系、因果链、镜头职责与时间线 | 打斗不是体育；不把击打/武器逻辑带进球赛 |
| [ai-sports-coach](https://github.com/zhenzoo/ai-sports-coach) | 经授权运动参考、动作素材库与QA | 课程与动作参考管线，不等同本项目视频提示词 |
| [H3 community sports prompts](https://github.com/flaqai/awesome-minimax-h3-video-prompts/blob/main/prompts/09-action-sports.md) | 多运动参考、球的轨迹与动作顺序 | 案例参考；逐条核对球类动作 |
| [Sogni H3 LoRA catalog](https://github.com/Sogni-AI/sogni-creative-agent-skill/blob/main/references/h3-video-loras.md) | 查支持模式和社区适配器 | Sogni服务自身目录，不能默认每个适配器可本地使用 |

可选安装命令（先核查当前仓库；二选一，不要求全部安装）：
```bash
npx skills add LearnPrompt/awesome-seedance --skill seedance-sports-extreme
npx skills add LearnPrompt/goodcase --skill sports-extreme-stunts
```
本项目不自动运行第三方脚本、不拷贝上游全文、不依赖外部 skill 即可编写通用提示词。

## 搜索与验证流程
搜索 H3 + basketball/dribble/layup/dunk/football/soccer/shot/freekick/sports/ball handling + LoRA；核对训练样本或模型卡是否确实面向目标动作，不把展示视频标签当训练目标。入口：[HF H3 models](https://huggingface.co/models?search=MiniMax-H3), [Civitai](https://civitai.com/), [GitHub](https://github.com/)。记录模型作者、原始URL、更新时间、license、支持T2VA/FL2VA/Ref2VA、实际文件、触发词、强度和采样建议。未验证标为候选，禁写“已兼容/已提升”。

## 推荐球类验证矩阵
先不加动作LoRA，用同一 H3 checkpoint、模式、seed、prompt 和参考图或视频生成 baseline；随后逐项对比 Spatial & Physics、Motion Repair，必要时再测 Speed Slider。Turbo/量化属于另一实验变量，固定不变。优先 5–8 秒单镜头；每组至少3个相同seed；记录模型/采样/显存与qc得分。
- 篮球：BH03变向、BS15上篮、BS05后撤投篮、BS19欧洲步、BS25扣篮、BT02击地传球。
- 足球：FD10牛尾巴、FD12油炸丸子、FD17回旋、FS01抽射、FS03兜射、FS11凌空、FT22扑救。
- 核心判定：动作相符、接触正确、单球轨迹、脚步和落地、角色连续。LoRA导致错误动作或画风/音频偏移即记录退化。没有生成视频前不得预填评分。
