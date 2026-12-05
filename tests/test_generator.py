import unittest

from pe_lesson_plan import export_docx, generate_unit, list_sports, to_markdown


class TestGenerator(unittest.TestCase):
    def test_sports_available(self):
        sports = list_sports()
        self.assertIn("football", sports)
        self.assertIn("basketball", sports)
        self.assertIn("volleyball", sports)
        self.assertIn("athletics", sports)

    def test_football_8_lessons_progressive(self):
        plan = generate_unit(grade=8, sport="football", lesson_count=8)
        self.assertEqual(len(plan.lessons), 8)
        topics = [lesson.topic for lesson in plan.lessons]
        # The real classroom lesson from the author's school is in the ladder.
        self.assertTrue(any("脚内侧踢地滚球" in t for t in topics))
        self.assertEqual([lesson.number for lesson in plan.lessons], list(range(1, 9)))

    def test_lesson_count_bounds(self):
        with self.assertRaises(ValueError):
            generate_unit(grade=8, sport="football", lesson_count=0)
        with self.assertRaises(ValueError):
            generate_unit(grade=8, sport="football", lesson_count=21)
        with self.assertRaises(ValueError):
            generate_unit(grade=8, sport="unknown-sport", lesson_count=4)

    def test_1_and_20_lessons(self):
        self.assertEqual(len(generate_unit(8, "basketball", 1).lessons), 1)
        self.assertEqual(len(generate_unit(8, "basketball", 20).lessons), 20)

    def test_markdown_contains_all_lessons(self):
        plan = generate_unit(grade=8, sport="football", lesson_count=4,
                              requirements="重点练脚内侧踢地滚球")
        md = to_markdown(plan)
        self.assertIn("重点练脚内侧踢地滚球", md)
        for lesson in plan.lessons:
            self.assertIn(lesson.topic, md)

    def test_docx_roundtrip(self):
        import tempfile
        from pathlib import Path

        from docx import Document

        plan = generate_unit(grade=8, sport="football", lesson_count=8)
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "unit.docx"
            export_docx(plan, out)
            self.assertTrue(out.exists())
            self.assertGreater(out.stat().st_size, 10_000)
            doc = Document(out)
            text = "\n".join(p.text for p in doc.paragraphs)
            self.assertIn("第 1 课时", text)
            self.assertIn("脚内侧踢地滚球", text)
            # At least one table per lesson.
            self.assertGreaterEqual(len(doc.tables), 8)


if __name__ == "__main__":
    unittest.main()
