"""学生端闯关地图入口：放在学习进度右侧，并嵌入真实地图页。"""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INDEX = (ROOT / "sources" / "tinglidanciceshi" / "index.html").read_text(encoding="utf-8")
STUDENT_JS = (ROOT / "sources" / "tinglidanciceshi" / "js" / "student.js").read_text(encoding="utf-8")
PROGRESS_JS = (ROOT / "sources" / "v2-progress" / "progress.js").read_text(encoding="utf-8")


class StudentChallengeTabTest(unittest.TestCase):
    def test_challenge_tab_sits_immediately_right_of_progress(self) -> None:
        progress = INDEX.find('data-student-tab="progress"')
        challenge = INDEX.find('data-student-tab="challenge"')
        history = INDEX.find('data-student-tab="history"')
        self.assertGreater(progress, 0)
        self.assertGreater(challenge, progress)
        self.assertGreater(history, challenge)
        self.assertIn(">闯关地图</div>", INDEX)
        self.assertIn('id="challengeMapIframe"', INDEX)
        self.assertIn('id="studentTabChallenge"', INDEX)
        self.assertEqual(INDEX.count("<html"), 1)
        self.assertEqual(INDEX.count('id="studentLoginScreen"'), 1)

    def test_challenge_tab_loads_embedded_real_map(self) -> None:
        self.assertIn("function loadChallengeMapFrame()", STUDENT_JS)
        self.assertIn("/v2-progress/?embed=1", STUDENT_JS)
        self.assertNotIn("/v2-progress/?demo=1", STUDENT_JS)
        self.assertIn("tab === 'challenge'", STUDENT_JS)

    def test_embedded_map_does_not_open_demo_page(self) -> None:
        self.assertIn("const demo = params.get('demo') === '1' && !embed;", PROGRESS_JS)
        self.assertIn("const demoLink = embed ? '' :", PROGRESS_JS)
        self.assertIn("这里会显示你的闯关路线", PROGRESS_JS)

    def test_map_binds_account_and_rolls_unit_wrong_books(self) -> None:
        progress_html = (ROOT / "sources" / "v2-progress" / "index.html").read_text(encoding="utf-8")
        self.assertIn('id="account"', progress_html)
        self.assertIn("当前账号", PROGRESS_JS)
        self.assertIn("本关错题本", PROGRESS_JS)
        self.assertIn("训练错题本", PROGRESS_JS)
        self.assertIn("studentModuleWrongUrl", PROGRESS_JS)
        self.assertIn("student=' + sid", STUDENT_JS.replace('"', "'"))
        self.assertIn("汇总本训练各小关错题本", STUDENT_JS)
        self.assertIn("wrongBookUnitId", STUDENT_JS)

    def test_map_header_opens_figure_hall(self) -> None:
        progress_html = (ROOT / "sources" / "v2-progress" / "index.html").read_text(encoding="utf-8")
        awards = progress_html.find('id="awards"')
        figures = progress_html.find('id="figures"')
        self.assertGreater(awards, 0)
        self.assertGreater(figures, awards)
        self.assertIn('data-action="figures"', progress_html)
        self.assertIn('id="hall"', progress_html)
        self.assertIn("虚拟手办收藏馆", progress_html)
        self.assertIn("figure_hall.js", progress_html)
        self.assertIn('id="hallBody"', progress_html)
        self.assertIn("function openHall()", PROGRESS_JS)
        self.assertIn("action === 'figures'", PROGRESS_JS)
        self.assertIn("action === 'hall-zone'", PROGRESS_JS)
        hall_js = (ROOT / "sources" / "v2-progress" / "figure_hall.js").read_text(encoding="utf-8")
        self.assertIn("prefix: 'L'", hall_js)
        self.assertIn("281", hall_js)
        self.assertIn("展柜", hall_js)

    def test_each_module_board_shows_pass_condition(self) -> None:
        self.assertIn("function subjectPassLine(sub)", PROGRESS_JS)
        self.assertIn('class="module-pass"', PROGRESS_JS)
        self.assertIn("本单元抽 5 句，看中文说英文，通过 4 句", PROGRESS_JS)
        self.assertIn("本单元抽 5 题，通过 4 题", PROGRESS_JS)
        self.assertIn("本单元抽 2 题，两题都通过", PROGRESS_JS)
        self.assertIn("按步骤背完标准版，每步都说到且顺序正确", PROGRESS_JS)
        self.assertIn("用 1 倍速及以上跟读整篇", PROGRESS_JS)
        self.assertIn("本单元测试正确率达到", PROGRESS_JS)
        self.assertNotIn("目标 ${scoreText(target)}", PROGRESS_JS)

    def test_map_restores_last_focus(self) -> None:
        self.assertIn("stored('focus', JSON.stringify(", PROGRESS_JS)
        self.assertIn("const remembered = !prev && lastFocus();", PROGRESS_JS)

    def test_speaking_unit_links_keep_scope(self) -> None:
        self.assertIn("questionKeys", PROGRESS_JS)
        self.assertIn("materialId", PROGRESS_JS)
        self.assertIn("speakingUnitTestUrl", STUDENT_JS)
        self.assertIn("speakingContentRefForUnits", STUDENT_JS)
        self.assertIn("rawModuleType", STUDENT_JS)
        self.assertIn("speakingScoped", PROGRESS_JS)


if __name__ == "__main__":
    unittest.main()
