"""评论区长图的文件选取、隔离和离线编辑器入口。"""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "skills/vibe-video-pipeline/scripts"
sys.path.insert(0, str(SCRIPTS))
import summary


class Summary(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.p = Path(tmp.name, "episode")
        (self.p / "materials").mkdir(parents=True)
        self.t = self.p / "materials/timing.json"
        self.t.write_text(json.dumps(dict(total=20, scenes=[], lines=[
            dict(scene="s", t=0, end=10, text="测量</script><b>。", note="工作备注", shot="分镜备注")
        ])), "utf-8")

    def test_offline_editor(self):
        (self.p / "series.json").write_text('{"handle":"小树","final_voice":"privateVoice"}', "utf-8")
        (self.p / "上传版.md").write_text("# 选取标题\n\n不是标题", "utf-8")
        result = subprocess.run([sys.executable, SCRIPTS / "vk", "summary", self.p], check=True, capture_output=True)
        page = self.p / "发布物料/省流编辑器.html"
        self.assertIn(str(page), result.stdout.decode())
        html = page.read_text("utf-8")
        self.assertIn("小树", html)
        self.assertIn("选取标题", html)
        for forbidden in ("测量</script>", "工作备注", "分镜备注", "privateVoice", "不是标题", str(self.p)):
            self.assertNotIn(forbidden, html)
        self.assertEqual([page], list(page.parent.iterdir()))

    def test_sources(self):
        draft = self.p / summary.DRAFT
        draft.parent.mkdir()
        draft.write_text('{"items":[],"lead":"作者原文"}', "utf-8")
        self.assertEqual(summary.payload(self.p)["draft"]["lead"], "作者原文")
        self.assertIn("timing", summary.payload(self.p, "materials/timing.json"))
        self.assertEqual(draft.read_text("utf-8"), '{"items":[],"lead":"作者原文"}')
        draft.unlink()
        self.t.write_text('{"lines":[]}')
        (self.p / "script.md").write_text("# 总题\n## 章节\n原句。\n（画面：放图）", "utf-8")
        self.assertEqual(summary.payload(self.p)["timing"]["lines"], [{"scene":0, "text":"原句。"}])
        for name in ("one.srt", "two.srt"):
            (self.p / name).write_text("字幕", "utf-8-sig")
        with self.assertRaisesRegex(ValueError, "--source"):
            summary.payload(self.p)
        self.assertEqual(summary.payload(self.p, "one.srt")["subtitles"], "字幕")
        self.assertIn("warning", summary.payload(self.p, allow_empty=True))

    def test_no_outside_reads(self):
        outside = self.p.parent / "other.json"
        outside.write_text('{"items":[],"lead":"external"}')
        self.t.unlink()
        self.t.symlink_to(outside)
        with self.assertRaises(ValueError):
            summary.payload(self.p)
        with self.assertRaises(ValueError):
            summary.payload(self.p, "../other.json")


if __name__ == "__main__":
    unittest.main()
