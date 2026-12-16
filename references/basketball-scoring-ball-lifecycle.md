# 篮球终结、入框与球体接触生命周期 / Scoring & ball lifecycle

本页为所有包含投篮、上篮、扣篮、补篮、盖帽、失投、篮板的视频强制加载。明确用户指定的结果；未指定结果时选择一个符合情境的结果，不混合互斥分支。终结不是写“scores”或“dunks”就结束，必须说明球如何离手、如何到达篮筐、实际触板/触框或无碰撞、球如何过网、人与球如何继续运动。不是保证模型完成的控制协议。

## 通用接触账本
唯一比赛球：最后一次拍地→反弹→真实收球（若为接球/补篮则改对应初态）→合法落脚、支撑与起跳→手部最后控制→实际释放/扣压→飞行或直接入筐→真实接触（可无）→结果→球与人体各自后续运动。实际未发生的碰撞不要添加。球在手中不同时独立飞行；球进入篮网后不返回球员手掌，除非后续真实回弹、落地并重新取得球权。人物落地不与球强制同一时刻，按各自轨迹编排。

| 结果分支 | 必须写入成品的球路与接触顺序 | 视觉/声音约束 |
|---|---|---|
| 空心命中 / Swish | 投篮手腕指拨出球，球连续飞行越过篮沿高度，从篮圈上方落入中心开口、向下穿过篮网、离网继续下落 | 网绳随球向下/外侧短暂变形后自然回弹；无撞板或金属碰撞声 |
| 打板入框 / Bank shot | 球从实际出手点飞向篮板正面合理目标区，真实触板后改变方向，反弹朝篮圈开口，球从上方进入并穿网下落 | 可见接触点、一次相应碰板声；不可穿板或无接触瞬移入网；不默认另撞框 |
| 擦框命中 / Rim-in | 球飞向篮圈，实际触及篮沿后短暂改变方向或弹起，随后从篮圈上方落入并穿网 | 金属碰撞声与实际接触同步；不自动添加多次颠球 |
| 上篮直接命中 | 合法起跳，投篮手向上伸展，指端拨/挑球离手，球以短柔和弧线越过篮沿后下落穿网 | 依据手型区分正手/低手/指尖，不写球被吸入篮筐 |
| 上篮擦板命中 | 合法起跳，球从手指离开，短弧接触篮板正面，改变方向后落入篮圈，穿网并自然下落 | 打板声和入网声依实际先后，不强制所有上篮擦板 |
| 单/双手扣篮 | 真实收球与支撑起跳，手实际带球越过篮沿开口上方，沿向下运动压入；球离开手后穿网、从网底出来继续下落；球员若抓沿则松手，若未抓沿不虚构释放篮沿，分别落地 | 球不穿过金属或篮板，不在扣完后再次升回手；篮网随向下通过变形并回弹；只有真实手/球触框才有金属响或篮架振动，不强制篮圈大幅变形 |
| 战斧/大风车/反扣 | 先保留专项视觉指纹，再接同一扣篮压入与下落生命周期 | 不是普通举球动作的别名；同一次起跳和一次得分 |
| 打铁失投 | 出手后真实触框或板，球沿碰撞后轨迹弹开，不穿网得分 | 交代自由球去向及准备篮板，未抢到球不生成持球 |
| 三不沾 | 连续飞行偏离篮筐、未触板框网，向真实空间落下 | 不加撞框或入网声，不写进球 |
| 盖帽 | 防守手在可达位置真实接触球，轨迹被改变；结果为弹开、出界或有明确因果的仍命中 | 未触球只写干扰，不说盖帽成功；不可同时盖飞与直接入网 |
| 补篮/补扣 | 先有真实失投、框板反弹成为自由球，球员追踪落点并实际拨球或控制后压入 | 只一颗球；第一次出手未进，第二次终结结果另写 |

## 摄影与Foley
释放点、篮板接触（若有）、篮圈开口与网底出球须可读，允许自然仰摇/拉宽；远投不强制全程两人和筐同时满画，但球路不能靠切镜凭空完成。扣篮保留起跳、挥臂、过沿、球穿网、身体下降和落地。观众可以在精彩假动作或起跳时惊呼，明确得分欢呼应发生在球实际进框后。真实球路优先于所谓“rim-shaking”形容词；声音跟随实际发生的接触，不能额外创造碰撞。

## 可直接迁移的英文机制（示例，不代替实际动作）
- Swish: “The ball leaves his fingertips with backspin, arcs toward the hoop, descends through the open center of the rim without touching the board or metal, stretches the net downward and exits beneath it, continuing to fall.”
- Bank layup: “He releases the ball from his fingertips toward the front face of the backboard. It strikes the board, rebounds toward the rim opening, drops through the ring and pulls the net downward before emerging beneath it.”
- Left-handed tomahawk: “As he rises from his right-foot takeoff, he draws the ball in his left hand up beside and slightly behind his head, elbow bent. His shoulder and elbow swing it in a continuous forward arc above the rim opening, then drive it down through the hoop. The ball separates from his hand, passes through the net and falls below it while he descends independently and lands with bent knees.” 根据是否实际抓框决定是否描述松手；不将模板固定为所有单手扣篮。
