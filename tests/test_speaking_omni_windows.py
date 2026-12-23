# -*- coding: utf-8 -*-
import unittest
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from speaking_omni_score import pick_audio_windows  # noqa: E402
from ai_config import speaking_ai_settings  # noqa: E402


class SpeakingOmniWindowTests(unittest.TestCase):
    def test_short_clip_one_window(self):
        wins = pick_audio_windows(18.0, chunk_s=25.0, max_windows=4)
        self.assertEqual(len(wins), 1)
        self.assertAlmostEqual(wins[0][0], 0.0)
        self.assertAlmostEqual(wins[0][1], 18.0)

    def test_long_clip_full_contiguous_coverage(self):
        wins = pick_audio_windows(600.0, chunk_s=25.0, max_windows=48)
        self.assertEqual(len(wins), 24)
        self.assertAlmostEqual(wins[0][0], 0.0)
        self.assertAlmostEqual(wins[-1][0] + wins[-1][1], 600.0)
        # contiguous, no gaps
        cursor = 0.0
        for start, length in wins:
            self.assertAlmostEqual(start, cursor)
            self.assertLessEqual(length, 25.0 + 1e-6)
            cursor = start + length

    def test_segment_ranges_ignored_still_full_cover(self):
        wins = pick_audio_windows(
            100.0,
            chunk_s=25.0,
            max_windows=48,
            segment_ranges=[(10.0, 30.0), (60.0, 90.0)],
        )
        self.assertEqual(len(wins), 4)
        self.assertAlmostEqual(wins[0][0], 0.0)
        self.assertAlmostEqual(wins[-1][0] + wins[-1][1], 100.0)

    def test_hard_cap_raises(self):
        with self.assertRaises(RuntimeError):
            pick_audio_windows(600.0, chunk_s=25.0, max_windows=6)

    def test_speaking_settings_defaults_without_key(self):
        s = speaking_ai_settings()
        self.assertIn("siliconflow", s["base_url"])
        self.assertIn("Qwen3-Omni", s["model"])


if __name__ == "__main__":
    unittest.main()
