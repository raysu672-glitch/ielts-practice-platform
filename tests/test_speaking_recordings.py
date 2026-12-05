"""口语练习：原音评分、48 小时保留、访问控制。"""

from __future__ import annotations

import io
import json
import math
import struct
import sys
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
import wave
from datetime import timedelta
from http.server import ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import local_server  # noqa: E402
import speaking_audio_score as audio_score  # noqa: E402
import speaking_recordings as recordings  # noqa: E402
from session_auth import cookie_name_for_role, issue_session_token  # noqa: E402

HEARD = "I usually study in the library after class with my friends and then I go home."
MODEL_JSON = '{"scores":{"FC":6,"LR":6,"GRA":5,"PR":9},"comments":{"FC":{"why_this_band":"能往下说"}}}'


def _tone(sr: int, sec: float, f0: float, f1: float, amp: float) -> list[float]:
    n = max(2, int(sr * sec))
    out: list[float] = []
    phase = 0.0
    for i in range(n):
        p = i / (n - 1)
        freq = f0 + (f1 - f0) * p
        edge = min(1.0, i / (sr * 0.008), (n - i) / (sr * 0.008))
        out.append(amp * edge * math.sin(phase))
        phase += (2 * math.pi * freq) / sr
    return out


def _silence(sr: int, sec: float) -> list[float]:
    return [0.0] * max(1, int(sr * sec))


def _wav(samples: list[float], sr: int = 16000) -> bytes:
    buf = io.BytesIO()
    with wave.open(buf, "wb") as handle:
        handle.setnchannels(1)
        handle.setsampwidth(2)
        handle.setframerate(sr)
        frames = bytearray()
        for sample in samples:
            clipped = max(-1.0, min(1.0, sample))
            value = int(round(clipped * (32768 if clipped < 0 else 32767)))
            frames += struct.pack("<h", max(-32768, min(32767, value)))
        handle.writeframes(bytes(frames))
    return buf.getvalue()


def clear_speech_wav() -> bytes:
    sr = 16000
    samples = _silence(sr, 0.35)
    for start, end in ((130, 210), (220, 120), (140, 200), (190, 115)):
        for step in range(6):
            stressed = step % 2 == 0
            f0 = start + ((end - start) * step) / 5
            f1 = start + ((end - start) * (step + 1)) / 5
            samples += _tone(sr, 0.16 if stressed else 0.11, f0, f1, 0.42 if stressed else 0.13)
            samples += _silence(sr, 0.04)
        samples += _silence(sr, 0.18)
    samples += _silence(sr, 0.3)
    return _wav(samples, sr)


def silent_wav() -> bytes:
    return _wav(_silence(16000, 2.0), 16000)


def broken_speech_wav() -> bytes:
    """Same shape as the speaking-score fixture that contains mid-word breaks and -huh-."""
    sr = 16000
    samples = _silence(sr, 0.35)
    for _ in range(4):
        samples += _tone(sr, 0.16, 150, 170, 0.4)
        samples += _silence(sr, 0.09)
        samples += _tone(sr, 0.16, 168, 150, 0.38)
        samples += _silence(sr, 0.05)
        samples += _tone(sr, 0.08, 160, 160, 0.045)
        samples += _silence(sr, 0.05)
        samples += _tone(sr, 0.2, 140, 180, 0.4)
        samples += _silence(sr, 0.2)
    samples += _silence(sr, 0.3)
    return _wav(samples, sr)


def multipart(fields: dict[str, str], files: list[tuple[str, str, bytes, str]]) -> tuple[bytes, str]:
    boundary = "----speakingtest"
    chunks: list[bytes] = []
    for name, value in fields.items():
        chunks.append(
            f'--{boundary}\r\nContent-Disposition: form-data; name="{name}"\r\n\r\n{value}\r\n'.encode()
        )
    for name, filename, content, mime in files:
        chunks.append(
            (
                f'--{boundary}\r\n'
                f'Content-Disposition: form-data; name="{name}"; filename="{filename}"\r\n'
                f"Content-Type: {mime}\r\n\r\n"
            ).encode()
            + content
            + b"\r\n"
        )
    chunks.append(f"--{boundary}--\r\n".encode())
    return b"".join(chunks), f"multipart/form-data; boundary={boundary}"


class RecordingRetentionTests(unittest.TestCase):
    def test_keeps_forty_eight_hours_then_deletes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            db = root / "ielts.db"
            audio = root / "speaking_recordings"
            local_server.init_db(db, bind_host="127.0.0.1")
            now = recordings.utc_now()
            with recordings.connect(db) as conn:
                saved = recordings.save_recording(
                    conn,
                    audio,
                    owner_role="student",
                    owner_id="2025001",
                    audio_bytes=b"x" * 1200,
                    filename="note.webm",
                    now=now,
                )
            created = now
            expires = created + timedelta(seconds=recordings.RETENTION_SECONDS)
            self.assertEqual(saved["expires_at"], recordings.iso(expires))
            self.assertEqual(saved["retention_hours"], 48)
            self.assertEqual(recordings.cleanup_expired(db, audio, now + timedelta(hours=47)), 0)
            self.assertTrue((audio / f"{saved['id']}.webm").is_file())
            removed = recordings.cleanup_expired(db, audio, now + timedelta(hours=48, seconds=1))
            self.assertGreaterEqual(removed, 1)
            self.assertFalse((audio / f"{saved['id']}.webm").exists())
            with recordings.connect(db) as conn:
                self.assertIsNone(recordings.get_recording(conn, saved["id"]))

    def test_access_owner_teacher_and_stranger(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            db = root / "ielts.db"
            audio = root / "speaking_recordings"
            local_server.init_db(db, bind_host="127.0.0.1")
            with recordings.connect(db) as conn:
                saved = recordings.save_recording(
                    conn,
                    audio,
                    owner_role="student",
                    owner_id="2025001",
                    audio_bytes=b"y" * 1500,
                    filename="mine.wav",
                )
                status, path, _row = recordings.open_recording(
                    conn, audio, saved["id"], {"role": "student", "id": "2025001"}
                )
                self.assertEqual(status, "ok")
                self.assertIsNotNone(path)
                status, _path, _row = recordings.open_recording(
                    conn, audio, saved["id"], {"role": "student", "id": "2025999"}
                )
                self.assertEqual(status, "forbidden")
                status, path, _row = recordings.open_recording(
                    conn, audio, saved["id"], {"role": "teacher", "id": "zhangxiaodong"}
                )
                self.assertEqual(status, "ok")
                self.assertTrue(path.is_file())
                status, _path, _row = recordings.open_recording(conn, audio, saved["id"], None)
                self.assertEqual(status, "forbidden")
                status, _path, _row = recordings.open_recording(
                    conn, audio, "../secret", {"role": "teacher", "id": "zhangxiaodong"}
                )
                self.assertEqual(status, "missing")


class SpeakingScoreFlowTests(unittest.TestCase):
    def setUp(self) -> None:
        self._hear = audio_score.capture_heard_words
        self._complete = audio_score.complete_with_model
        audio_score.capture_heard_words = lambda wav_bytes, **_kwargs: HEARD  # type: ignore[assignment]
        audio_score.complete_with_model = lambda _system, _user: MODEL_JSON  # type: ignore[assignment]
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.db = self.root / "ielts.db"
        self.audio = self.root / "speaking_recordings"
        self._old_db = local_server.LocalHandler.db_path
        self._old_secret = local_server.LocalHandler.session_secret
        local_server.init_db(self.db, bind_host="127.0.0.1")
        local_server.LocalHandler.db_path = self.db
        local_server.LocalHandler.session_secret = b"speaking-score-test-secret"
        self.httpd = ThreadingHTTPServer(("127.0.0.1", 0), local_server.LocalHandler)
        self.thread = threading.Thread(target=self.httpd.serve_forever, daemon=True)
        self.thread.start()
        host, port = self.httpd.server_address[:2]
        self.base = f"http://{host}:{port}"

    def tearDown(self) -> None:
        audio_score.capture_heard_words = self._hear
        audio_score.complete_with_model = self._complete
        self.httpd.shutdown()
        self.httpd.server_close()
        local_server.LocalHandler.db_path = self._old_db
        local_server.LocalHandler.session_secret = self._old_secret
        self.tmp.cleanup()

    def _cookie(self, role: str, subject: str) -> str:
        token = issue_session_token(
            role=role,
            subject_id=subject,
            secret=local_server.LocalHandler.session_secret,
        )
        return f"{cookie_name_for_role(role)}={token}"

    def _post_score(self, cookie: str, wav: bytes | None, extra: dict[str, str] | None = None) -> tuple[int, dict]:
        fields = {"part": "p1", "question": "Do you like studying?", "category": "事实", "duration_s": "8"}
        if extra:
            fields.update(extra)
        files = []
        if wav is not None:
            files.append(("file", "recording.wav", wav, "audio/wav"))
        body, content_type = multipart(fields, files)
        req = urllib.request.Request(
            self.base + "/api/speaking/score",
            data=body,
            headers={"Content-Type": content_type, "Cookie": cookie},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                raw = resp.read()
                status = getattr(resp, "status", 200)
        except urllib.error.HTTPError as exc:
            raw = exc.read()
            status = exc.code
        return status, json.loads(raw.decode("utf-8"))

    def _get(self, path: str, cookie: str = "") -> tuple[int, bytes, str]:
        headers = {}
        if cookie:
            headers["Cookie"] = cookie
        req = urllib.request.Request(self.base + path, headers=headers, method="GET")
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                return getattr(resp, "status", 200), resp.read(), resp.headers.get("Cache-Control", "")
        except urllib.error.HTTPError as exc:
            return exc.code, exc.read(), exc.headers.get("Cache-Control", "")

    def test_reliable_audio_scores_from_recording_not_client_transcript(self) -> None:
        status, payload = self._post_score(
            self._cookie("student", "2025001"),
            clear_speech_wav(),
            {"transcript": "BANANA WORD NOT IN THE RECORDING"},
        )
        self.assertEqual(status, 200, payload)
        data = payload["data"]
        report = data["report"]
        self.assertTrue(data["reliable_audio"])
        self.assertEqual(data["heard_via"], "scoring_listen")
        self.assertEqual(data["asr_transcript"], HEARD)
        self.assertEqual(data["heard_transcript"], HEARD)
        self.assertFalse(data["audio_restored"])
        self.assertNotIn("BANANA", json.dumps(data, ensure_ascii=False))
        self.assertEqual(report["pack_version"], "1.2")
        self.assertEqual(report["calibration_sample_count"], 8)
        self.assertEqual(report["score_kind"], "mock_independent")
        self.assertTrue(report["teacher_review"]["required"])
        self.assertNotEqual(report["scores"]["PR"], 9)
        self.assertEqual(report["scores"]["PR"], data["original_audio"]["band"])
        self.assertIsNotNone(report["scores"]["overall"])
        self.assertEqual(report["meta"]["pronunciation_score_status"], "scored")
        why = report["comments"]["FC"]["why_this_band"]
        self.assertIn("「", why)
        self.assertIn("usually study", why.lower())
        self.assertIn("library", data["html"].lower())
        recording = data["recording"]
        self.assertEqual(recording["retention_hours"], 48)
        code, body, cache = self._get(recording["url"], self._cookie("student", "2025001"))
        self.assertEqual(code, 200)
        self.assertGreater(len(body), 1000)
        self.assertIn("private", cache)
        self.assertIn("no-store", cache)

    def test_breaks_and_huh_are_restored_into_scoring_text(self) -> None:
        status, payload = self._post_score(
            self._cookie("student", "2025001"),
            broken_speech_wav(),
            {"transcript": "BANANA WORD NOT IN THE RECORDING"},
        )
        self.assertEqual(status, 200, payload)
        data = payload["data"]
        report = data["report"]
        heard = data["heard_transcript"]
        self.assertEqual(data["asr_transcript"], HEARD)
        self.assertNotIn("[词中断开]", data["asr_transcript"])
        self.assertNotIn("-huh-", data["asr_transcript"])
        self.assertIn("[词中断开]", heard)
        self.assertIn("-huh-", heard)
        self.assertIn("I usually", heard)
        self.assertTrue(data["audio_restored"])
        self.assertNotIn("BANANA", json.dumps(data, ensure_ascii=False))
        self.assertIsInstance(report["scores"]["PR"], int)
        self.assertIsNotNone(report["scores"]["overall"])
        self.assertNotEqual(report["scores"]["PR"], 9)
        why = report["comments"]["FC"]["why_this_band"]
        self.assertIn("「", why)
        self.assertIn("usually", why.lower())
        self.assertTrue("[词中断开]" in why or "-huh-" in why or "[词中断开]" in data["html"])
        self.assertIn("不是清洗稿", (report.get("observations") or "") + data["html"])

    def test_unreliable_audio_leaves_pr_and_overall_empty(self) -> None:
        status, payload = self._post_score(self._cookie("student", "2025001"), silent_wav())
        self.assertEqual(status, 200, payload)
        report = payload["data"]["report"]
        self.assertFalse(payload["data"]["reliable_audio"])
        self.assertIsNone(report["scores"]["PR"])
        self.assertIsNone(report["scores"]["overall"])
        self.assertIsNone(report["scores"]["average"])
        self.assertEqual(report["meta"]["pronunciation_score_status"], "unavailable_no_audio")
        self.assertIn("暂缺", payload["data"]["html"])
        self.assertIn("无可靠原音", report["comments"]["PR"]["why_this_band"])

    def test_download_requires_owner_or_teacher_and_expires(self) -> None:
        status, payload = self._post_score(self._cookie("student", "2025001"), clear_speech_wav())
        self.assertEqual(status, 200, payload)
        url = payload["data"]["recording"]["url"]
        rec_id = payload["data"]["recording"]["id"]
        code, _body, _cache = self._get(url)
        self.assertEqual(code, 401)
        code, _body, _cache = self._get(url, self._cookie("student", "2025999"))
        self.assertEqual(code, 403)
        code, body, _cache = self._get(url, self._cookie("teacher", "zhangxiaodong"))
        self.assertEqual(code, 200)
        self.assertGreater(len(body), 1000)
        with recordings.connect(self.db) as conn:
            conn.execute(
                "UPDATE speaking_practice_recordings SET expires_at = ? WHERE id = ?",
                ("2000-01-01T00:00:00Z", rec_id),
            )
            conn.commit()
        code, raw, _cache = self._get(url, self._cookie("student", "2025001"))
        self.assertEqual(code, 404)
        self.assertIn("48", raw.decode("utf-8"))
        self.assertFalse(any(self.audio.glob(rec_id + "*")))

    def test_server_starts_cleanup_with_the_process(self) -> None:
        text = (SCRIPTS / "local_server.py").read_text(encoding="utf-8")
        self.assertIn("start_speaking_recording_cleanup", text)
        self.assertIn("cleanup_speaking_recordings", text)
        self.assertIn("48 hours", text)


if __name__ == "__main__":
    unittest.main()
