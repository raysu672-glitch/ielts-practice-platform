"""DeepSeek ASR：切段 / LCS / 拼接（不打真实网络）；主站与 P4 共用 scripts/deepseek_asr.py。"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import deepseek_asr as asr  # noqa: E402


class DeepSeekAsrHelpersTests(unittest.TestCase):
    def test_plan_chunks_short_audio_single(self) -> None:
        chunks = asr.plan_chunks(90.0, chunk_max_s=110.0, overlap_s=0.4)
        self.assertEqual(chunks, [(0.0, 90.0)])

    def test_plan_chunks_long_audio_covers_duration(self) -> None:
        duration = 280.0
        chunks = asr.plan_chunks(duration, chunk_max_s=110.0, overlap_s=0.4)
        self.assertGreaterEqual(len(chunks), 3)
        self.assertEqual(chunks[0][0], 0.0)
        end = chunks[-1][0] + chunks[-1][1]
        self.assertAlmostEqual(end, duration, places=2)
        for _start, length in chunks:
            self.assertLessEqual(length, 110.0 + 1e-6)

    def test_lcs_score_shape(self) -> None:
        orig = asr.tokenize("Trees can cool the city streets")
        rec = asr.tokenize("trees can cool the city streets today")
        matched = asr.lcs_length(orig, rec)
        self.assertEqual(matched, len(orig))
        score = round(matched / len(orig) * 100, 1)
        self.assertEqual(score, 100.0)

    def test_join_chunk_texts_dedupes_overlap(self) -> None:
        a = "trees can make a city cooler"
        b = "make a city cooler if it is summer"
        joined = asr.join_chunk_texts([a, b])
        self.assertIn("trees can make a city cooler if it is summer", joined)
        self.assertEqual(joined.lower().count("make a city cooler"), 1)

    def test_multipart_body_has_boundary(self) -> None:
        body, headers = asr.multipart_body("file", "a.wav", b"RIFF....", "audio/wav")
        self.assertIn("multipart/form-data; boundary=", headers["Content-Type"])
        self.assertIn(b'filename="a.wav"', body)

    def test_score_against_reference_keys(self) -> None:
        payload = asr.score_against_reference(
            "trees can cool the city",
            "Trees can cool the city streets",
        )
        self.assertIn("score", payload)
        self.assertIn("matched", payload)
        self.assertIn("total", payload)
        self.assertEqual(payload["recognizedText"], "trees can cool the city")
        self.assertEqual(payload["text"], payload["recognizedText"])


class DeepSeekAsrLocalServerHookTests(unittest.TestCase):
    def test_local_server_exposes_handle_p4_api(self) -> None:
        import local_server as ls

        self.assertTrue(hasattr(ls.LocalHandler, "handle_p4_api"))
        self.assertTrue(hasattr(ls.LocalHandler, "handle_p4_transcribe_local"))

    def test_parse_multipart_form_data_file_and_text(self) -> None:
        import local_server as ls

        boundary = "----unittestbound"
        body = (
            f"--{boundary}\r\n"
            'Content-Disposition: form-data; name="file"; filename="rec.wav"\r\n'
            "Content-Type: audio/wav\r\n\r\n"
        ).encode() + b"RIFFDATA" + (
            f"\r\n--{boundary}\r\n"
            'Content-Disposition: form-data; name="text"\r\n\r\n'
            "hello trees\r\n"
            f"--{boundary}--\r\n"
        ).encode()
        fields = ls.parse_multipart_form_data(
            body, f"multipart/form-data; boundary={boundary}"
        )
        self.assertEqual(fields["file"][0], b"RIFFDATA")
        self.assertEqual(fields["file"][1], "rec.wav")
        self.assertEqual(fields["text"][0], b"hello trees")
        self.assertIsNone(fields["text"][1])


if __name__ == "__main__":
    unittest.main()
