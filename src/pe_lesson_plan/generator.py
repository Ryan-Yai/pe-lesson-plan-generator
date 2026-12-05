"""Generate progressive PE lesson plans from a sport's skill ladder."""

from __future__ import annotations

from dataclasses import dataclass, field

from .curriculum import CURRICULUM, grade_band

MAX_LESSONS = 20
MIN_LESSONS = 1


@dataclass
class Lesson:
    number: int
    topic: str
    topic_en: str
    objectives: list[str]
    key_point: str
    difficulty: str
    preparation: str
    warm_up: list[str]
    main_activities: list[dict]
    cool_down: list[str]
    drills: list[str]
    common_errors: list[str]
    safety: list[str]
    assessment: str
    homework: str


@dataclass
class UnitPlan:
    grade: int
    grade_label: str
    sport: str
    sport_en: str
    lesson_count: int
    duration_minutes: int
    class_size: int
    requirements: str
    unit_goal: str
    lessons: list[Lesson] = field(default_factory=list)

    @property
    def title(self) -> str:
        return f"{self.grade_label} {self.sport}单元教学计划（共 {self.lesson_count} 课时）"


def _distribute_steps(step_count: int, lesson_count: int) -> list[int]:
    """Map each lesson to a ladder step index.

    Short units merge neighbouring steps; long units repeat the
    consolidation / game steps at the end instead of inventing new skills.
    """
    if lesson_count <= step_count:
        # Pick evenly spaced steps so the unit still covers the whole ladder.
        return [round(i * (step_count - 1) / max(lesson_count - 1, 1)) for i in range(lesson_count)]
    indexes = list(range(step_count))
    # Extra lessons: revisit the last (game / assessment) steps and the
    # middle skill steps for consolidation, in order.
    extras = [step_count - 2, step_count - 3, step_count - 1, 1, 2]
    i = 0
    while len(indexes) < lesson_count:
        indexes.append(extras[i % len(extras)])
        i += 1
    return sorted(indexes)


def generate_unit(
    grade: int,
    sport: str,
    lesson_count: int,
    requirements: str = "",
    duration_minutes: int = 40,
    class_size: int = 40,
) -> UnitPlan:
    if sport not in CURRICULUM:
        raise ValueError(f"unknown sport {sport!r}; choose from {sorted(CURRICULUM)}")
    if not (MIN_LESSONS <= lesson_count <= MAX_LESSONS):
        raise ValueError(f"lesson_count must be {MIN_LESSONS}-{MAX_LESSONS}")
    if not (1 <= grade <= 12):
        raise ValueError("grade must be 1-12")
    if duration_minutes < 30 or duration_minutes > 60:
        raise ValueError("duration_minutes must be 30-60")

    spec = CURRICULUM[sport]
    band = grade_band(grade)
    step_indexes = _distribute_steps(len(spec.steps), lesson_count)

    lessons: list[Lesson] = []
    seen: dict[int, int] = {}
    for n, step_idx in enumerate(step_indexes, start=1):
        step = spec.steps[step_idx]
        seen[step_idx] = seen.get(step_idx, 0) + 1
        revisit = seen[step_idx] > 1
        topic = step.topic if not revisit else f"{step.topic}（巩固与提高）"
        main_minutes = max(duration_minutes - 15, 20)
        lessons.append(
            Lesson(
                number=n,
                topic=topic,
                topic_en=step.topic_en,
                objectives=[
                    f"知识目标：了解{step.topic}的技术要点（{step.key_point}）。",
                    f"技能目标：初步掌握{step.topic}，能在练习和游戏中运用。",
                    "情感目标：遵守课堂规则，积极参与，团结协作，勇于展示。",
                ],
                key_point=step.key_point,
                difficulty=step.difficulty,
                preparation=f"场地：标准操场 / 球场；器材：{spec.name}每人一个（或两人一个），标志桶 8 个，口哨 1 个；人数 {class_size} 人，分 4 组。",
                warm_up=[
                    "集合整队、清点人数、宣布本课内容与安全要求（2 分钟）",
                    "慢跑 2 圈 + 徒手操：头部、肩部、腰部、膝关节、踝关节（5 分钟）",
                    "专项热身：结合本课技术的模仿练习（3 分钟）",
                ],
                main_activities=[
                    {"name": "讲解与示范", "minutes": 5, "detail": f"教师讲解{step.topic}的技术要点并完整示范，学生观察并说出关键点。"},
                    {"name": "分解练习", "minutes": main_minutes // 2, "detail": "；".join(step.drills[:2]) + "，教师巡回指导，纠正错误动作。"},
                    {"name": "巩固与游戏", "minutes": main_minutes - main_minutes // 2, "detail": "；".join(step.drills[2:]) + "；以小组游戏 / 比赛形式巩固，强调规则与安全。"},
                ],
                cool_down=[
                    "慢走 + 深呼吸，放松上肢与下肢（3 分钟）",
                    "小结：请 1-2 名学生说出本课学到的要点，教师点评（2 分钟）",
                    "布置作业，收拾器材，下课（1 分钟）",
                ],
                drills=step.drills,
                common_errors=step.common_errors,
                safety=[
                    "练习前检查场地与器材，清除杂物；",
                    "练习时保持安全间距，听口令统一开始与停止；",
                    "身体不适的学生及时报告，安排见习或休息。",
                ],
                assessment=f"观察学生在练习中的动作规范程度与参与度；{step.topic}达标者进入下一环节，未达标者课后加强练习。",
                homework=f"课后每天练习{step.topic} 10 分钟，并记录一次练习感受；下节课前向同伴展示一次。",
            )
        )

    if requirements:
        # Teaching requirements are recorded on the unit and reflected in
        # the first lesson's objectives so they are visible in the export.
        lessons[0].objectives.append(f"本单元教学要求：{requirements}")

    return UnitPlan(
        grade=grade,
        grade_label=band,
        sport=spec.name,
        sport_en=spec.name_en,
        lesson_count=lesson_count,
        duration_minutes=duration_minutes,
        class_size=class_size,
        requirements=requirements,
        unit_goal=spec.unit_goal,
        lessons=lessons,
    )


def to_markdown(plan: UnitPlan) -> str:
    lines = [f"# {plan.title}", "", f"- 年级：{plan.grade_label}（{plan.grade} 年级）", f"- 运动项目：{plan.sport} / {plan.sport_en}", f"- 课时：{plan.lesson_count} 课时，每课时 {plan.duration_minutes} 分钟", f"- 班级人数：{plan.class_size} 人"]
    if plan.requirements:
        lines.append(f"- 教学要求：{plan.requirements}")
    lines += ["", f"## 单元目标", "", plan.unit_goal, ""]
    for lesson in plan.lessons:
        lines += [
            f"## 第 {lesson.number} 课时：{lesson.topic}",
            "",
            "### 教学目标",
            "",
        ]
        lines += [f"- {o}" for o in lesson.objectives]
        lines += [
            "",
            f"**教学重点**：{lesson.key_point}",
            "",
            f"**教学难点**：{lesson.difficulty}",
            "",
            f"**课前准备**：{lesson.preparation}",
            "",
            "### 教学过程",
            "",
            "**一、准备部分（约 10 分钟）**",
            "",
        ]
        lines += [f"- {w}" for w in lesson.warm_up]
        lines += ["", "**二、基本部分**", ""]
        for act in lesson.main_activities:
            lines.append(f"- {act['name']}（约 {act['minutes']} 分钟）：{act['detail']}")
        lines += ["", "**三、结束部分（约 6 分钟）**", ""]
        lines += [f"- {c}" for c in lesson.cool_down]
        lines += [
            "",
            "### 常见错误与纠正",
            "",
        ]
        lines += [f"- {e}" for e in lesson.common_errors]
        lines += ["", "### 安全提示", ""]
        lines += [f"- {s}" for s in lesson.safety]
        lines += ["", f"**课堂评价**：{lesson.assessment}", "", f"**课后作业**：{lesson.homework}", ""]
    return "\n".join(lines)
