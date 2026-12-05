"""Curriculum data for the PE lesson-plan generator.

Each sport defines a progressive skill ladder. A unit is built by
walking the ladder in order, so later lessons always build on earlier
ones instead of repeating the same content. Lesson counts from 1 to 20
are supported: short units compress the ladder, long units add
consolidation, game-application and assessment lessons.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class SkillStep:
    """One step in a sport's progressive ladder."""

    topic: str
    topic_en: str
    key_point: str
    difficulty: str
    drills: list[str] = field(default_factory=list)
    common_errors: list[str] = field(default_factory=list)


@dataclass
class Sport:
    name: str
    name_en: str
    unit_goal: str
    steps: list[SkillStep]


CURRICULUM: dict[str, Sport] = {
    "football": Sport(
        name="足球",
        name_en="Football (Soccer)",
        unit_goal="掌握脚内侧传接球与运球射门的基本技术，能在小型比赛中合理运用传接球配合，养成遵守规则、团结协作的意识。",
        steps=[
            SkillStep(
                topic="熟悉球性：脚底拉球与脚内侧拨球",
                topic_en="Ball familiarity: sole roll and inside-foot touches",
                key_point="触球部位准确，身体重心随球移动",
                difficulty="连续触球时保持球不离脚",
                drills=["原地脚底前后拉球", "行进间脚内侧轻拨球", "两人一组传球接力"],
                common_errors=["低头只看球不看人", "触球力量过大，球跑远"],
            ),
            SkillStep(
                topic="脚内侧传球：原地与移动中传球",
                topic_en="Inside-foot pass: stationary and moving",
                key_point="支撑脚距球一脚距离，脚内侧正对传球方向",
                difficulty="传球力量与方向的控制",
                drills=["两人对传（5 米）", "移动中接球后传球", "传准：传向标志桶之间的空档"],
                common_errors=["支撑脚离球太远", "摆腿过大导致球飘"],
            ),
            SkillStep(
                topic="脚内侧踢地滚球",
                topic_en="Inside-foot ground pass",
                key_point="脚内侧触球中部，球贴地滚动，落点准确",
                difficulty="踢地滚球时脚型固定、触球部位稳定",
                drills=["原地踢地滚球过标志线", "两人一组地滚球对传", "地滚球传准：穿过两标志物之间"],
                common_errors=["触球部位偏上，球跳起", "脚尖外展不够，球偏向一侧"],
            ),
            SkillStep(
                topic="脚内侧接球：地滚球停球",
                topic_en="Receiving a ground pass with the inside of the foot",
                key_point="接球瞬间脚后撤缓冲，球停在身前一步",
                difficulty="判断来球速度并及时缓冲",
                drills=["原地接同伴地滚球", "跑动中接球后转身传球", "接球后快速出球"],
                common_errors=["脚迎球太硬，球弹远", "接球后停顿过久"],
            ),
            SkillStep(
                topic="运球：脚内侧与脚背正面运球",
                topic_en="Dribbling: inside-foot and instep",
                key_point="小步幅、多触球，抬头观察",
                difficulty="运球中变向、变速",
                drills=["直线运球绕标志桶", "运球变向（左右拨球）", "运球接力比赛"],
                common_errors=["只低头看球", "触球一次推太远"],
            ),
            SkillStep(
                topic="射门：脚背正面射门",
                topic_en="Shooting: instep shot",
                key_point="支撑脚指向球门，摆腿发力，脚背绷紧触球中部",
                difficulty="射门力量与角度的结合",
                drills=["原地射固定目标", "运球后射门", "接传球后直接射门"],
                common_errors=["支撑脚离球太近", "射门时身体后仰"],
            ),
            SkillStep(
                topic="小型比赛：传接配合与进攻",
                topic_en="Small-sided game: passing combinations and attack",
                key_point="无球跑动接应，传球后及时跑位",
                difficulty="在对抗中合理选择传球或运球",
                drills=["3 对 3 传球过半场", "4 对 4 小型比赛", "比赛后复盘：哪次配合最成功"],
                common_errors=["持球后只顾自己带球", "无球队员站着不动"],
            ),
            SkillStep(
                topic="单元复习与考核：传接球综合展示",
                topic_en="Unit review and assessment",
                key_point="动作规范、配合意识、规则遵守综合表现",
                difficulty="在考核中稳定发挥",
                drills=["传接球技术考核", "小型比赛综合评价", "学生自评与互评"],
                common_errors=["考核紧张导致动作变形", "只重结果不重过程"],
            ),
        ],
    ),
    "basketball": Sport(
        name="篮球",
        name_en="Basketball",
        unit_goal="掌握原地运球、双手胸前传接球和原地单手肩上投篮的基本技术，能在小型比赛中运用传接配合。",
        steps=[
            SkillStep(
                topic="熟悉球性：原地运球",
                topic_en="Ball handling: stationary dribble",
                key_point="手指分开触球，手腕按压，球反弹至腰间",
                difficulty="左右手交替运球",
                drills=["原地高低运球", "左右手交替运球", "运球绕身"],
                common_errors=["用手掌拍球", "运球时低头"],
            ),
            SkillStep(
                topic="双手胸前传接球",
                topic_en="Two-hand chest pass and catch",
                key_point="蹬地伸臂翻腕，传球力量由下肢传递",
                difficulty="传球速度与落点的控制",
                drills=["两人对传", "移动中传接球", "传准：击中标志物"],
                common_errors=["传球时只用手臂发力", "接球时手迎球太硬"],
            ),
            SkillStep(
                topic="行进间运球",
                topic_en="Dribbling on the move",
                key_point="运球高度随速度调整，护球手在外侧",
                difficulty="运球中变向",
                drills=["直线行进间运球", "运球绕标志桶", "运球接力"],
                common_errors=["运球推得太远", "换手时丢球"],
            ),
            SkillStep(
                topic="原地单手肩上投篮",
                topic_en="Set shot: one-hand shoulder shot",
                key_point="投篮手托球于肩上，蹬地伸臂拨指",
                difficulty="投篮出手的连贯性",
                drills=["近距离投篮", "定点投篮", "投篮接力"],
                common_errors=["投篮手托球不稳", "出手后手型不保持"],
            ),
            SkillStep(
                topic="行进间单手低手上篮",
                topic_en="Layup on the move",
                key_point="一大二小三高跳，单手挑篮",
                difficulty="步伐与投篮的衔接",
                drills=["原地三步上篮分解", "运球后三步上篮", "左右两侧上篮"],
                common_errors=["步伐错乱", "起跳后身体前冲"],
            ),
            SkillStep(
                topic="小型比赛：传接配合进攻",
                topic_en="Small-sided game",
                key_point="传球后跑位，无球掩护接应",
                difficulty="对抗中选择传球时机",
                drills=["3 对 3 半场", "4 对 4 全场", "比赛复盘"],
                common_errors=["持球不传", "防守漏人"],
            ),
            SkillStep(
                topic="单元复习与考核",
                topic_en="Unit review and assessment",
                key_point="技术动作规范与比赛运用综合评价",
                difficulty="考核中稳定发挥",
                drills=["运球绕杆计时", "投篮定点考核", "比赛综合评价"],
                common_errors=["只追求速度忽视动作", "考核紧张"],
            ),
        ],
    ),
    "volleyball": Sport(
        name="排球",
        name_en="Volleyball",
        unit_goal="掌握正面双手垫球、传球和下手发球的基本技术，能进行简单的垫传配合。",
        steps=[
            SkillStep(
                topic="熟悉球性：自抛自垫",
                topic_en="Ball familiarity: self-toss and forearm pass",
                key_point="双手并拢成平面，击球部位在腕关节以上",
                difficulty="控制击球力量与方向",
                drills=["自抛自垫", "对墙垫球", "两人对垫"],
                common_errors=["手臂分开", "击球部位太靠近手腕"],
            ),
            SkillStep(
                topic="正面双手垫球",
                topic_en="Forearm pass",
                key_point="插、夹、抬、蹬，协调用力",
                difficulty="判断来球落点并移动到位",
                drills=["原地垫固定球", "移动垫球", "两人对垫不落地"],
                common_errors=["只用手臂发力", "垫球后不跟进"],
            ),
            SkillStep(
                topic="正面双手传球",
                topic_en="Overhead pass (set)",
                key_point="手型呈半球形，手指触球，蹬地伸臂",
                difficulty="传球落点的控制",
                drills=["自抛自传", "对墙传球", "两人对传"],
                common_errors=["手型过平", "传球时手掌触球"],
            ),
            SkillStep(
                topic="下手发球",
                topic_en="Underhand serve",
                key_point="抛球适中，摆臂击球中下部",
                difficulty="发球过网并落入场内",
                drills=["原地发球过网", "发球落点练习", "发球接发球"],
                common_errors=["抛球过高或过低", "击球部位偏"],
            ),
            SkillStep(
                topic="垫传配合与小型比赛",
                topic_en="Pass-set combination and small-sided game",
                key_point="垫球到位、传球准确、配合默契",
                difficulty="三人配合的连续性",
                drills=["垫传二人配合", "三人垫传", "3 对 3 比赛"],
                common_errors=["配合时站位混乱", "只垫不传"],
            ),
            SkillStep(
                topic="单元复习与考核",
                topic_en="Unit review and assessment",
                key_point="垫球、传球、发球综合评价",
                difficulty="考核中稳定发挥",
                drills=["垫球次数考核", "发球过网考核", "比赛综合评价"],
                common_errors=["动作变形", "配合失误"],
            ),
        ],
    ),
    "athletics": Sport(
        name="田径",
        name_en="Athletics (Running)",
        unit_goal="掌握正确的跑步姿势与短跑技术，了解接力跑规则，能安全、科学地进行跑步练习。",
        steps=[
            SkillStep(
                topic="跑步姿势与摆臂",
                topic_en="Running posture and arm swing",
                key_point="身体微前倾，摆臂前后不过中线",
                difficulty="摆臂与步伐协调",
                drills=["原地摆臂", "小步跑", "高抬腿"],
                common_errors=["摆臂左右晃动", "身体后仰"],
            ),
            SkillStep(
                topic="起跑：站立式起跑",
                topic_en="Standing start",
                key_point="听到口令后重心前移，快速蹬地起跑",
                difficulty="起跑反应速度",
                drills=["听口令起跑", "30 米起跑", "起跑接力"],
                common_errors=["起跑时抬头过早", "第一步过大"],
            ),
            SkillStep(
                topic="途中跑技术",
                topic_en="Mid-run technique",
                key_point="后蹬充分，前摆积极，步频步幅结合",
                difficulty="保持途中跑节奏",
                drills=["60 米途中跑", "变速跑", "途中跑接力"],
                common_errors=["步幅过大导致减速", "摆臂僵硬"],
            ),
            SkillStep(
                topic="弯道跑与冲刺",
                topic_en="Curve running and sprint finish",
                key_point="弯道身体内倾，冲刺时保持速度过终点",
                difficulty="弯道跑的身体控制",
                drills=["弯道跑练习", "冲刺跑", "终点冲刺"],
                common_errors=["弯道外倾", "终点前减速"],
            ),
            SkillStep(
                topic="接力跑：传接棒技术",
                topic_en="Relay: baton exchange",
                key_point="传棒及时，接棒稳固，交接区内完成",
                difficulty="高速中完成传接棒",
                drills=["原地传接棒", "慢跑传接棒", "4×100 米接力"],
                common_errors=["传棒过早或过晚", "接棒后减速"],
            ),
            SkillStep(
                topic="单元复习与考核：50 米 / 接力",
                topic_en="Unit review and assessment",
                key_point="技术动作与成绩综合评价",
                difficulty="考核中发挥真实水平",
                drills=["50 米计时", "接力比赛", "成绩记录与分析"],
                common_errors=["起跑抢跑", "冲刺时减速"],
            ),
        ],
    ),
}

# Grade bands: used to adjust language, load and game complexity.
GRADE_BANDS = {
    "primary_low": (1, 3, "小学低年级"),
    "primary_high": (4, 6, "小学高年级"),
    "junior": (7, 9, "初中"),
    "senior": (10, 12, "高中"),
}


def grade_band(grade: int) -> str:
    for _key, (low, high, label) in GRADE_BANDS.items():
        if low <= grade <= high:
            return label
    raise ValueError(f"grade must be 1-12, got {grade}")


def list_sports() -> list[str]:
    return list(CURRICULUM)
