"""Export a UnitPlan to a Word (.docx) document.

The document mirrors a typical school lesson-plan table: one section
per lesson, with a structured table for objectives, key points,
procedure, safety and assessment, so teachers can print it or paste
it into their school's own template.
"""

from __future__ import annotations

from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt, RGBColor

from .generator import UnitPlan

TITLE_COLOR = RGBColor(0x1F, 0x4E, 0x79)


def export_docx(plan: UnitPlan, output: str | Path) -> Path:
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)

    doc = Document()

    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(11)
    style.paragraph_format.space_after = Pt(6)

    title = doc.add_heading(plan.title, level=0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for run in title.runs:
        run.font.color.rgb = TITLE_COLOR

    meta = doc.add_paragraph()
    meta.add_run(f"年级：{plan.grade_label}（{plan.grade} 年级）  |  项目：{plan.sport}  |  "
                 f"课时：{plan.lesson_count}  |  每课时：{plan.duration_minutes} 分钟  |  "
                 f"人数：{plan.class_size} 人")
    if plan.requirements:
        doc.add_paragraph(f"教学要求：{plan.requirements}")

    doc.add_heading("单元目标", level=1)
    doc.add_paragraph(plan.unit_goal)

    for lesson in plan.lessons:
        doc.add_heading(f"第 {lesson.number} 课时：{lesson.topic}", level=1)

        table = doc.add_table(rows=1, cols=2)
        table.style = "Light Grid Accent 1"
        rows = [
            ("教学目标", "\n".join(lesson.objectives)),
            ("教学重点", lesson.key_point),
            ("教学难点", lesson.difficulty),
            ("课前准备", lesson.preparation),
            ("准备部分", "\n".join(f"• {w}" for w in lesson.warm_up)),
            ("基本部分", "\n".join(
                f"• {a['name']}（约 {a['minutes']} 分钟）：{a['detail']}"
                for a in lesson.main_activities
            )),
            ("结束部分", "\n".join(f"• {c}" for c in lesson.cool_down)),
            ("常见错误", "\n".join(f"• {e}" for e in lesson.common_errors)),
            ("安全提示", "\n".join(f"• {s}" for s in lesson.safety)),
            ("课堂评价", lesson.assessment),
            ("课后作业", lesson.homework),
        ]
        for label, value in rows:
            cells = table.add_row().cells
            cells[0].text = label
            cells[1].text = value
            for paragraph in cells[0].paragraphs:
                for run in paragraph.runs:
                    run.bold = True
        # Remove the empty first row created by add_table(rows=1).
        tbl = table._tbl
        tbl.remove(tbl.tr_lst[0])

    doc.add_paragraph("")
    note = doc.add_paragraph("说明：本计划由 pe-lesson-plan-generator 生成，教师可根据本班实际情况调整练习内容与时间分配。")
    note.runs[0].font.size = Pt(9)
    note.runs[0].font.color.rgb = RGBColor(0x59, 0x59, 0x59)

    doc.save(output)
    return output
