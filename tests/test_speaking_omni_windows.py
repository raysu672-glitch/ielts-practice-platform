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

    def test_long_clip_capped(self):
        wins = pick_audio_windows(600.0, chunk_s=25.0, max_windows=6)
        self.assertEqual(len(wins), 6)
        self.assertLessEqual(max(w[1] for w in wins), 25.0 + 1e-6)
        self.assertAlmostEqual(wins[0][0], 0.0)
        self.assertGreater(wins[-1][0], 100.0)

    def test_segment_midpoints_preferred(self):
        wins = pick_audio_windows(
            720.0,
            chunk_s=25.0,
            max_windows=6,
            segment_ranges=[(10.0, 120.0), (200.0, 320.0), (500.0, 700.0)],
        )
        self.assertGreaterEqual(len(wins), 3)
        # first window should land inside first segment
        self.assertGreaterEqual(wins[0][0], 10.0)
        self.assertLessEqual(wins[0][0] + wins[0][1], 120.0 + 1e-6)

    def test_speaking_settings_defaults_without_key(self):
        s = speaking_ai_settings()
        self.assertIn("siliconflow", s["base_url"])
        self.assertIn("Qwen3-Omni", s["model"])


if __name__ == "__main__":
    unittest.main()
