# PE Lesson-Plan Batch Generator

[中文](#中文) · [English](#english)

Generate a full unit of progressive PE lesson plans for primary / secondary
school teachers — and export them as a Word document (.docx) in one command.

Teachers usually write one lesson at a time. This tool writes the whole unit
at once, with skills that build on each other lesson by lesson, instead of
repeating the same content.

---

## 中文

### 它能做什么

- 输入年级（1–12 年级）、运动项目、课时数（1–20）、教学要求，一键生成一整套单元教案
- 教案内容**循序渐进**：后一课建立在前一课的基础上，不会重复
- 每课包含：教学目标、重点难点、课前准备、教学过程（准备 / 基本 / 结束）、常见错误与纠正、安全提示、课堂评价、课后作业
- 导出为 **Word（.docx）**，每课一张结构化表格，可直接打印或粘贴进学校模板
- 也可导出 **Markdown**，或用自带的网页界面操作（本地运行，不上传数据）

### 支持的项目

| 项目 | 单元示例 |
| --- | --- |
| 足球 football | 熟悉球性 → 脚内侧传球 → **脚内侧踢地滚球** → 接球 → 运球 → 射门 → 小型比赛 → 考核 |
| 篮球 basketball | 运球 → 胸前传接球 → 行进间运球 → 投篮 → 上篮 → 小型比赛 → 考核 |
| 排球 volleyball | 自垫 → 正面垫球 → 传球 → 下手发球 → 垫传配合 → 考核 |
| 田径 athletics | 跑步姿势 → 站立式起跑 → 途中跑 → 弯道跑 → 接力跑 → 考核 |

> 示例：初二足球 8 课时，第 3 课就是真实课堂内容「脚内侧踢地滚球」，见 `examples/`。

### 安装

```bash
git clone <your-repo-url>
cd pe-lesson-plan-generator
pip install -r requirements.txt
```

只需要 Python 3.9+ 和 `python-docx`，没有其他依赖。

### 命令行用法

```bash
# 初二足球，8 课时，导出 Word
python -m pe_lesson_plan --grade 8 --sport football --lessons 8 --out unit.docx

# 带教学要求
python -m pe_lesson_plan --grade 8 --sport football --lessons 8 \
  --requirements "重点练脚内侧踢地滚球，兼顾体能" \
  --out unit.docx

# 导出 Markdown / 查看支持的项目
python -m pe_lesson_plan --grade 8 --sport football --lessons 8 --format md --out unit.md
python -m pe_lesson_plan --list-sports
```

参数：`--grade` 1–12；`--sport` football / basketball / volleyball / athletics；
`--lessons` 1–20；`--duration` 每课时 30–60 分钟；`--class-size` 班级人数。

### 网页界面

```bash
python -m pe_lesson_plan.web
# 打开 http://127.0.0.1:8000，填表后下载 .docx
```

### 示例输出

`examples/` 里有现成的输入和输出：

- `examples/sample_input.json` — 初二足球 8 课时的输入
- `examples/grade8_football_8lessons.docx` — 生成的 Word 文档
- `examples/grade8_football_8lessons.md` — 同一份教案的 Markdown 版

### 测试

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

### 路线图

- [ ] 支持上传学校固定模板，按原表格格式自动填入（保留列、版式、字体、页边距）
- [ ] 更多项目：跳绳、体操、武术、羽毛球
- [ ] 按课时导出单课 DOCX / 打包 ZIP
- [ ] 导出前检查：课时衔接、时间分配、安全提示是否完整

### 许可

MIT License — 见 `LICENSE`。

---

## English

### What it does

- Enter a grade (1–12), a sport, a lesson count (1–20) and teaching
  requirements, and get a complete unit plan in one command
- Content is **progressive**: each lesson builds on the previous one
- Every lesson includes objectives, key points / difficulties, preparation,
  procedure (warm-up / main / cool-down), common errors, safety notes,
  assessment and homework
- Exports to **Word (.docx)** — one structured table per lesson, ready to
  print or paste into a school template — or to **Markdown**
- A minimal local web UI is included (`python -m pe_lesson_plan.web`); it
  runs on your machine and uploads nothing

### Supported sports

Football, basketball, volleyball, athletics. See the Chinese table above
for each sport's skill ladder.

### Install

```bash
git clone <your-repo-url>
cd pe-lesson-plan-generator
pip install -r requirements.txt
```

Python 3.9+ and `python-docx` only — no other dependencies.

### CLI usage

```bash
python -m pe_lesson_plan --grade 8 --sport football --lessons 8 --out unit.docx
python -m pe_lesson_plan --grade 8 --sport football --lessons 8 \
  --requirements "focus on inside-foot ground passes" --out unit.docx
python -m pe_lesson_plan --grade 8 --sport football --lessons 8 --format md --out unit.md
python -m pe_lesson_plan --list-sports
```

### Example output

See `examples/`: `sample_input.json` (Grade 8 football, 8 lessons),
`grade8_football_8lessons.docx` and the same plan as Markdown.

### Tests

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

### Roadmap

- Fill a school's own fixed template while preserving its layout, fonts and margins
- More sports: rope skipping, gymnastics, martial arts, badminton
- Single-lesson DOCX export and ZIP packs
- Pre-export checks (progression, time allocation, safety notes)

### License

MIT — see `LICENSE`.
