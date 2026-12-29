#!/usr/bin/env python3
"""Local static server plus SQLite API for the IELTS practice platform.

This keeps the current front-end database style intact through
`sources/tinglidanciceshi/local_db_client.js`, while storing data in SQLite.
It is suitable for local testing and later Debian deployment.
"""

from __future__ import annotations

import argparse
import json
import mimetypes
import os
import shutil
import sqlite3
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from contextlib import closing
from http import HTTPStatus
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any, Optional


ROOT = Path(__file__).resolve().parents[1]
_SCRIPTS_DIR = Path(__file__).resolve().parent
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))

from ai_config import (  # noqa: E402
    ai_settings,
    load_ai_env,
    load_env_file,
    speaking_ai_settings,
)
try:
    from luboke_api import (  # noqa: E402
        get_course,
        load_catalog,
        load_courses,
        public_catalog,
        save_catalog,
        teacher_catalog,
    )
    from oss_sign import list_object_keys, oss_configured, sign_get_url  # noqa: E402
except ImportError:  # Recorded-course modules are optional; homework deploy must still boot.
    def get_course(*_a, **_k):
        return None

    def load_courses(*_a, **_k):
        return []

    def load_catalog(*_a, **_k):
        return {"subjects": []}

    def flatten_courses(*_a, **_k):
        return []

    def public_course(item):
        return item

    def public_catalog(*_a, **_k):
        return {"subjects": []}

    def teacher_catalog(*_a, **_k):
        return {"subjects": []}

    def save_catalog(*_a, **_k):
        raise RuntimeError("录播课模块未部署")

    def oss_configured(*_a, **_k):
        return False

    def sign_get_url(*_a, **_k):
        raise RuntimeError("录播课模块未部署")

    def list_object_keys(*_a, **_k):
        return []
from activity_log import (  # noqa: E402
    ensure_activity_tables,
    list_student_activity,
    log_activity,
    log_student_client_events,
)
from debug_trace import log_student_debug_events  # noqa: E402
try:
    from vocab.bridge import handle_vocab_api  # noqa: E402
except ImportError:  # optional until vocab package is deployed
    handle_vocab_api = None  # type: ignore

# Teacher activity timeline: human-readable subject names for task events.
TASK_MODULE_LABELS = {
    "dictation": "听力1000词",
    "listening_basic": "听力基础词汇",
    "reading_synonym": "阅读同义替换",
    "writing_phrase": "写作词伙",
    "sentence": "长难句分析",
    "listening_synonym": "听力同义替换",
    "writing_translate": "写作句子翻译",
    "listening_p4_speed": "听力跟读",
    "writing_correction": "作文批改",
    "speaking": "口语练习",
    "vocab": "单词",
}


def _activity_plan_context(conn: Any, plan_item_id: Any) -> dict[str, str]:
    """Resolve module/unit labels for a plan_item_id (best-effort)."""
    out = {"module_type": "", "module_name": "", "unit_id": "", "unit_title": ""}
    try:
        pid = int(plan_item_id)
    except (TypeError, ValueError):
        return out
    row = conn.execute(
        """
        SELECT pi.module_type AS plan_mt, pi.unit_id AS plan_uid,
               tu.module_type AS unit_mt, tu.title AS unit_title
        FROM plan_items pi
        LEFT JOIN task_units tu ON tu.unit_id = pi.unit_id
        WHERE pi.id = ?
        """,
        (pid,),
    ).fetchone()
    if not row:
        return out
    mt = str(row["plan_mt"] or row["unit_mt"] or "").strip()
    uid = str(row["plan_uid"] or "").strip()
    title = str(row["unit_title"] or "").strip()
    out["module_type"] = mt
    out["unit_id"] = uid
    out["unit_title"] = title
    out["module_name"] = TASK_MODULE_LABELS.get(mt, mt)
    return out
from cors_utils import cors_headers_for_origin  # noqa: E402
from password_utils import (  # noqa: E402
    authenticate_row_password,
    hash_password,
    is_password_hashed,
    verify_password,
)
from session_auth import (  # noqa: E402
    SESSION_COOKIE_NAME,
    build_session_cookie,
    cookie_name_for_role,
    issue_session_token,
    load_session_secret,
    parse_session_token,
    public_student,
    public_teacher,
    read_cookie_header,
)


from student_api import (  # noqa: E402
    apply_wrong_item_results,
    apply_wrong_word_results,
    change_password as student_change_password,
    insert_study_session,
    insert_test_record,
    load_progress,
    load_speaking_best_scores,
    load_standards,
    load_test_records,
    load_word_mastery,
    load_wrong_book_items,
    load_wrong_words,
    threshold_for_module as student_threshold_for_module,
    upsert_speaking_best_score,
    upsert_word_mastery,
)
from placement_api import (  # noqa: E402
    ensure_placement_guest_table,
    insert_placement_guest,
    list_placement_guests,
)
from trial_api import (  # noqa: E402
    claim_trial_code,
    create_trial_code,
    ensure_trial_tables,
    get_trial_progress,
    list_trial_guests,
    login_trial,
    save_trial_progress,
)
DEFAULT_STATIC_DIR = ROOT / "sources"

from teacher_api import (  # noqa: E402
    PASSWORD_RESET_ACTION,
    create_student,
    create_students_batch,
    create_teacher,
    list_duplicate_name_groups,
    list_standards as list_teacher_standards,
    list_students,
    list_teachers,
    list_test_records as list_teacher_test_records,
    load_overview,
    load_student_detail,
    lookup_student_by_id,
    merge_students,
    reset_student_password,
    reset_teacher_password,
    toggle_student_status,
    toggle_teacher_status,
    update_standard,
    update_student,
    update_teacher,
)
from task_api import (  # noqa: E402
    class_overview as task_class_overview,
    clear_gendu_assignment as task_clear_gendu_assignment,
    clear_plan_pause as task_clear_plan_pause,
    complete_study as task_complete_study,
    ensure_task_tables,
    get_gendu_assignment as task_get_gendu_assignment,
    get_plan as task_get_plan,
    get_time_profile as task_get_time_profile,
    get_today as task_get_today,
    insert_stage_test as task_insert_stage_test,
    list_units as task_list_units,
    normalize_stage_test_positions,
    preview_daily_pack as task_preview_daily_pack,
    preview_daily_pack_items as task_preview_daily_pack_items,
    put_gendu_assignment as task_put_gendu_assignment,
    put_plan_draft as task_put_plan_draft,
    put_plan_pause as task_put_plan_pause,
    put_time_profile as task_put_time_profile,
    clear_daily_schedule as task_clear_daily_schedule,
    report_gendu_practice as task_report_gendu_practice,
    seed_mvp_units,
    stage_tests_pending as task_stage_tests_pending,
    submit_stage_test as task_submit_stage_test,
    update_scope_progress as task_update_scope_progress,
)
from v2_progress_api import build_route_facts as v2_build_route_facts  # noqa: E402
from p2_material_test import handle_attempt as p2_material_handle_attempt  # noqa: E402
from p2_apply_test import GraderUnavailable as P2GraderUnavailable, handle as p2_apply_handle  # noqa: E402
from complex_test import handle as complex_test_handle  # noqa: E402
from p1_test import handle as p1_test_handle  # noqa: E402
from v2_unit_test import handle as v2_unit_test_handle  # noqa: E402
from jianya_api import (  # noqa: E402
    add_recipients as jianya_add_recipients,
    create_assignment as jianya_create_assignment,
    create_pack as jianya_create_pack,
    delete_assignment as jianya_delete_assignment,
    delete_pack as jianya_delete_pack,
    ensure_jianya_tables,
    get_assignment as jianya_get_assignment,
    get_draft as jianya_get_draft,
    get_roster as jianya_get_roster,
    is_recipient as jianya_is_recipient,
    list_all_packs as jianya_list_all_packs,
    list_assignments as jianya_list_assignments,
    list_student_assignments as jianya_list_student_assignments,
    list_student_submissions as jianya_list_student_submissions,
    list_submissions as jianya_list_submissions,
    normalize_pack_subject as jianya_normalize_pack_subject,
    PACK_SUBJECTS as JIANYA_PACK_SUBJECTS,
    DEFAULT_SUBJECT as JIANYA_DEFAULT_SUBJECT,
    publish_from_packs as jianya_publish_from_packs,
    save_draft as jianya_save_draft,
    save_review as jianya_save_review,
    save_submission as jianya_save_submission,
    teacher_owns_assignment as jianya_teacher_owns_assignment,
    update_assignment_due as jianya_update_assignment_due,
)
from mock_speaking_api import (  # noqa: E402
    cleanup_old_audio,
    create_mock_exam,
    ensure_mock_speaking_tables,
    get_mock_exam,
    list_student_mock_exams,
    list_teacher_mock_exams,
    save_mock_audio,
    submit_mock_exam,
)
from practice_speaking_audio import (  # noqa: E402
    DEFAULT_RETENTION_HOURS,
    RETENTION_HINT,
    build_download_filename,
    cleanup_old_practice_audio,
    ensure_practice_speaking_tables,
    get_practice_audio_row,
    is_practice_audio_expired,
    list_student_practice_recordings,
    practice_audio_dir,
    practice_recording_public,
    resolve_practice_audio_file,
    save_practice_audio,
    update_practice_report,
)
DEFAULT_DB_PATH = ROOT / "data" / "ielts_local.db"
DEFAULT_P4_ASR_BASE = "https://p4.oyenglish.com.cn"
DEFAULT_WRITING_API_BASE = "http://127.0.0.1:8080"
WRITING_BACKEND_DIR = ROOT / "sources" / "xiezuopigai" / "ielts-writing-backend"
JIANYA_DIR = ROOT / "sources" / "jianyazhenti"
JIANYA_DIST = JIANYA_DIR / "dist"
JIANYA_EXAM_DATA = JIANYA_DIR / "exam-data"


def parse_multipart_form_data(
    body: bytes, content_type: str
) -> dict[str, tuple[Optional[bytes], Optional[str]]]:
    """Parse multipart/form-data without cgi (removed in Python 3.13).

    Returns name -> (payload_bytes, filename_or_None). Text fields have
    filename None; file fields keep the client filename when present.
    """
    ctype = content_type or ""
    boundary = ""
    for part in ctype.split(";"):
        part = part.strip()
        if part.lower().startswith("boundary="):
            boundary = part[9:].strip().strip('"')
            break
    if not boundary:
        raise ValueError("multipart 缺少 boundary")

    delim = b"--" + boundary.encode("ascii", errors="ignore")
    if delim not in body:
        raise ValueError("multipart 内容与 boundary 不匹配")

    result: dict[str, tuple[Optional[bytes], Optional[str]]] = {}
    for chunk in body.split(delim):
        if not chunk or chunk in (b"--", b"--\r\n", b"--\n"):
            continue
        if chunk.startswith(b"--"):
            continue
        if chunk.startswith(b"\r\n"):
            chunk = chunk[2:]
        elif chunk.startswith(b"\n"):
            chunk = chunk[1:]
        if chunk.endswith(b"\r\n"):
            chunk = chunk[:-2]
        elif chunk.endswith(b"\n"):
            chunk = chunk[:-1]

        header_blob, sep, payload = chunk.partition(b"\r\n\r\n")
        if not sep:
            header_blob, sep, payload = chunk.partition(b"\n\n")
        if not sep:
            continue

        name = ""
        filename: Optional[str] = None
        for line in header_blob.replace(b"\r\n", b"\n").split(b"\n"):
            if b":" not in line:
                continue
            key, _, value = line.partition(b":")
            if key.strip().lower() != b"content-disposition":
                continue
            value_s = value.decode("utf-8", errors="replace")
            for token in value_s.split(";"):
                token = token.strip()
                if token.lower().startswith("name="):
                    name = token[5:].strip().strip('"')
                elif token.lower().startswith("filename="):
                    filename = token[9:].strip().strip('"')
        if not name:
            continue
        result[name] = (payload, filename)
    return result

ALLOWED_TABLES = {
    "teacher_config",
    "teachers",
    "students",
    "pass_standards",
    "test_records",
    "study_sessions",
    "word_mastery",
    "wrong_words",
}

JSON_COLUMNS = {"details"}
BOOL_COLUMNS = {"is_password_changed", "is_active", "is_passed", "is_mastered", "last_result"}


def build_jianya_catalog(data_root: Path) -> dict[str, Any]:
    books: list[dict[str, Any]] = []
    if not data_root.is_dir():
        return {"books": books}
    for item in data_root.iterdir():
        if not item.is_dir() or not item.name.startswith("academic"):
            continue
        suffix = item.name[len("academic") :]
        if not suffix.isdigit():
            continue
        book_id = int(suffix)
        label = f"ACADEMIC {book_id}"
        scraped_at = ""
        manifest_path = item / "manifest.json"
        if manifest_path.is_file():
            try:
                manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
                label = str(manifest.get("label") or label)
                scraped_at = str(manifest.get("scrapedAt") or "")
            except (OSError, json.JSONDecodeError, TypeError):
                pass
        books.append(
            {
                "bookId": book_id,
                "folder": item.name,
                "label": label,
                "scrapedAt": scraped_at,
            }
        )
    books.sort(key=lambda row: int(row["bookId"]), reverse=True)
    return {"books": books}


def is_safe_identifier(value: str) -> bool:
    return bool(value) and value.replace("_", "").isalnum()


def now_sql() -> str:
    return "strftime('%Y-%m-%dT%H:%M:%fZ','now')"


def connect(db_path: Path) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def migrate_teachers_username_to_teacher_id(conn: sqlite3.Connection) -> None:
    """Rebuild legacy teachers(id, username, ...) into teachers(teacher_id PK, ...)."""
    tables = {
        r[0]
        for r in conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table'"
        ).fetchall()
    }
    # Resume a failed mid-migration if the new table is empty but legacy remains.
    if "teachers_legacy" in tables and "teachers" in tables:
        new_cols = {r[1] for r in conn.execute("PRAGMA table_info(teachers)").fetchall()}
        row_count = conn.execute("SELECT COUNT(*) FROM teachers").fetchone()[0]
        if "teacher_id" in new_cols and row_count == 0:
            conn.execute("DROP TABLE teachers")
            tables.discard("teachers")
            # fall through to rebuild from teachers_legacy below after rename skip
        elif "teacher_id" in new_cols and row_count > 0:
            conn.execute("DROP TABLE IF EXISTS teachers_legacy")
            return

    source = None
    if "teachers" in tables:
        columns = {r[1] for r in conn.execute("PRAGMA table_info(teachers)").fetchall()}
        if "teacher_id" in columns:
            return
        if "username" not in columns:
            return
        conn.execute("ALTER TABLE teachers RENAME TO teachers_legacy")
        source = "teachers_legacy"
    elif "teachers_legacy" in tables:
        columns = {
            r[1] for r in conn.execute("PRAGMA table_info(teachers_legacy)").fetchall()
        }
        if "username" not in columns:
            return
        source = "teachers_legacy"
    else:
        return

    columns = {r[1] for r in conn.execute(f"PRAGMA table_info({source})").fetchall()}
    is_password_changed_expr = (
        "COALESCE(is_password_changed, 0)"
        if "is_password_changed" in columns
        else "0"
    )
    position_expr = "COALESCE(position, '')" if "position" in columns else "''"
    subjects_expr = "COALESCE(subjects, '')" if "subjects" in columns else "''"

    conn.executescript(
        f"""
        CREATE TABLE teachers (
            teacher_id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            password TEXT NOT NULL,
            is_password_changed INTEGER DEFAULT 0,
            position TEXT DEFAULT '',
            subjects TEXT DEFAULT '',
            status TEXT DEFAULT 'active' CHECK (status IN ('active', 'inactive')),
            created_at TEXT DEFAULT ({now_sql()}),
            updated_at TEXT DEFAULT ({now_sql()})
        );
        INSERT INTO teachers (
            teacher_id, name, password,
            is_password_changed, position, subjects, status,
            created_at, updated_at
        )
        SELECT
            username,
            name,
            password,
            {is_password_changed_expr},
            {position_expr},
            {subjects_expr},
            CASE WHEN status IN ('active', 'inactive') THEN status ELSE 'active' END,
            created_at,
            updated_at
        FROM {source};
        DROP TABLE {source};
        """
    )


def migrate_teachers_profile_columns(conn: sqlite3.Connection) -> None:
    """Add profile fields to teachers for existing databases."""
    row = conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name='teachers'"
    ).fetchone()
    if not row:
        return
    columns = {r[1] for r in conn.execute("PRAGMA table_info(teachers)").fetchall()}
    alterations = []
    if "position" not in columns:
        alterations.append("ALTER TABLE teachers ADD COLUMN position TEXT DEFAULT ''")
    if "subjects" not in columns:
        alterations.append("ALTER TABLE teachers ADD COLUMN subjects TEXT DEFAULT ''")
    if "is_password_changed" not in columns:
        alterations.append(
            "ALTER TABLE teachers ADD COLUMN is_password_changed INTEGER DEFAULT 0"
        )
    if "jianya_last_subject" not in columns:
        alterations.append(
            "ALTER TABLE teachers ADD COLUMN jianya_last_subject TEXT DEFAULT 'listening'"
        )
    for sql in alterations:
        conn.execute(sql)


def _as_int(value: Any, default: int = 0) -> int:
    """把请求体里的值安全转成非负整数；非法值回落到 default。"""
    try:
        return max(0, int(float(value)))
    except (TypeError, ValueError):
        return default


def _drop_default_password_column(conn: sqlite3.Connection, table: str) -> None:
    columns = {r[1] for r in conn.execute(f"PRAGMA table_info({table})").fetchall()}
    if "default_password" not in columns:
        return
    try:
        conn.execute(f"ALTER TABLE {table} DROP COLUMN default_password")
        return
    except sqlite3.OperationalError:
        pass
    conn.execute("PRAGMA foreign_keys=OFF")
    try:
        if table == "students":
            conn.execute("DROP TABLE IF EXISTS students_new")
            conn.executescript(
                f"""
                CREATE TABLE students_new (
                    student_id TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    password TEXT NOT NULL,
                    is_password_changed INTEGER DEFAULT 0,
                    target_score REAL DEFAULT 6.5 CHECK (target_score IN (6, 6.5, 7)),
                    status TEXT DEFAULT 'active' CHECK (status IN ('active', 'inactive')),
                    created_at TEXT DEFAULT ({now_sql()}),
                    updated_at TEXT DEFAULT ({now_sql()})
                );
                INSERT INTO students_new (
                    student_id, name, password, is_password_changed,
                    target_score, status, created_at, updated_at
                )
                SELECT
                    student_id,
                    name,
                    password,
                    is_password_changed,
                    CASE
                        WHEN target_score IN (6, 6.5, 7) THEN target_score
                        ELSE 6.5
                    END,
                    CASE
                        WHEN status IN ('active', 'inactive') THEN status
                        ELSE 'active'
                    END,
                    created_at,
                    updated_at
                FROM students;
                DROP TABLE students;
                ALTER TABLE students_new RENAME TO students;
                """
            )
        elif table == "teachers":
            conn.execute("DROP TABLE IF EXISTS teachers_new")
            conn.executescript(
                f"""
                CREATE TABLE teachers_new (
                    teacher_id TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    password TEXT NOT NULL,
                    is_password_changed INTEGER DEFAULT 0,
                    position TEXT DEFAULT '',
                    subjects TEXT DEFAULT '',
                    status TEXT DEFAULT 'active' CHECK (status IN ('active', 'inactive')),
                    created_at TEXT DEFAULT ({now_sql()}),
                    updated_at TEXT DEFAULT ({now_sql()})
                );
                INSERT INTO teachers_new (
                    teacher_id, name, password, is_password_changed,
                    position, subjects, status, created_at, updated_at
                )
                SELECT
                    teacher_id,
                    name,
                    password,
                    is_password_changed,
                    COALESCE(position, ''),
                    COALESCE(subjects, ''),
                    CASE
                        WHEN status IN ('active', 'inactive') THEN status
                        ELSE 'active'
                    END,
                    created_at,
                    updated_at
                FROM teachers;
                DROP TABLE teachers;
                ALTER TABLE teachers_new RENAME TO teachers;
                """
            )
    finally:
        conn.execute("PRAGMA foreign_keys=ON")


def migrate_study_sessions_task_columns(conn: sqlite3.Connection) -> None:
    """Add plan_item_id / unit_id for per-task study duration (task system)."""
    tables = {
        r[0]
        for r in conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table'"
        ).fetchall()
    }
    if "study_sessions" not in tables:
        return
    cols = {r[1] for r in conn.execute("PRAGMA table_info(study_sessions)").fetchall()}
    if "plan_item_id" not in cols:
        conn.execute("ALTER TABLE study_sessions ADD COLUMN plan_item_id INTEGER")
    if "unit_id" not in cols:
        conn.execute("ALTER TABLE study_sessions ADD COLUMN unit_id TEXT")
    conn.commit()


def migrate_password_storage(conn: sqlite3.Connection) -> None:
    """Hash legacy plaintext passwords and remove default_password columns."""
    for table, id_column in (("students", "student_id"), ("teachers", "teacher_id")):
        row = conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table,),
        ).fetchone()
        if not row:
            continue
        rows = conn.execute(
            f"SELECT {id_column}, password FROM {table}"
        ).fetchall()
        for item in rows:
            stored = str(item["password"] or "")
            if stored and not is_password_hashed(stored):
                conn.execute(
                    f"UPDATE {table} SET password = ? WHERE {id_column} = ?",
                    (hash_password(stored), item[id_column]),
                )
        _drop_default_password_column(conn, table)
    conn.commit()


def migrate_wrong_words_module_type(conn: sqlite3.Connection) -> None:
    """Ensure wrong_words is scoped by module_type for parallel dictation banks."""
    row = conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name='wrong_words'"
    ).fetchone()
    if not row:
        return
    columns = [r[1] for r in conn.execute("PRAGMA table_info(wrong_words)").fetchall()]
    if "module_type" in columns:
        return
    conn.executescript(
        f"""
        ALTER TABLE wrong_words RENAME TO wrong_words_legacy;
        CREATE TABLE wrong_words (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL REFERENCES students(student_id),
            module_type TEXT NOT NULL DEFAULT 'dictation',
            word TEXT NOT NULL,
            wrong_count INTEGER DEFAULT 1,
            correct_streak INTEGER DEFAULT 0,
            last_tested TEXT DEFAULT ({now_sql()}),
            is_mastered INTEGER DEFAULT 0,
            UNIQUE(student_id, module_type, word)
        );
        INSERT INTO wrong_words (
            id, student_id, module_type, word, wrong_count,
            correct_streak, last_tested, is_mastered
        )
        SELECT
            id, student_id, 'dictation', word, wrong_count,
            correct_streak, last_tested, is_mastered
        FROM wrong_words_legacy;
        DROP TABLE wrong_words_legacy;
        CREATE INDEX IF NOT EXISTS idx_wrong_words_student_id ON wrong_words(student_id);
        CREATE INDEX IF NOT EXISTS idx_wrong_words_module_type ON wrong_words(module_type);
        """
    )


def ensure_wrong_items_table(conn: sqlite3.Connection) -> None:
    conn.executescript(
        f"""
        CREATE TABLE IF NOT EXISTS wrong_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL REFERENCES students(student_id),
            module_type TEXT NOT NULL,
            item_key TEXT NOT NULL,
            title TEXT NOT NULL DEFAULT '',
            payload TEXT NOT NULL DEFAULT '{{}}',
            wrong_count INTEGER DEFAULT 1,
            correct_streak INTEGER DEFAULT 0,
            last_tested TEXT DEFAULT ({now_sql()}),
            is_mastered INTEGER DEFAULT 0,
            source_unit_id TEXT NOT NULL DEFAULT '',
            UNIQUE(student_id, module_type, item_key)
        );
        CREATE INDEX IF NOT EXISTS idx_wrong_items_student_id ON wrong_items(student_id);
        CREATE INDEX IF NOT EXISTS idx_wrong_items_module_type ON wrong_items(module_type);
        """
    )
    ensure_wrong_source_unit_columns(conn)


def ensure_wrong_source_unit_columns(conn: sqlite3.Connection) -> None:
    """旧库补 source_unit_id：标记错题来自哪个单元测试（一单元一测）。"""
    for table in ("wrong_items", "wrong_words"):
        try:
            cols = {str(row[1]) for row in conn.execute(f"PRAGMA table_info({table})")}
        except sqlite3.OperationalError:
            continue
        if "source_unit_id" not in cols:
            conn.execute(
                f"ALTER TABLE {table} ADD COLUMN source_unit_id TEXT NOT NULL DEFAULT ''"
            )
        conn.execute(
            f"CREATE INDEX IF NOT EXISTS idx_{table}_source_unit "
            f"ON {table}(student_id, module_type, source_unit_id)"
        )


def init_db(db_path: Path, *, bind_host: str = "127.0.0.1") -> None:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    with closing(connect(db_path)) as conn:
        # teacher_config.access_password：历史遗留字段，教师登录已改用 teachers 表
        conn.executescript(
            f"""
            CREATE TABLE IF NOT EXISTS teacher_config (
                id INTEGER PRIMARY KEY DEFAULT 1,
                access_password TEXT NOT NULL DEFAULT '',
                school_name TEXT DEFAULT '藕叶英语',
                updated_at TEXT DEFAULT ({now_sql()})
            );

            CREATE TABLE IF NOT EXISTS teachers (
                teacher_id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                password TEXT NOT NULL,
                is_password_changed INTEGER DEFAULT 0,
                position TEXT DEFAULT '',
                subjects TEXT DEFAULT '',
                jianya_last_subject TEXT DEFAULT 'listening',
                status TEXT DEFAULT 'active' CHECK (status IN ('active', 'inactive')),
                created_at TEXT DEFAULT ({now_sql()}),
                updated_at TEXT DEFAULT ({now_sql()})
            );

            CREATE TABLE IF NOT EXISTS students (
                student_id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                password TEXT NOT NULL,
                is_password_changed INTEGER DEFAULT 0,
                target_score REAL DEFAULT 6.5 CHECK (target_score IN (6, 6.5, 7)),
                status TEXT DEFAULT 'active' CHECK (status IN ('active', 'inactive')),
                created_at TEXT DEFAULT ({now_sql()}),
                updated_at TEXT DEFAULT ({now_sql()})
            );

            CREATE TABLE IF NOT EXISTS pass_standards (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                module_type TEXT UNIQUE NOT NULL,
                module_name TEXT NOT NULL,
                score_6 REAL DEFAULT 70,
                score_6_5 REAL DEFAULT 80,
                score_7 REAL DEFAULT 95,
                is_active INTEGER DEFAULT 1,
                created_at TEXT DEFAULT ({now_sql()}),
                updated_at TEXT DEFAULT ({now_sql()})
            );

            CREATE TABLE IF NOT EXISTS test_records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id TEXT NOT NULL REFERENCES students(student_id),
                module_type TEXT DEFAULT 'dictation',
                module_name TEXT DEFAULT '听力1000词',
                test_type TEXT NOT NULL DEFAULT 'module_test',
                score REAL NOT NULL,
                correct_count INTEGER NOT NULL,
                total_count INTEGER NOT NULL,
                is_passed INTEGER NOT NULL,
                pass_threshold REAL NOT NULL,
                duration_seconds INTEGER DEFAULT 0,
                details TEXT DEFAULT '[]',
                started_at TEXT,
                ended_at TEXT,
                created_at TEXT DEFAULT ({now_sql()})
            );

            CREATE TABLE IF NOT EXISTS study_sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id TEXT NOT NULL REFERENCES students(student_id),
                module_type TEXT NOT NULL,
                module_name TEXT,
                session_kind TEXT DEFAULT 'study' CHECK (session_kind IN ('study', 'test')),
                words_tested INTEGER DEFAULT 0,
                initial_correct INTEGER DEFAULT 0,
                initial_wrong INTEGER DEFAULT 0,
                groups_completed INTEGER DEFAULT 0,
                plan_item_id INTEGER,
                unit_id TEXT,
                score_percent REAL,
                duration_seconds INTEGER NOT NULL DEFAULT 0,
                details TEXT DEFAULT '[]',
                started_at TEXT,
                ended_at TEXT,
                created_at TEXT DEFAULT ({now_sql()})
            );

            CREATE TABLE IF NOT EXISTS word_mastery (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id TEXT NOT NULL REFERENCES students(student_id),
                word TEXT NOT NULL,
                status TEXT DEFAULT 'learning' CHECK (status IN ('new', 'learning', 'mastered')),
                correct_count INTEGER DEFAULT 0,
                wrong_count INTEGER DEFAULT 0,
                is_initial_correct INTEGER DEFAULT 0,
                last_result INTEGER,
                last_practiced_at TEXT DEFAULT ({now_sql()}),
                created_at TEXT DEFAULT ({now_sql()}),
                updated_at TEXT DEFAULT ({now_sql()}),
                UNIQUE(student_id, word)
            );

            CREATE TABLE IF NOT EXISTS wrong_words (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id TEXT NOT NULL REFERENCES students(student_id),
                module_type TEXT NOT NULL DEFAULT 'dictation',
                word TEXT NOT NULL,
                wrong_count INTEGER DEFAULT 1,
                correct_streak INTEGER DEFAULT 0,
                last_tested TEXT DEFAULT ({now_sql()}),
                is_mastered INTEGER DEFAULT 0,
                UNIQUE(student_id, module_type, word)
            );

            CREATE TABLE IF NOT EXISTS speaking_best_scores (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id TEXT NOT NULL REFERENCES students(student_id),
                question_key TEXT NOT NULL,
                question_text TEXT NOT NULL DEFAULT '',
                part TEXT NOT NULL DEFAULT 'p1',
                best_score REAL NOT NULL,
                updated_at TEXT DEFAULT ({now_sql()}),
                UNIQUE(student_id, question_key)
            );

            CREATE INDEX IF NOT EXISTS idx_test_records_student_id ON test_records(student_id);
            CREATE INDEX IF NOT EXISTS idx_test_records_created_at ON test_records(created_at DESC);
            CREATE INDEX IF NOT EXISTS idx_test_records_module_type ON test_records(module_type);
            CREATE INDEX IF NOT EXISTS idx_study_sessions_student_id ON study_sessions(student_id);
            CREATE INDEX IF NOT EXISTS idx_study_sessions_module_type ON study_sessions(module_type);
            CREATE INDEX IF NOT EXISTS idx_study_sessions_created_at ON study_sessions(created_at DESC);
            CREATE INDEX IF NOT EXISTS idx_wrong_words_student_id ON wrong_words(student_id);
            CREATE INDEX IF NOT EXISTS idx_word_mastery_student_id ON word_mastery(student_id);
            CREATE INDEX IF NOT EXISTS idx_speaking_best_scores_student_id ON speaking_best_scores(student_id);

            CREATE TABLE IF NOT EXISTS wrong_items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id TEXT NOT NULL REFERENCES students(student_id),
                module_type TEXT NOT NULL,
                item_key TEXT NOT NULL,
                title TEXT NOT NULL DEFAULT '',
                payload TEXT NOT NULL DEFAULT '{{}}',
                wrong_count INTEGER DEFAULT 1,
                correct_streak INTEGER DEFAULT 0,
                last_tested TEXT DEFAULT ({now_sql()}),
                is_mastered INTEGER DEFAULT 0,
                UNIQUE(student_id, module_type, item_key)
            );
            CREATE INDEX IF NOT EXISTS idx_wrong_items_student_id ON wrong_items(student_id);
            CREATE INDEX IF NOT EXISTS idx_wrong_items_module_type ON wrong_items(module_type);
            """
        )

        # Existing DBs may still lack module_type; migrate before indexing that column.
        migrate_wrong_words_module_type(conn)
        migrate_teachers_username_to_teacher_id(conn)
        migrate_teachers_profile_columns(conn)
        migrate_password_storage(conn)
        migrate_study_sessions_task_columns(conn)
        conn.execute(
            "CREATE INDEX IF NOT EXISTS idx_wrong_words_module_type ON wrong_words(module_type)"
        )
        ensure_wrong_items_table(conn)
        ensure_task_tables(conn)
        ensure_activity_tables(conn)
        ensure_jianya_tables(conn)
        ensure_mock_speaking_tables(conn)
        ensure_practice_speaking_tables(conn)
        ensure_placement_guest_table(conn)
        ensure_trial_tables(conn)
        seed_mvp_units(conn)

        conn.execute(
            """
            INSERT INTO teacher_config (id, access_password, school_name)
            VALUES (1, '', '藕叶英语')
            ON CONFLICT(id) DO NOTHING
            """
        )

        admin_password = os.environ.get("IELTS_ADMIN_PASSWORD", "").strip()
        if admin_password:
            conn.execute(
                """
                INSERT INTO teachers (
                    teacher_id, name, password,
                    is_password_changed, position, subjects, status
                )
                VALUES (
                    'admin', '管理员', ?, 1, '系统管理员', '', 'active'
                )
                ON CONFLICT(teacher_id) DO NOTHING
                """,
                (hash_password(admin_password),),
            )
        else:
            print("警告：未设置 IELTS_ADMIN_PASSWORD 环境变量，未创建 admin 账号")

        if bind_host == "127.0.0.1":
            conn.execute(
                """
                INSERT INTO teachers (
                    teacher_id, name, password,
                    is_password_changed, position, subjects, status
                )
                VALUES (
                    'zhangxiaodong', '张晓东', ?, 0, '教研校长', '阅读、写作', 'active'
                )
                ON CONFLICT(teacher_id) DO NOTHING
                """,
                (hash_password("123456"),),
            )

        if admin_password:
            conn.execute(
                """
                UPDATE teachers
                SET position = '系统管理员',
                    is_password_changed = 1,
                    updated_at = strftime('%Y-%m-%dT%H:%M:%fZ','now')
                WHERE teacher_id = 'admin'
                  AND (position IS NULL OR position = '')
                """
            )

        standards = [
            ("dictation", "听力1000词", 70, 80, 90),
            ("listening_basic", "听力基础词汇", 70, 80, 90),
            ("reading_synonym", "阅读同义替换", 70, 80, 90),
            ("writing_phrase", "写作词伙", 50, 70, 90),
            ("sentence", "长难句分析", 60, 80, 80),
            ("listening_synonym", "听力同义替换", 70, 80, 90),
            ("writing_translate", "写作句子翻译", 50, 70, 90),
            ("listening_p4_speed", "听力P4跟读倍速", 70, 80, 90),
            ("writing_correction", "作文批改", 1, 1, 1),
            ("speaking", "口语练习", 5.5, 6, 6.5),
            ("dictation_learn", "听力单词学习", 70, 80, 90),
        ]
        conn.executemany(
            """
            INSERT INTO pass_standards (module_type, module_name, score_6, score_6_5, score_7)
            VALUES (?, ?, ?, ?, ?)
            ON CONFLICT(module_type) DO UPDATE SET
                module_name = excluded.module_name,
                score_6 = excluded.score_6,
                score_6_5 = excluded.score_6_5,
                score_7 = excluded.score_7,
                updated_at = strftime('%Y-%m-%dT%H:%M:%fZ','now')
            """,
            standards,
        )

        conn.execute(
            """
            INSERT INTO students (
                student_id, name, password,
                is_password_changed, target_score, status
            )
            VALUES ('2025001', '测试学生', ?, 0, 6.5, 'active')
            ON CONFLICT(student_id) DO NOTHING
            """,
            (hash_password("123456"),),
        )
        conn.commit()


def normalise_value(column: str, value: Any) -> Any:
    if column in JSON_COLUMNS and not isinstance(value, str):
        return json.dumps(value, ensure_ascii=False)
    if column in BOOL_COLUMNS and isinstance(value, bool):
        return 1 if value else 0
    return value


def row_to_dict(row: sqlite3.Row) -> dict[str, Any]:
    item = dict(row)
    for key in list(item.keys()):
        if key in JSON_COLUMNS and isinstance(item[key], str):
            try:
                item[key] = json.loads(item[key])
            except json.JSONDecodeError:
                pass
        if key in BOOL_COLUMNS and item[key] is not None:
            item[key] = bool(item[key])
    return item


def selected_columns(select_expr: str) -> str:
    expr = (select_expr or "*").strip()
    if expr == "*" or "students(" in expr:
        return "*"
    columns = [part.strip() for part in expr.split(",") if part.strip()]
    safe = [col for col in columns if is_safe_identifier(col)]
    return ", ".join(safe) if safe else "*"


def build_where(filters: list[dict[str, Any]]) -> tuple[str, list[Any]]:
    clauses = []
    params: list[Any] = []
    for filt in filters or []:
        col = str(filt.get("column", ""))
        if not is_safe_identifier(col):
            continue
        op = filt.get("operator", "eq")
        if op != "eq":
            continue
        clauses.append(f"{col} = ?")
        params.append(normalise_value(col, filt.get("value")))
    return (" WHERE " + " AND ".join(clauses), params) if clauses else ("", params)


def attach_students(conn: sqlite3.Connection, table: str, select_expr: str, rows: list[dict[str, Any]]) -> None:
    if table != "test_records" or "students(" not in (select_expr or ""):
        return
    for item in rows:
        student_id = item.get("student_id")
        student = conn.execute("SELECT name FROM students WHERE student_id = ?", (student_id,)).fetchone()
        item["students"] = {"name": student["name"]} if student else None


def query_db(db_path: Path, payload: dict[str, Any]) -> dict[str, Any]:
    table = str(payload.get("table", ""))
    if table not in ALLOWED_TABLES:
        return {"data": None, "error": {"message": f"Table not allowed: {table}"}}

    action = payload.get("action")
    with closing(connect(db_path)) as conn:
        if action == "select":
            select_expr = str(payload.get("select") or "*")
            cols = selected_columns(select_expr)
            where_sql, params = build_where(payload.get("filters") or [])
            sql = f"SELECT {cols} FROM {table}{where_sql}"
            order = payload.get("order")
            if order:
                col = str(order.get("column", ""))
                if is_safe_identifier(col):
                    direction = "ASC" if order.get("ascending", True) else "DESC"
                    sql += f" ORDER BY {col} {direction}"
            limit = payload.get("limit")
            if isinstance(limit, int) and limit > 0:
                sql += f" LIMIT {limit}"
            rows = [row_to_dict(row) for row in conn.execute(sql, params).fetchall()]
            attach_students(conn, table, select_expr, rows)
            if payload.get("single"):
                if rows:
                    return {"data": rows[0], "error": None}
                return {"data": None, "error": {"message": "No rows found"}}
            return {"data": rows, "error": None}

        if action == "insert":
            records = payload.get("data")
            if isinstance(records, dict):
                records = [records]
            if not isinstance(records, list) or not records:
                return {"data": None, "error": {"message": "Insert data is empty"}}
            inserted: list[dict[str, Any]] = []
            for raw in records:
                record = {
                    str(k): normalise_value(str(k), v)
                    for k, v in dict(raw).items()
                    if is_safe_identifier(str(k))
                }
                if not record:
                    return {"data": None, "error": {"message": "No valid insert columns"}}
                columns = list(record.keys())
                placeholders = ", ".join(["?"] * len(columns))
                sql = f"INSERT INTO {table} ({', '.join(columns)}) VALUES ({placeholders})"
                cur = conn.execute(sql, [record[col] for col in columns])
                inserted.append({"id": cur.lastrowid, **dict(raw)})
            conn.commit()
            return {"data": inserted, "error": None}

        if action == "update":
            updates = payload.get("data") or {}
            if not isinstance(updates, dict) or not updates:
                return {"data": None, "error": {"message": "Update data is empty"}}
            set_parts = []
            params: list[Any] = []
            for key, value in updates.items():
                col = str(key)
                if not is_safe_identifier(col):
                    continue
                set_parts.append(f"{col} = ?")
                params.append(normalise_value(col, value))
            where_sql, where_params = build_where(payload.get("filters") or [])
            if not set_parts:
                return {"data": None, "error": {"message": "No valid update columns"}}
            if not where_sql:
                return {"data": None, "error": {"message": "Update requires filters"}}
            sql = "UPDATE " + table + " SET " + ", ".join(set_parts) + where_sql
            conn.execute(sql, params + where_params)
            conn.commit()
            return {"data": [], "error": None}

    return {"data": None, "error": {"message": f"Unsupported action: {action}"}}


class LocalHandler(SimpleHTTPRequestHandler):
    static_dir: Path = DEFAULT_STATIC_DIR
    db_path: Path = DEFAULT_DB_PATH
    writing_api_base: str = DEFAULT_WRITING_API_BASE
    p4_asr_base: str = DEFAULT_P4_ASR_BASE
    session_secret: bytes = b""
    timeout = 60
    protocol_version = "HTTP/1.0"

    def end_headers(self) -> None:
        for name, value in cors_headers_for_origin(self.headers.get("Origin")).items():
            self.send_header(name, value)
        path = urllib.parse.urlparse(self.path).path.lower()
        if path.endswith("/") or path.endswith((".html", ".js", ".css")):
            # 页面与脚本禁缓存：否则浏览器可能拿旧 HTML 引用旧 app.js，
            # 造成「改了代码但页面没变化」。API 路径不受影响。
            self.send_header("Cache-Control", "no-cache, no-store, must-revalidate")
            self.send_header("Pragma", "no-cache")
        super().end_headers()

    def do_OPTIONS(self) -> None:
        self.send_response(HTTPStatus.NO_CONTENT)
        self.end_headers()

    def do_PUT(self) -> None:
        """MVP task plan / time-profile updates (also accepted via POST)."""
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path.rstrip("/")
        if path == "/api/jianya/drafts":
            self.handle_jianya_draft_put()
            return
        if path == "/api/jianya/prefs":
            self.handle_jianya_prefs_put()
            return
        if path.startswith("/api/jianya/assignments/") and path.endswith("/reviews"):
            self.handle_jianya_review_put()
            return
        if path.startswith("/api/task/students/") and path.endswith("/plan-pause"):
            self.handle_task_plan_pause_put()
            return
        if path.startswith("/api/task/students/") and path.endswith("/gendu-assignment"):
            self.handle_task_gendu_assignment_put()
            return
        if path.startswith("/api/task/students/") and path.endswith("/plan"):
            self.handle_task_student_plan_put()
            return
        if path.startswith("/api/task/students/") and path.endswith("/time-profile"):
            self.handle_task_student_time_profile_put()
            return
        self.send_json({"data": None, "error": {"message": "Not Found"}}, status=404)

    def do_DELETE(self) -> None:
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path.rstrip("/")
        if path.startswith("/api/jianya/packs/"):
            self.handle_jianya_pack_delete()
            return
        if path.startswith("/api/jianya/assignments/"):
            self.handle_jianya_assignment_delete()
            return
        if path.startswith("/api/task/students/") and path.endswith("/plan-pause"):
            self.handle_task_plan_pause_delete()
            return
        if path.startswith("/api/task/students/") and path.endswith("/gendu-assignment"):
            self.handle_task_gendu_assignment_delete()
            return
        self.send_json({"data": None, "error": {"message": "Not Found"}}, status=404)

    def current_session(self, role: Optional[str] = None) -> Optional[dict[str, Any]]:
        """Read role-scoped session cookie.

        Student and teacher now use separate cookies so logging into one role
        no longer overwrites the other. Legacy ``ielts_session`` is still
        accepted as a fallback for the matching role.
        """
        if not self.session_secret:
            return None
        cookie_header = self.headers.get("Cookie", "")

        def _from_names(names: list[str], expect_role: str) -> Optional[dict[str, Any]]:
            for name in names:
                raw = read_cookie_header(cookie_header, name)
                if not raw:
                    continue
                session = parse_session_token(raw, self.session_secret)
                if session and session.get("role") == expect_role:
                    return session
            return None

        if role in ("student", "teacher"):
            return _from_names(
                [cookie_name_for_role(role), SESSION_COOKIE_NAME],
                role,
            )
        # Either role (prefer teacher so teacher console keeps working when both exist)
        return self.current_session("teacher") or self.current_session("student")

    def use_secure_cookies(self) -> bool:
        proto = (
            self.headers.get("X-Forwarded-Proto")
            or self.headers.get("x-forwarded-proto")
            or ""
        ).split(",")[0].strip().lower()
        return proto == "https"

    def session_cookie(
        self,
        token: str = "",
        *,
        clear: bool = False,
        role: Optional[str] = None,
        name: Optional[str] = None,
    ) -> str:
        return build_session_cookie(
            token,
            clear=clear,
            secure=self.use_secure_cookies(),
            role=role,
            name=name,
        )

    def clear_session_cookies(self, role: Optional[str] = None) -> list[str]:
        """Clear role cookie(s) plus legacy shared cookie."""
        secure = self.use_secure_cookies()
        out: list[str] = []
        if role in ("student", "teacher"):
            out.append(build_session_cookie("", clear=True, secure=secure, role=role))
        else:
            out.append(build_session_cookie("", clear=True, secure=secure, role="student"))
            out.append(build_session_cookie("", clear=True, secure=secure, role="teacher"))
        out.append(build_session_cookie("", clear=True, secure=secure, name=SESSION_COOKIE_NAME))
        return out

    def login_set_cookies(self, role: str, token: str) -> list[str]:
        """Set role cookie and drop legacy shared cookie (do not touch the other role)."""
        return [
            self.session_cookie(token, role=role),
            self.session_cookie(clear=True, name=SESSION_COOKIE_NAME),
        ]

    def read_json_body(self) -> dict[str, Any]:
        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length).decode("utf-8") if length > 0 else "{}"
        data = json.loads(raw or "{}")
        return data if isinstance(data, dict) else {}

    def send_json(
        self,
        data: dict[str, Any],
        status: int = 200,
        set_cookies: Optional[list[str]] = None,
    ) -> None:
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        for item in set_cookies or []:
            self.send_header("Set-Cookie", item)
        self.end_headers()
        self.wfile.write(body)
        try:
            self._trace_student_api(status, data)
        except Exception:
            pass

    def _trace_student_api(self, status: int, data: dict[str, Any]) -> None:
        """Record student API results for later diagnosis. Not the teacher timeline."""
        if getattr(self, "_debug_tracing", False):
            return
        try:
            path = urllib.parse.urlparse(self.path).path.rstrip("/")
        except Exception:
            return
        if not path.startswith("/api/") or path == "/api/debug/trace":
            return
        try:
            session = self.current_session("student")
        except Exception:
            return
        if not session or session.get("role") != "student":
            return
        err = ""
        if isinstance(data, dict):
            error = data.get("error")
            if isinstance(error, dict):
                err = str(error.get("message") or "")[:200]
        self._debug_student(
            str(session.get("id") or ""),
            "api",
            {"status": int(status), "error": err},
            page=path,
            target=str(getattr(self, "command", "") or ""),
        )

    def _debug_student(
        self,
        student_id: str,
        action: str,
        detail: Optional[dict[str, Any]] = None,
        *,
        page: str = "",
        target: str = "",
    ) -> None:
        if not student_id or getattr(self, "_debug_tracing", False):
            return
        queue = getattr(self, "_debug_queue", None)
        if queue is None:
            queue = []
            self._debug_queue = queue
        queue.append(
            {
                "student_id": student_id,
                "action": action,
                "page": page,
                "target": target,
                "detail": detail or {},
            }
        )

    def _flush_debug_queue(self) -> None:
        """Write queued diagnosis rows after the request connection is closed."""
        queue = getattr(self, "_debug_queue", None) or []
        self._debug_queue = []
        if not queue or getattr(self, "_debug_tracing", False):
            return
        grouped: dict[str, list[dict[str, Any]]] = {}
        for item in queue:
            grouped.setdefault(str(item.get("student_id") or ""), []).append(item)
        self._debug_tracing = True
        try:
            conn = sqlite3.connect(self.db_path, timeout=0.2)
            conn.row_factory = sqlite3.Row
            try:
                for student_id, events in grouped.items():
                    if not student_id:
                        continue
                    log_student_debug_events(
                        conn,
                        student_id=student_id,
                        source="server",
                        events=events,
                    )
            finally:
                conn.close()
        except Exception:
            pass
        finally:
            self._debug_tracing = False

    def handle_one_request(self) -> None:
        try:
            super().handle_one_request()
        finally:
            self._flush_debug_queue()

    def require_logged_in_session(self) -> Optional[dict[str, Any]]:
        session = self.current_session()
        if not session or session.get("role") not in ("student", "teacher"):
            self.send_json({"data": None, "error": {"message": "需要登录"}}, status=401)
            return None
        return session

    def require_active_viewer(self) -> Optional[dict[str, Any]]:
        session = self.require_logged_in_session()
        if not session:
            return None
        with closing(connect(self.db_path)) as conn:
            if session["role"] == "student":
                row = conn.execute(
                    "SELECT status FROM students WHERE student_id = ?",
                    (session["id"],),
                ).fetchone()
            else:
                row = conn.execute(
                    "SELECT status FROM teachers WHERE teacher_id = ?",
                    (session["id"],),
                ).fetchone()
        if not row or row["status"] != "active":
            self.send_json({"data": None, "error": {"message": "会话已失效"}}, status=401)
            return None
        return session

    def handle_luboke_courses(self) -> None:
        if not self.require_active_viewer():
            return
        catalog = public_catalog(load_catalog())
        self.send_json(
            {
                "data": {
                    "subjects": catalog["subjects"],
                    "oss_ready": oss_configured(),
                },
                "error": None,
            }
        )

    def handle_luboke_catalog_get(self) -> None:
        """教师端读取完整课表（含 oss_key），用于管理页回填表单。"""
        if not self.require_teacher_session():
            return
        self.send_json({"data": teacher_catalog(load_catalog()), "error": None})

    def handle_luboke_files(self) -> None:
        if not self.require_teacher_session():
            return
        if not oss_configured():
            self.send_json(
                {"data": None, "error": {"message": "录播课尚未配置，请先填写 config/oss.env"}},
                status=503,
            )
            return
        try:
            files = list_object_keys("courses/")
        except RuntimeError as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=502)
            return
        self.send_json({"data": {"files": files}, "error": None})

    def handle_luboke_catalog_save(self) -> None:
        if not self.require_teacher_session():
            return
        payload = self.read_json_body()
        if not isinstance(payload, dict):
            self.send_json({"data": None, "error": {"message": "课表格式不正确"}}, status=400)
            return
        try:
            catalog = save_catalog(payload)
        except ValueError as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=400)
            return
        self.send_json({"data": teacher_catalog(catalog), "error": None})

    def handle_luboke_play_url(self, course_id: str) -> None:
        session = self.require_active_viewer()
        if not session:
            return
        course = get_course(load_courses(), course_id)
        if not course:
            self.send_json({"data": None, "error": {"message": "没有这节课"}}, status=404)
            return
        if not oss_configured():
            self.send_json(
                {"data": None, "error": {"message": "录播课尚未配置，请先填写 config/oss.env"}},
                status=503,
            )
            return
        try:
            play_url = sign_get_url(course["oss_key"])
        except ValueError:
            self.send_json({"data": None, "error": {"message": "课程文件路径无效"}}, status=400)
            return
        self.send_json(
            {
                "data": {
                    "course_id": course["id"],
                    "title": course["title"],
                    "play_url": play_url,
                    "viewer": session.get("id") or "",
                },
                "error": None,
            }
        )

    def handle_public_config(self) -> None:
        settings = ai_settings()
        speaking = speaking_ai_settings()
        self.send_json(
            {
                "ai_configured": bool(settings["api_key"]),
                "ai_model": settings["model"],
                "speaking_omni_configured": bool(speaking.get("api_key")),
                "speaking_omni_model": speaking.get("model") or "",
                "speaking_score_path": "/api/speaking/omni-score",
                "p4_asr_base": "local-deepseek",
                "p4_asr_provider": "deepseek",
                "transcribe_path": "/api/p4/transcribe",
            }
        )

    def handle_speaking_omni_score(self) -> None:
        """口语打分：原音 + 打分包 prompt → 硅基流动 Qwen3-Omni。"""
        session = self.require_logged_in_session()
        if not session:
            return
        speaking = speaking_ai_settings()
        if not speaking.get("api_key"):
            self.send_json(
                {
                    "error": {
                        "message": "口语 Omni 未配置：请在 config/ai.env 设置 SPEAKING_AI_API_KEY"
                    }
                },
                status=503,
            )
            return
        try:
            from speaking_omni_score import score_speaking_with_omni
        except ImportError as exc:
            self.send_json(
                {"error": {"message": f"speaking_omni_score 不可用: {exc}"}},
                status=500,
            )
            return

        content_type = self.headers.get("Content-Type", "")
        length = int(self.headers.get("Content-Length", "0") or 0)
        if length <= 0:
            self.send_json({"error": {"message": "缺少上传内容"}}, status=400)
            return
        body = self.rfile.read(length)
        try:
            if "multipart/form-data" in content_type.lower():
                fields = parse_multipart_form_data(body, content_type)
                file_part = fields.get("file")
                if not file_part or file_part[0] is None:
                    raise ValueError("缺少 file 字段")
                audio_bytes = file_part[0]
                filename = str(file_part[1] or "recording.webm")
                meta_raw = ""
                meta_part = fields.get("meta") or fields.get("json")
                if meta_part and meta_part[0] is not None:
                    meta_raw = meta_part[0].decode("utf-8", errors="replace")
                meta = json.loads(meta_raw) if meta_raw.strip() else {}
            else:
                payload = json.loads(body.decode("utf-8", errors="replace"))
                meta = payload if isinstance(payload, dict) else {}
                raise ValueError("请使用 multipart 上传录音 file")
        except ValueError as exc:
            self.send_json({"error": {"message": str(exc)}}, status=400)
            return
        except Exception as exc:
            self.send_json(
                {"error": {"message": f"解析上传失败: {exc}"}},
                status=400,
            )
            return

        if not isinstance(meta, dict):
            meta = {}
        system = str(meta.get("system") or "").strip()
        user_text = str(meta.get("user") or meta.get("user_text") or "").strip()
        if not system or not user_text:
            self.send_json(
                {"error": {"message": "meta.system 与 meta.user 必填"}},
                status=400,
            )
            return
        mode = str(meta.get("mode") or "practice").strip() or "practice"
        segment_ranges = None
        raw_ranges = meta.get("segment_ranges")
        if isinstance(raw_ranges, list):
            segment_ranges = []
            for item in raw_ranges:
                if isinstance(item, (list, tuple)) and len(item) >= 2:
                    try:
                        segment_ranges.append((float(item[0]), float(item[1])))
                    except (TypeError, ValueError):
                        continue

        # 练习打分：原音自动落盘，便于事后复核（模考走独立 mock_recordings）
        saved_audio: Optional[dict[str, Any]] = None
        if mode != "mock":
            try:
                duration_hint = meta.get("duration_s")
                if duration_hint is None:
                    duration_hint = meta.get("duration_seconds")
                with closing(connect(self.db_path)) as conn:
                    ensure_practice_speaking_tables(conn)
                    saved_audio = save_practice_audio(
                        conn,
                        student_id=str(session.get("id") or ""),
                        audio_bytes=audio_bytes,
                        audio_dir=practice_audio_dir(self.db_path),
                        filename=filename,
                        part=str(meta.get("part") or "p1"),
                        question_text=str(
                            meta.get("question")
                            or meta.get("question_text")
                            or meta.get("topics")
                            or ""
                        ),
                        category_name=str(
                            meta.get("category") or meta.get("category_name") or ""
                        ),
                        duration_seconds=(
                            float(duration_hint)
                            if duration_hint is not None and str(duration_hint).strip() != ""
                            else None
                        ),
                        meta={
                            "mode": mode,
                            "role": session.get("role"),
                            "source": "omni-score",
                        },
                    )
            except Exception as save_exc:
                print(f"[practice-audio] save skipped: {save_exc}")

        try:
            result = score_speaking_with_omni(
                audio_bytes,
                filename=filename,
                system=system,
                user_text=user_text,
                mode=mode,
                segment_ranges=segment_ranges,
                max_tokens=int(meta.get("max_tokens") or 4500),
            )
            payload: dict[str, Any] = {
                "ok": True,
                "content": [{"type": "text", "text": result["text"]}],
                "text": result["text"],
                "model": result.get("model"),
                "listening_conditions": result.get("listening_conditions"),
                "duration_s": result.get("duration_s"),
                "audio_windows": result.get("audio_windows"),
                "choices": [
                    {
                        "message": {
                            "role": "assistant",
                            "content": result["text"],
                        }
                    }
                ],
            }
            if saved_audio:
                payload["audio_id"] = saved_audio.get("id")
                payload["audio_url"] = saved_audio.get("audio_url")
                payload["download_url"] = saved_audio.get("download_url")
                payload["download_filename"] = saved_audio.get("download_filename")
                payload["attempt_no"] = saved_audio.get("attempt_no")
                payload["retention_hours"] = saved_audio.get("retention_hours")
                payload["expires_at"] = saved_audio.get("expires_at")
                payload["retention_hint"] = saved_audio.get("retention_hint") or RETENTION_HINT
                payload["audio_saved"] = True
            self.send_json(payload)
        except Exception as exc:
            self.send_json(
                {"error": {"message": f"口语 Omni 评分失败: {exc}"}},
                status=500,
            )

    def handle_ai_messages(self) -> None:
        session = self.require_logged_in_session()
        if not session:
            return
        settings = ai_settings()
        if not settings["api_key"]:
            self.send_json(
                {"error": {"message": "AI 未配置，请在 config/ai.env 设置 AI_API_KEY"}},
                status=503,
            )
            return
        payload = self.read_json_body()
        messages = payload.get("messages")
        if not isinstance(messages, list) or not messages:
            self.send_json(
                {"error": {"message": "messages 必须是非空数组"}},
                status=400,
            )
            return
        upstream_body: dict[str, Any] = {
            "model": settings["model"],
            "max_tokens": int(payload.get("max_tokens") or 4000),
            "messages": messages,
            "temperature": float(payload.get("temperature", 0.3)),
        }
        if payload.get("system"):
            upstream_body["system"] = payload["system"]
        body_bytes = json.dumps(upstream_body, ensure_ascii=False).encode("utf-8")
        target = settings["base_url"].rstrip("/") + "/anthropic/v1/messages"
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json",
            "x-api-key": settings["api_key"],
            "anthropic-version": "2023-06-01",
        }
        try:
            req = urllib.request.Request(
                target, data=body_bytes, headers=headers, method="POST"
            )
            with urllib.request.urlopen(req, timeout=300) as resp:
                raw = resp.read()
                status = getattr(resp, "status", 200)
                content_type = resp.headers.get(
                    "Content-Type", "application/json; charset=utf-8"
                )
            self.send_response(status)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)
        except urllib.error.HTTPError as exc:
            raw = exc.read()
            self.send_response(exc.code)
            self.send_header(
                "Content-Type",
                exc.headers.get("Content-Type", "application/json; charset=utf-8"),
            )
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)
        except Exception as exc:
            self.send_json(
                {"error": {"message": f"AI 服务不可用：{exc}"}},
                status=502,
            )

    def handle_auth_me(self) -> None:
        parsed = urllib.parse.urlparse(self.path)
        qs = urllib.parse.parse_qs(parsed.query or "")
        want_role = str((qs.get("role") or [""])[0] or "").strip().lower()
        if want_role in ("student", "teacher"):
            session = self.current_session(want_role)
        else:
            session = self.current_session()
        if not session:
            self.send_json({"data": None, "error": {"message": "未登录"}}, status=401)
            return
        with closing(connect(self.db_path)) as conn:
            if session["role"] == "student":
                row = conn.execute(
                    "SELECT * FROM students WHERE student_id = ?",
                    (session["id"],),
                ).fetchone()
                if not row or row["status"] != "active":
                    self.send_json(
                        {"data": None, "error": {"message": "会话已失效"}},
                        status=401,
                        set_cookies=self.clear_session_cookies("student"),
                    )
                    return
                self.send_json(
                    {
                        "data": {
                            "role": "student",
                            "student": public_student(row_to_dict(row)),
                        },
                        "error": None,
                    }
                )
                return
            row = conn.execute(
                "SELECT * FROM teachers WHERE teacher_id = ?",
                (session["id"],),
            ).fetchone()
            if not row or row["status"] != "active":
                self.send_json(
                    {"data": None, "error": {"message": "会话已失效"}},
                    status=401,
                    set_cookies=self.clear_session_cookies("teacher"),
                )
                return
            self.send_json(
                {
                    "data": {
                        "role": "teacher",
                        "teacher": public_teacher(row_to_dict(row)),
                    },
                    "error": None,
                }
            )

    def handle_student_lookup(self) -> None:
        """Public: confirm student name after typing student_id (no secrets)."""
        parsed = urllib.parse.urlparse(self.path)
        qs = urllib.parse.parse_qs(parsed.query or "")
        student_id = str((qs.get("student_id") or [""])[0] or "").strip()
        with closing(connect(self.db_path)) as conn:
            row, err = lookup_student_by_id(conn, student_id)
            if err:
                status = 400 if err == "请输入学号" else 404
                self.send_json({"data": None, "error": {"message": err}}, status=status)
                return
            self.send_json({"data": row, "error": None})

    def handle_student_login(self) -> None:
        payload = self.read_json_body()
        student_id = str(payload.get("student_id") or "").strip()
        password = str(payload.get("password") or "")
        if not student_id or not password:
            if student_id:
                self._debug_student(student_id, "auth.login_fail", {"error": "缺少密码"})
            self.send_json({"data": None, "error": {"message": "请输入学号和密码"}}, status=400)
            return
        with closing(connect(self.db_path)) as conn:
            raw = conn.execute(
                "SELECT * FROM students WHERE student_id = ?",
                (student_id,),
            ).fetchone()
            if not raw:
                self._debug_student(student_id, "auth.login_fail", {"error": "学号不存在"})
                self.send_json({"data": None, "error": {"message": "学号不存在"}}, status=401)
                return
            item = row_to_dict(raw)
            if item.get("status") != "active":
                self._debug_student(student_id, "auth.login_fail", {"error": "账号已被禁用"})
                self.send_json({"data": None, "error": {"message": "账号已被禁用"}}, status=403)
                return
            if not verify_password(password, item.get("password")):
                self._debug_student(student_id, "auth.login_fail", {"error": "密码错误"})
                self.send_json({"data": None, "error": {"message": "密码错误"}}, status=401)
                return
            # Re-run through authenticate to upgrade legacy hashes when needed.
            row = authenticate_row_password(
                conn,
                table="students",
                id_column="student_id",
                row_id=student_id,
                password=password,
            )
            if row:
                item = row_to_dict(row)
            token = issue_session_token(
                role="student",
                subject_id=student_id,
                secret=self.session_secret,
            )
            try:
                log_activity(
                    conn,
                    actor_role="student",
                    actor_id=student_id,
                    actor_name=str(item.get("name") or ""),
                    action="auth.login",
                    target_student_id=student_id,
                    summary="学生登录",
                    ip=self.client_ip(),
                )
            except Exception:
                pass
            self._debug_student(student_id, "auth.login", {})
            self.send_json(
                {"data": {"role": "student", "student": public_student(item)}, "error": None},
                set_cookies=self.login_set_cookies("student", token),
            )

    def handle_teacher_login(self) -> None:
        payload = self.read_json_body()
        teacher_id = str(payload.get("teacher_id") or "").strip()
        password = str(payload.get("password") or "")
        if not teacher_id or not password:
            self.send_json({"data": None, "error": {"message": "请输入账号和密码"}}, status=400)
            return
        with closing(connect(self.db_path)) as conn:
            row = authenticate_row_password(
                conn,
                table="teachers",
                id_column="teacher_id",
                row_id=teacher_id,
                password=password,
            )
            if not row:
                self.send_json({"data": None, "error": {"message": "账号或密码错误"}}, status=401)
                return
            item = row_to_dict(row)
            if item.get("status") != "active":
                self.send_json({"data": None, "error": {"message": "账号已被禁用"}}, status=403)
                return
            token = issue_session_token(
                role="teacher",
                subject_id=teacher_id,
                secret=self.session_secret,
            )
            try:
                log_activity(
                    conn,
                    actor_role="teacher",
                    actor_id=teacher_id,
                    actor_name=str(item.get("name") or ""),
                    action="auth.login",
                    summary="教师登录",
                    ip=self.client_ip(),
                )
            except Exception:
                pass
            self.send_json(
                {"data": {"role": "teacher", "teacher": public_teacher(item)}, "error": None},
                set_cookies=self.login_set_cookies("teacher", token),
            )

    def handle_logout(self) -> None:
        parsed = urllib.parse.urlparse(self.path)
        qs = urllib.parse.parse_qs(parsed.query or "")
        role = str((qs.get("role") or [""])[0] or "").strip().lower()
        if role not in ("student", "teacher"):
            role = None
        try:
            session = self.current_session(role) if role else self.current_session()
            if session:
                with closing(connect(self.db_path)) as conn:
                    log_activity(
                        conn,
                        actor_role=str(session.get("role") or role or "unknown"),
                        actor_id=str(session.get("id") or ""),
                        action="auth.logout",
                        target_student_id=(
                            str(session.get("id") or "")
                            if session.get("role") == "student"
                            else ""
                        ),
                        summary="退出登录",
                        ip=self.client_ip(),
                    )
        except Exception:
            pass
        self.send_json(
            {"data": {"ok": True}, "error": None},
            set_cookies=self.clear_session_cookies(role),
        )

    def client_ip(self) -> str:
        forwarded = (self.headers.get("X-Forwarded-For") or "").split(",")[0].strip()
        if forwarded:
            return forwarded[:64]
        return str(getattr(self, "client_address", ("", 0))[0] or "")[:64]

    def require_teacher_session(self) -> Optional[dict[str, Any]]:
        session = self.current_session("teacher")
        if not session or session.get("role") != "teacher":
            self.send_json({"data": None, "error": {"message": "需要教师登录"}}, status=401)
            return None
        return session

    def require_admin_session(self) -> Optional[dict[str, Any]]:
        session = self.require_teacher_session()
        if not session:
            return None
        if session.get("id") != "admin":
            self.send_json({"data": None, "error": {"message": "仅管理员可操作"}}, status=403)
            return None
        return session

    def handle_teacher_students_get(self) -> None:
        session = self.require_teacher_session()
        if not session:
            return
        with closing(connect(self.db_path)) as conn:
            self.send_json({"data": list_students(conn), "error": None})

    def handle_teacher_students_create(self) -> None:
        session = self.require_teacher_session()
        if not session:
            return
        payload = self.read_json_body()
        with closing(connect(self.db_path)) as conn:
            row, err, initial_password = create_student(
                conn,
                name=payload.get("name") or "",
                target_score=payload.get("target_score", payload.get("targetScore", 6.5)),
                student_id=payload.get("student_id"),
            )
            if err:
                self.send_json({"data": None, "error": {"message": err}}, status=400)
                return
            self.send_json(
                {"data": {**(row or {}), "password": initial_password}, "error": None}
            )

    def handle_teacher_students_batch(self) -> None:
        session = self.require_teacher_session()
        if not session:
            return
        payload = self.read_json_body()
        items = payload.get("students") or payload.get("items") or []
        if not isinstance(items, list):
            self.send_json({"data": None, "error": {"message": "students 必须是数组"}}, status=400)
            return
        with closing(connect(self.db_path)) as conn:
            result, err = create_students_batch(conn, items)
            if err:
                self.send_json({"data": None, "error": {"message": err}}, status=400)
                return
            self.send_json({"data": result, "error": None})

    def handle_teacher_students_reset_password(self) -> None:
        session = self.require_teacher_session()
        if not session:
            return
        payload = self.read_json_body()
        student_id = str(payload.get("student_id") or "").strip()
        with closing(connect(self.db_path)) as conn:
            student_name = ""
            row = conn.execute(
                "SELECT name FROM students WHERE student_id = ?",
                (student_id,),
            ).fetchone()
            if row:
                student_name = str(row["name"] or "")
            initial_password, err = reset_student_password(conn, student_id)
            if err:
                self.send_json({"data": None, "error": {"message": err}}, status=400)
                return
            try:
                teacher_id = str(session.get("id") or "")
                teacher_name = ""
                trow = conn.execute(
                    "SELECT name FROM teachers WHERE teacher_id = ?",
                    (teacher_id,),
                ).fetchone()
                if trow:
                    teacher_name = str(trow["name"] or "")
                log_activity(
                    conn,
                    actor_role="teacher",
                    actor_id=teacher_id,
                    actor_name=teacher_name,
                    action=PASSWORD_RESET_ACTION,
                    target_student_id=student_id,
                    summary=f"重置学生密码：{student_name or student_id}",
                    detail={
                        "student_id": student_id,
                        "student_name": student_name,
                        "teacher_id": teacher_id,
                        "teacher_name": teacher_name,
                    },
                    ip=self.client_ip(),
                )
            except Exception:
                pass
            self.send_json(
                {"data": {"ok": True, "password": initial_password}, "error": None}
            )

    def handle_teacher_students_duplicates_get(self) -> None:
        session = self.require_teacher_session()
        if not session:
            return
        with closing(connect(self.db_path)) as conn:
            self.send_json({"data": list_duplicate_name_groups(conn), "error": None})

    def handle_teacher_students_merge(self) -> None:
        session = self.require_teacher_session()
        if not session:
            return
        payload = self.read_json_body()
        keep_id = str(
            payload.get("keep_student_id")
            or payload.get("keepStudentId")
            or ""
        ).strip()
        raw_merge = (
            payload.get("merge_student_ids")
            or payload.get("mergeStudentIds")
            or []
        )
        if isinstance(raw_merge, str):
            merge_ids = [raw_merge]
        else:
            merge_ids = list(raw_merge or [])
        with closing(connect(self.db_path)) as conn:
            result, err = merge_students(
                conn,
                keep_student_id=keep_id,
                merge_student_ids=merge_ids,
            )
            if err:
                self.send_json({"data": None, "error": {"message": err}}, status=400)
                return
            try:
                teacher_id = str(session.get("id") or "")
                teacher_name = ""
                trow = conn.execute(
                    "SELECT name FROM teachers WHERE teacher_id = ?",
                    (teacher_id,),
                ).fetchone()
                if trow:
                    teacher_name = str(trow["name"] or "")
                log_activity(
                    conn,
                    actor_role="teacher",
                    actor_id=teacher_id,
                    actor_name=teacher_name,
                    action="student.merge",
                    target_student_id=keep_id,
                    summary=f"合并同名账号到 {keep_id}",
                    detail={
                        "keep_student_id": keep_id,
                        "merged_ids": (result or {}).get("merged_ids") or merge_ids,
                        "teacher_id": teacher_id,
                    },
                    ip=self.client_ip(),
                )
            except Exception:
                pass
            self.send_json({"data": result, "error": None})

    def handle_teacher_students_toggle_status(self) -> None:
        session = self.require_teacher_session()
        if not session:
            return
        payload = self.read_json_body()
        with closing(connect(self.db_path)) as conn:
            row, err = toggle_student_status(conn, payload.get("student_id") or "")
            if err:
                self.send_json({"data": None, "error": {"message": err}}, status=400)
                return
            self.send_json({"data": row, "error": None})

    def handle_teacher_students_update(self) -> None:
        session = self.require_teacher_session()
        if not session:
            return
        payload = self.read_json_body()
        with closing(connect(self.db_path)) as conn:
            row, err = update_student(
                conn,
                student_id=payload.get("student_id") or "",
                name=payload.get("name") or "",
                target_score=payload.get("target_score", payload.get("targetScore", 6.5)),
            )
            if err:
                self.send_json({"data": None, "error": {"message": err}}, status=400)
                return
            self.send_json({"data": row, "error": None})

    def handle_placement_guest_submit(self) -> None:
        """访客摸底交卷：无需登录。"""
        payload = self.read_json_body()
        try:
            with closing(connect(self.db_path)) as conn:
                row = insert_placement_guest(conn, payload if isinstance(payload, dict) else {})
            self.send_json({"data": row, "error": None})
        except ValueError as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=400)
        except Exception as exc:
            self.send_json(
                {"data": None, "error": {"message": f"保存失败：{exc}"}},
                status=500,
            )

    def handle_trial_create_code(self) -> None:
        """仅教师可生成试用激活码。"""
        if not self.require_teacher_session():
            return
        payload = self.read_json_body()
        try:
            with closing(connect(self.db_path)) as conn:
                row = create_trial_code(conn, payload if isinstance(payload, dict) else {})
            self.send_json({"data": row, "error": None})
        except ValueError as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=400)
        except Exception as exc:
            self.send_json(
                {"data": None, "error": {"message": f"生成失败：{exc}"}},
                status=500,
            )

    def handle_trial_claim(self) -> None:
        """客户首次激活或再次进入（微信为唯一身份）。"""
        payload = self.read_json_body()
        try:
            with closing(connect(self.db_path)) as conn:
                row = claim_trial_code(conn, payload if isinstance(payload, dict) else {})
            self.send_json({"data": row, "error": None})
        except ValueError as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=400)
        except Exception as exc:
            self.send_json(
                {"data": None, "error": {"message": f"激活失败：{exc}"}},
                status=500,
            )

    def handle_trial_login(self) -> None:
        """已激活客户用微信再次进入。"""
        payload = self.read_json_body()
        try:
            with closing(connect(self.db_path)) as conn:
                row = login_trial(conn, payload if isinstance(payload, dict) else {})
            self.send_json({"data": row, "error": None})
        except ValueError as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=400)
        except Exception as exc:
            self.send_json(
                {"data": None, "error": {"message": f"登录失败：{exc}"}},
                status=500,
            )

    def handle_trial_progress_post(self) -> None:
        """试用生保存模块进度。"""
        payload = self.read_json_body()
        try:
            with closing(connect(self.db_path)) as conn:
                row = save_trial_progress(conn, payload if isinstance(payload, dict) else {})
            self.send_json({"data": row, "error": None})
        except ValueError as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=400)
        except Exception as exc:
            self.send_json(
                {"data": None, "error": {"message": f"保存进度失败：{exc}"}},
                status=500,
            )

    def handle_trial_progress_get(self) -> None:
        """试用生读取模块进度。"""
        parsed = urllib.parse.urlparse(self.path)
        qs = urllib.parse.parse_qs(parsed.query or "")
        payload = {
            "code": (qs.get("code") or [""])[0],
            "guest_wx": (qs.get("guest_wx") or [""])[0],
            "module_type": (qs.get("module_type") or ["listening_basic"])[0],
        }
        try:
            with closing(connect(self.db_path)) as conn:
                row = get_trial_progress(conn, payload)
            self.send_json({"data": row, "error": None})
        except ValueError as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=400)
        except Exception as exc:
            self.send_json(
                {"data": None, "error": {"message": f"读取进度失败：{exc}"}},
                status=500,
            )

    def handle_teacher_trial_guests_get(self) -> None:
        """教师查看试用生与听力基础进度摘要。"""
        session = self.require_teacher_session()
        if not session:
            return
        parsed = urllib.parse.urlparse(self.path)
        qs = urllib.parse.parse_qs(parsed.query or "")
        try:
            limit = int((qs.get("limit") or ["200"])[0])
        except (TypeError, ValueError):
            limit = 200
        with closing(connect(self.db_path)) as conn:
            rows = list_trial_guests(conn, limit=limit)
        self.send_json({"data": rows, "error": None})

    def handle_placement_guest_transcribe(self) -> None:
        """访客口语识别：复用主站 DeepSeek ASR，不要求登录。"""
        self.path = "/api/p4/transcribe"
        self.handle_p4_api("POST")

    def handle_placement_guest_ai(self) -> None:
        """访客口语估分：与 /api/ai/messages 相同上游，不要求登录（仅摸底用）。"""
        settings = ai_settings()
        if not settings["api_key"]:
            self.send_json(
                {"error": {"message": "AI 未配置，请在 config/ai.env 设置 AI_API_KEY"}},
                status=503,
            )
            return
        payload = self.read_json_body()
        messages = payload.get("messages")
        if not isinstance(messages, list) or not messages:
            self.send_json(
                {"error": {"message": "messages 必须是非空数组"}},
                status=400,
            )
            return
        # 限制体量，降低滥用
        max_tokens = min(int(payload.get("max_tokens") or 800), 1200)
        upstream_body: dict[str, Any] = {
            "model": settings["model"],
            "max_tokens": max_tokens,
            "messages": messages,
            "temperature": float(payload.get("temperature", 0.3)),
        }
        if payload.get("system"):
            upstream_body["system"] = str(payload.get("system"))[:2000]
        body_bytes = json.dumps(upstream_body, ensure_ascii=False).encode("utf-8")
        target = settings["base_url"].rstrip("/") + "/anthropic/v1/messages"
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json",
            "x-api-key": settings["api_key"],
            "anthropic-version": "2023-06-01",
        }
        try:
            req = urllib.request.Request(
                target, data=body_bytes, headers=headers, method="POST"
            )
            with urllib.request.urlopen(req, timeout=180) as resp:
                raw = resp.read()
                status = getattr(resp, "status", 200)
                content_type = resp.headers.get(
                    "Content-Type", "application/json; charset=utf-8"
                )
            self.send_response(status)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)
        except urllib.error.HTTPError as exc:
            raw = exc.read()
            self.send_response(exc.code)
            self.send_header(
                "Content-Type",
                exc.headers.get("Content-Type", "application/json; charset=utf-8"),
            )
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)
        except Exception as exc:
            self.send_json(
                {"error": {"message": f"AI 服务不可用：{exc}"}},
                status=502,
            )

    def handle_teacher_placement_guests_get(self) -> None:
        session = self.require_teacher_session()
        if not session:
            return
        parsed = urllib.parse.urlparse(self.path)
        qs = urllib.parse.parse_qs(parsed.query or "")
        try:
            limit = int((qs.get("limit") or ["200"])[0])
        except (TypeError, ValueError):
            limit = 200
        with closing(connect(self.db_path)) as conn:
            rows = list_placement_guests(conn, limit=limit)
        self.send_json({"data": rows, "error": None})

    def handle_teacher_test_records_get(self) -> None:
        session = self.require_teacher_session()
        if not session:
            return
        parsed = urllib.parse.urlparse(self.path)
        qs = urllib.parse.parse_qs(parsed.query or "")
        try:
            limit = int((qs.get("limit") or ["1000"])[0])
        except ValueError:
            limit = 1000
        with closing(connect(self.db_path)) as conn:
            self.send_json({"data": list_teacher_test_records(conn, limit=limit), "error": None})

    def handle_teacher_overview(self) -> None:
        session = self.require_teacher_session()
        if not session:
            return
        with closing(connect(self.db_path)) as conn:
            self.send_json({"data": load_overview(conn), "error": None})

    def handle_teacher_student_detail(self) -> None:
        session = self.require_teacher_session()
        if not session:
            return
        parsed = urllib.parse.urlparse(self.path)
        qs = urllib.parse.parse_qs(parsed.query or "")
        student_id = (qs.get("student_id") or [None])[0]
        with closing(connect(self.db_path)) as conn:
            data, err = load_student_detail(conn, student_id or "")
            if err:
                self.send_json({"data": None, "error": {"message": err}}, status=404)
                return
            self.send_json({"data": data, "error": None})

    def handle_debug_trace_post(self) -> None:
        session = self.require_student_session()
        if not session:
            return
        payload = self.read_json_body()
        events = payload.get("events")
        if not isinstance(events, list) or not events:
            self.send_json({"data": None, "error": {"message": "events 不能为空"}}, status=400)
            return
        try:
            with closing(connect(self.db_path)) as conn:
                data = log_student_debug_events(
                    conn,
                    student_id=str(session.get("id") or ""),
                    events=events,
                    source="client",
                )
            self.send_json({"data": data, "error": None})
        except ValueError as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=400)

    def handle_activity_me_post(self) -> None:
        session = self.require_student_session()
        if not session:
            return
        payload = self.read_json_body()
        events = payload.get("events")
        if events is None and payload.get("action"):
            events = [payload]
        try:
            with closing(connect(self.db_path)) as conn:
                name = ""
                row = conn.execute(
                    "SELECT name FROM students WHERE student_id=?",
                    (session["id"],),
                ).fetchone()
                if row:
                    name = str(row["name"] or "")
                data = log_student_client_events(
                    conn,
                    student_id=session["id"],
                    student_name=name,
                    events=events if isinstance(events, list) else [],
                    ip=self.client_ip(),
                )
                self.send_json({"data": data, "error": None})
        except ValueError as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=400)

    def handle_teacher_student_activity(self) -> None:
        session = self.require_teacher_session()
        if not session:
            return
        parsed = urllib.parse.urlparse(self.path)
        qs = urllib.parse.parse_qs(parsed.query or "")
        student_id = str((qs.get("student_id") or [""])[0] or "").strip()
        if not student_id:
            self.send_json({"data": None, "error": {"message": "缺少 student_id"}}, status=400)
            return
        limit = int((qs.get("limit") or ["200"])[0] or 200)
        before_raw = (qs.get("before_id") or [None])[0]
        before_id = int(before_raw) if before_raw not in (None, "") else None
        action_prefix = str((qs.get("action_prefix") or [""])[0] or "")
        on_date = str((qs.get("date") or [""])[0] or "").strip()
        page = int((qs.get("page") or ["1"])[0] or 1)
        page_size = int((qs.get("page_size") or ["30"])[0] or 30)
        try:
            with closing(connect(self.db_path)) as conn:
                ensure_activity_tables(conn)
                payload = list_student_activity(
                    conn,
                    student_id,
                    limit=limit,
                    before_id=before_id,
                    action_prefix=action_prefix,
                    on_date=on_date,
                    page=page,
                    page_size=page_size,
                    paginate=True,
                )
                # Enrich older task events that lack module_type / subject in summary.
                for ev in payload.get("events") or []:
                    if not isinstance(ev, dict):
                        continue
                    detail = ev.get("detail") if isinstance(ev.get("detail"), dict) else {}
                    need = (not ev.get("module_type")) or (
                        str(ev.get("action") or "").startswith("task.")
                        and "·" not in str(ev.get("summary") or "")
                    )
                    if not need or ev.get("plan_item_id") is None:
                        continue
                    ctx = _activity_plan_context(conn, ev.get("plan_item_id"))
                    if not ctx["module_type"] and not ctx["module_name"]:
                        continue
                    if not ev.get("module_type"):
                        ev["module_type"] = ctx["module_type"]
                    if not ev.get("unit_id") and ctx["unit_id"]:
                        ev["unit_id"] = ctx["unit_id"]
                    detail = dict(detail)
                    if not detail.get("module_name") and ctx["module_name"]:
                        detail["module_name"] = ctx["module_name"]
                    if not detail.get("unit_title") and ctx["unit_title"]:
                        detail["unit_title"] = ctx["unit_title"]
                    ev["detail"] = detail
                    summary = str(ev.get("summary") or "")
                    subject = ctx["module_name"] or ctx["module_type"]
                    if subject and subject not in summary:
                        if summary.startswith("单元进度") or summary.startswith("任务学习"):
                            ev["summary"] = f"{subject} · {summary}"
                        elif not summary:
                            ev["summary"] = subject
                self.send_json(
                    {
                        "data": {
                            "student_id": student_id,
                            "retention_days": 90,
                            **payload,
                        },
                        "error": None,
                    }
                )
        except ValueError as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=400)
        except Exception as exc:
            self.send_json(
                {"data": None, "error": {"message": f"加载操作时间线失败：{exc}"}},
                status=500,
            )

    def handle_teacher_standards_get(self) -> None:
        session = self.require_teacher_session()
        if not session:
            return
        with closing(connect(self.db_path)) as conn:
            self.send_json({"data": list_teacher_standards(conn), "error": None})

    def handle_teacher_standards_update(self) -> None:
        session = self.require_teacher_session()
        if not session:
            return
        payload = self.read_json_body()
        module_type = payload.get("module_type") or payload.get("moduleType") or ""
        with closing(connect(self.db_path)) as conn:
            err = update_standard(conn, module_type, payload)
            if err:
                self.send_json({"data": None, "error": {"message": err}}, status=400)
                return
            self.send_json({"data": {"ok": True}, "error": None})

    def handle_teacher_teachers_get(self) -> None:
        session = self.require_admin_session()
        if not session:
            return
        with closing(connect(self.db_path)) as conn:
            self.send_json({"data": list_teachers(conn), "error": None})

    def handle_teacher_teachers_create(self) -> None:
        session = self.require_admin_session()
        if not session:
            return
        payload = self.read_json_body()
        with closing(connect(self.db_path)) as conn:
            row, err, initial_password = create_teacher(
                conn,
                teacher_id=payload.get("teacher_id") or payload.get("account") or "",
                name=payload.get("name") or "",
                position=payload.get("position") or "",
                subjects=payload.get("subjects") or "",
            )
            if err:
                self.send_json({"data": None, "error": {"message": err}}, status=400)
                return
            self.send_json(
                {
                    "data": {"teacher": row, "password": initial_password},
                    "error": None,
                }
            )

    def handle_teacher_teachers_reset_password(self) -> None:
        session = self.require_admin_session()
        if not session:
            return
        payload = self.read_json_body()
        with closing(connect(self.db_path)) as conn:
            initial_password, err = reset_teacher_password(conn, payload.get("teacher_id") or "")
            if err:
                self.send_json({"data": None, "error": {"message": err}}, status=400)
                return
            self.send_json(
                {"data": {"ok": True, "password": initial_password}, "error": None}
            )

    def handle_teacher_teachers_toggle_status(self) -> None:
        session = self.require_admin_session()
        if not session:
            return
        payload = self.read_json_body()
        with closing(connect(self.db_path)) as conn:
            row, err = toggle_teacher_status(conn, payload.get("teacher_id") or "")
            if err:
                self.send_json({"data": None, "error": {"message": err}}, status=400)
                return
            self.send_json({"data": row, "error": None})

    def handle_teacher_teachers_update(self) -> None:
        session = self.require_admin_session()
        if not session:
            return
        payload = self.read_json_body()
        with closing(connect(self.db_path)) as conn:
            row, err = update_teacher(
                conn,
                teacher_id=payload.get("teacher_id") or payload.get("account") or "",
                name=payload.get("name") or "",
                position=payload.get("position") or "",
                subjects=payload.get("subjects") or "",
            )
            if err:
                self.send_json({"data": None, "error": {"message": err}}, status=400)
                return
            self.send_json({"data": row, "error": None})


    def require_student_session(self) -> Optional[dict[str, Any]]:
        session = self.current_session("student")
        if not session or session.get("role") != "student":
            self.send_json({"data": None, "error": {"message": "需要学生登录"}}, status=401)
            return None
        return session

    def handle_jianya_me_submissions(self) -> None:
        session = self.require_student_session()
        if not session:
            return
        with closing(connect(self.db_path)) as conn:
            ensure_jianya_tables(conn)
            data = jianya_list_student_submissions(conn, str(session.get("id") or ""))
            self.send_json({"data": data, "error": None})

    def _jianya_last_subject_from_row(self, row: Optional[sqlite3.Row]) -> str:
        if not row:
            return JIANYA_DEFAULT_SUBJECT
        try:
            value = str(row["jianya_last_subject"] or "")
        except (KeyError, IndexError, TypeError):
            value = ""
        return value if value in JIANYA_PACK_SUBJECTS else JIANYA_DEFAULT_SUBJECT

    def handle_jianya_prefs_put(self) -> None:
        session = self.require_teacher_session()
        if not session:
            return
        payload = self.read_json_body()
        try:
            subject = jianya_normalize_pack_subject(
                str(payload.get("lastSubject") or payload.get("last_subject") or "")
            )
        except ValueError as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=400)
            return
        teacher_id = str(session.get("id") or "")
        with closing(connect(self.db_path)) as conn:
            conn.execute(
                """
                UPDATE teachers
                SET jianya_last_subject = ?, updated_at = strftime('%Y-%m-%dT%H:%M:%fZ','now')
                WHERE teacher_id = ?
                """,
                (subject, teacher_id),
            )
            conn.commit()
            row = conn.execute(
                "SELECT * FROM teachers WHERE teacher_id = ?",
                (teacher_id,),
            ).fetchone()
        self.send_json({"data": {"lastSubject": self._jianya_last_subject_from_row(row)}, "error": None})

    def handle_jianya_get(self) -> None:
        parsed = urllib.parse.urlparse(self.path)
        parts = [p for p in parsed.path.split("/") if p]
        qs = urllib.parse.parse_qs(parsed.query or "")
        rest = parts[2:] if len(parts) >= 2 else []
        student = self.current_session("student")
        teacher = self.current_session("teacher")
        if not student and not teacher:
            self.send_json({"data": None, "error": {"message": "需要登录"}}, status=401)
            return
        try:
            with closing(connect(self.db_path)) as conn:
                ensure_jianya_tables(conn)
                if rest == ["packs"]:
                    if not teacher:
                        self.send_json({"data": None, "error": {"message": "需要教师登录"}}, status=401)
                        return
                    self.send_json(
                        {
                            "data": jianya_list_all_packs(
                                conn, viewer_id=str(teacher.get("id") or "")
                            ),
                            "error": None,
                        }
                    )
                    return
                if rest == ["assignments"]:
                    if not teacher:
                        self.send_json({"data": None, "error": {"message": "需要教师登录"}}, status=401)
                        return
                    self.send_json(
                        {
                            "data": jianya_list_assignments(
                                conn, created_by=str(teacher.get("id") or "")
                            ),
                            "error": None,
                        }
                    )
                    return
                if rest == ["me", "assignments"]:
                    if not student:
                        self.send_json({"data": None, "error": {"message": "需要学生登录"}}, status=401)
                        return
                    self.send_json(
                        {
                            "data": jianya_list_student_assignments(
                                conn, str(student.get("id") or "")
                            ),
                            "error": None,
                        }
                    )
                    return
                if rest == ["me", "submissions"]:
                    self.handle_jianya_me_submissions()
                    return
                if len(rest) == 2 and rest[0] == "assignments":
                    assignment_id = rest[1]
                    row = jianya_get_assignment(conn, assignment_id)
                    if not row:
                        self.send_json(
                            {"data": None, "error": {"message": "作业不存在或已删除"}},
                            status=404,
                        )
                        return
                    student_id = str(student.get("id") or "") if student else ""
                    if student_id and jianya_is_recipient(conn, assignment_id, student_id):
                        self.send_json(
                            {
                                "data": jianya_get_assignment(
                                    conn, assignment_id, student_id=student_id
                                ),
                                "error": None,
                            }
                        )
                        return
                    if teacher and jianya_teacher_owns_assignment(row, str(teacher.get("id") or "")):
                        self.send_json({"data": row, "error": None})
                        return
                    self.send_json(
                        {"data": None, "error": {"message": "作业不存在或已删除"}},
                        status=404,
                    )
                    return
                if len(rest) == 3 and rest[0] == "assignments" and rest[2] == "submissions":
                    assignment_id = rest[1]
                    row = jianya_get_assignment(conn, assignment_id)
                    if not row:
                        self.send_json(
                            {"data": None, "error": {"message": "作业不存在或已删除"}},
                            status=404,
                        )
                        return
                    student_id = None
                    if student and jianya_is_recipient(conn, assignment_id, str(student.get("id") or "")):
                        student_id = str(student.get("id") or "")
                    elif teacher and jianya_teacher_owns_assignment(row, str(teacher.get("id") or "")):
                        asked = str((qs.get("student_id") or [""])[0] or "").strip()
                        student_id = asked or None
                    else:
                        self.send_json({"data": None, "error": {"message": "需要登录"}}, status=401)
                        return
                    self.send_json(
                        {
                            "data": jianya_list_submissions(
                                conn, assignment_id, student_id=student_id
                            ),
                            "error": None,
                        }
                    )
                    return
                if len(rest) == 3 and rest[0] == "assignments" and rest[2] == "roster":
                    if not teacher:
                        self.send_json({"data": None, "error": {"message": "需要教师登录"}}, status=401)
                        return
                    assignment_id = rest[1]
                    row = jianya_get_assignment(conn, assignment_id)
                    if not row or not jianya_teacher_owns_assignment(row, str(teacher.get("id") or "")):
                        self.send_json(
                            {"data": None, "error": {"message": "作业不存在或已删除"}},
                            status=404,
                        )
                        return
                    self.send_json({"data": jianya_get_roster(conn, assignment_id), "error": None})
                    return
                if rest == ["drafts"]:
                    if not student:
                        self.send_json({"data": None, "error": {"message": "需要学生登录"}}, status=401)
                        return
                    assignment_id = str((qs.get("assignment_id") or [""])[0] or "").strip()
                    subject = str((qs.get("subject") or [""])[0] or "").strip()
                    try:
                        book_id = int((qs.get("book_id") or ["0"])[0])
                        s_id = int((qs.get("s_id") or ["0"])[0])
                    except ValueError:
                        self.send_json({"data": None, "error": {"message": "参数无效"}}, status=400)
                        return
                    self.send_json(
                        {
                            "data": jianya_get_draft(
                                conn,
                                assignment_id,
                                str(student.get("id") or ""),
                                book_id,
                                subject,
                                s_id,
                            ),
                            "error": None,
                        }
                    )
                    return
        except ValueError as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=400)
            return
        self.send_json({"data": None, "error": {"message": "Not Found"}}, status=404)

    def handle_jianya_post(self) -> None:
        parsed = urllib.parse.urlparse(self.path)
        parts = [p for p in parsed.path.split("/") if p]
        rest = parts[2:] if len(parts) >= 2 else []
        if rest == ["prefs"]:
            self.handle_jianya_prefs_put()
            return
        payload = self.read_json_body()
        try:
            with closing(connect(self.db_path)) as conn:
                ensure_jianya_tables(conn)
                if rest == ["packs"]:
                    session = self.require_teacher_session()
                    if not session:
                        return
                    data = jianya_create_pack(
                        conn,
                        title=str(payload.get("title") or ""),
                        subject=str(payload.get("subject") or ""),
                        parts=payload.get("parts") or [],
                        description=str(payload.get("description") or ""),
                        created_by=str(session.get("id") or ""),
                    )
                    self.send_json({"data": data, "error": None})
                    return
                if rest == ["assignments"]:
                    session = self.require_teacher_session()
                    if not session:
                        return
                    data = jianya_create_assignment(
                        conn,
                        title=str(payload.get("title") or ""),
                        subject=str(payload.get("subject") or ""),
                        parts=payload.get("parts") or [],
                        pack_id=payload.get("packId") or payload.get("pack_id"),
                        created_by=str(session.get("id") or ""),
                        student_ids=payload.get("studentIds") or payload.get("student_ids"),
                        due_at=payload.get("dueAt") or payload.get("due_at"),
                    )
                    self.send_json({"data": data, "error": None})
                    return
                if rest == ["assignments", "publish-packs"]:
                    session = self.require_teacher_session()
                    if not session:
                        return
                    pack_ids = payload.get("packIds") or payload.get("pack_ids") or []
                    if not isinstance(pack_ids, list):
                        self.send_json(
                            {"data": None, "error": {"message": "packIds 必须是数组"}},
                            status=400,
                        )
                        return
                    data = jianya_publish_from_packs(
                        conn,
                        [str(x) for x in pack_ids],
                        title_prefix=str(
                            payload.get("titlePrefix") or payload.get("title_prefix") or ""
                        ),
                        created_by=str(session.get("id") or ""),
                        student_ids=payload.get("studentIds") or payload.get("student_ids"),
                        due_at=payload.get("dueAt") or payload.get("due_at"),
                    )
                    self.send_json({"data": data, "error": None})
                    return
                if (
                    len(rest) == 3
                    and rest[0] == "assignments"
                    and rest[2] in ("recipients", "due")
                ):
                    session = self.require_teacher_session()
                    if not session:
                        return
                    assignment_id = rest[1]
                    row = jianya_get_assignment(conn, assignment_id)
                    if not row or not jianya_teacher_owns_assignment(
                        row, str(session.get("id") or "")
                    ):
                        self.send_json(
                            {"data": None, "error": {"message": "作业不存在或已删除"}},
                            status=404,
                        )
                        return
                    if rest[2] == "due":
                        data = jianya_update_assignment_due(
                            conn,
                            assignment_id,
                            payload.get("dueAt") or payload.get("due_at"),
                        )
                    else:
                        data = jianya_add_recipients(
                            conn,
                            assignment_id,
                            payload.get("studentIds") or payload.get("student_ids"),
                        )
                    self.send_json({"data": data, "error": None})
                    return
                if rest == ["submissions"]:
                    session = self.require_student_session()
                    if not session:
                        return
                    graded = payload.get("graded") if isinstance(payload.get("graded"), dict) else {}
                    correct = int(graded.get("correct") if graded else payload.get("correct") or 0)
                    total = int(graded.get("total") if graded else payload.get("total") or 0)
                    wrong = int(graded.get("wrong") if graded else payload.get("wrong") or 0)
                    blank = int(graded.get("blank") if graded else payload.get("blank") or 0)
                    pct = payload.get("pct")
                    if pct is None:
                        pct = round((correct / total) * 100) if total else 0
                    data = jianya_save_submission(
                        conn,
                        assignment_id=str(
                            payload.get("assignmentId") or payload.get("assignment_id") or ""
                        ),
                        student_id=str(session.get("id") or ""),
                        book_id=int(payload.get("bookId") or payload.get("book_id") or 0),
                        subject=str(payload.get("subject") or ""),
                        s_id=int(payload.get("sId") or payload.get("s_id") or 0),
                        answers=payload.get("answers") or {},
                        correct=correct,
                        total=total,
                        wrong=wrong,
                        blank=blank,
                        pct=int(pct),
                        correction=payload.get("correction"),
                    )
                    self.send_json({"data": data, "error": None})
                    return
        except ValueError as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=400)
            return
        self.send_json({"data": None, "error": {"message": "Not Found"}}, status=404)

    def handle_jianya_draft_put(self) -> None:
        session = self.require_student_session()
        if not session:
            return
        payload = self.read_json_body()
        try:
            with closing(connect(self.db_path)) as conn:
                ensure_jianya_tables(conn)
                data = jianya_save_draft(
                    conn,
                    assignment_id=str(
                        payload.get("assignmentId") or payload.get("assignment_id") or ""
                    ),
                    student_id=str(session.get("id") or ""),
                    book_id=int(payload.get("bookId") or payload.get("book_id") or 0),
                    subject=str(payload.get("subject") or ""),
                    s_id=int(payload.get("sId") or payload.get("s_id") or 0),
                    answers=payload.get("answers") or {},
                )
                self.send_json({"data": data, "error": None})
        except ValueError as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=400)

    def handle_jianya_review_put(self) -> None:
        session = self.require_teacher_session()
        if not session:
            return
        payload = self.read_json_body()
        parts = [p for p in urllib.parse.urlparse(self.path).path.split("/") if p]
        assignment_id = parts[3] if len(parts) >= 4 else ""
        try:
            with closing(connect(self.db_path)) as conn:
                ensure_jianya_tables(conn)
                row = jianya_get_assignment(conn, assignment_id)
                if not row or not jianya_teacher_owns_assignment(
                    row, str(session.get("id") or "")
                ):
                    self.send_json(
                        {"data": None, "error": {"message": "作业不存在或已删除"}},
                        status=404,
                    )
                    return
                data = jianya_save_review(
                    conn,
                    assignment_id=assignment_id,
                    student_id=str(payload.get("studentId") or payload.get("student_id") or ""),
                    comment=str(payload.get("comment") or ""),
                    created_by=str(session.get("id") or ""),
                )
                self.send_json({"data": data, "error": None})
        except ValueError as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=400)

    def handle_jianya_pack_delete(self) -> None:
        session = self.require_teacher_session()
        if not session:
            return
        parts = [p for p in urllib.parse.urlparse(self.path).path.split("/") if p]
        pack_id = parts[-1] if parts else ""
        try:
            with closing(connect(self.db_path)) as conn:
                ensure_jianya_tables(conn)
                jianya_delete_pack(conn, pack_id, actor_id=str(session.get("id") or ""))
                self.send_json({"data": {"ok": True}, "error": None})
        except ValueError as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=400)

    def handle_jianya_assignment_delete(self) -> None:
        session = self.require_teacher_session()
        if not session:
            return
        parts = [p for p in urllib.parse.urlparse(self.path).path.split("/") if p]
        assignment_id = parts[-1] if parts else ""
        try:
            with closing(connect(self.db_path)) as conn:
                ensure_jianya_tables(conn)
                jianya_delete_assignment(
                    conn, assignment_id, actor_id=str(session.get("id") or "")
                )
                self.send_json({"data": {"ok": True}, "error": None})
        except ValueError as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=400)

    def handle_student_progress(self) -> None:
        session = self.require_student_session()
        if not session:
            return
        with closing(connect(self.db_path)) as conn:
            self.send_json({"data": load_progress(conn, session["id"]), "error": None})

    # 口语模考 API
    def handle_mock_speaking_start(self) -> None:
        session = self.require_student_session()
        if not session:
            return
        payload = self.read_json_body()
        try:
            with closing(connect(self.db_path)) as conn:
                row = create_mock_exam(conn, session["id"], payload)
            self.send_json({"data": row, "error": None})
        except ValueError as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=400)

    def handle_mock_speaking_audio(self, exam_id: int) -> None:
        session = self.require_student_session()
        if not session:
            return
        length = int(self.headers.get("Content-Length") or 0)
        if length <= 0 or length > 50 * 1024 * 1024:
            self.send_json({"data": None, "error": {"message": "音频大小无效"}}, status=400)
            return
        audio_bytes = self.rfile.read(length)
        audio_dir = self.db_path.parent / "mock_recordings"
        try:
            with closing(connect(self.db_path)) as conn:
                rel = save_mock_audio(conn, exam_id, session["id"], audio_bytes, audio_dir)
            self.send_json({"data": {"audio_path": rel}, "error": None})
        except ValueError as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=400)

    def handle_mock_speaking_submit(self, exam_id: int) -> None:
        session = self.require_student_session()
        if not session:
            return
        payload = self.read_json_body()
        try:
            with closing(connect(self.db_path)) as conn:
                row = submit_mock_exam(conn, exam_id, session["id"], payload)
            self.send_json({"data": row, "error": None})
        except ValueError as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=400)

    def handle_student_mock_speaking_history(self) -> None:
        session = self.require_student_session()
        if not session:
            return
        with closing(connect(self.db_path)) as conn:
            rows = list_student_mock_exams(conn, session["id"])
            self.send_json({"data": rows, "error": None})

    def handle_teacher_mock_speaking_history(self, student_id: str) -> None:
        session = self.require_teacher_session()
        if not session:
            return
        with closing(connect(self.db_path)) as conn:
            rows = list_teacher_mock_exams(conn, student_id)
            self.send_json({"data": rows, "error": None})

    def handle_speaking_practice_audio_save(self) -> None:
        """练习打分兜底：文本 AI 路径也把原音落盘。"""
        session = self.require_logged_in_session()
        if not session:
            return
        content_type = self.headers.get("Content-Type", "")
        length = int(self.headers.get("Content-Length", "0") or 0)
        if length <= 0 or length > 30 * 1024 * 1024:
            self.send_json({"data": None, "error": {"message": "音频大小无效"}}, status=400)
            return
        body = self.rfile.read(length)
        try:
            if "multipart/form-data" not in content_type.lower():
                raise ValueError("请使用 multipart 上传录音 file")
            fields = parse_multipart_form_data(body, content_type)
            file_part = fields.get("file")
            if not file_part or file_part[0] is None:
                raise ValueError("缺少 file 字段")
            audio_bytes = file_part[0]
            filename = str(file_part[1] or "recording.webm")
            meta_raw = ""
            meta_part = fields.get("meta") or fields.get("json")
            if meta_part and meta_part[0] is not None:
                meta_raw = meta_part[0].decode("utf-8", errors="replace")
            meta = json.loads(meta_raw) if meta_raw.strip() else {}
            if not isinstance(meta, dict):
                meta = {}
            duration_hint = meta.get("duration_s")
            if duration_hint is None:
                duration_hint = meta.get("duration_seconds")
            with closing(connect(self.db_path)) as conn:
                ensure_practice_speaking_tables(conn)
                saved = save_practice_audio(
                    conn,
                    student_id=str(session.get("id") or ""),
                    audio_bytes=audio_bytes,
                    audio_dir=practice_audio_dir(self.db_path),
                    filename=filename,
                    part=str(meta.get("part") or "p1"),
                    question_text=str(
                        meta.get("question")
                        or meta.get("question_text")
                        or meta.get("topics")
                        or ""
                    ),
                    category_name=str(
                        meta.get("category") or meta.get("category_name") or ""
                    ),
                    duration_seconds=(
                        float(duration_hint)
                        if duration_hint is not None and str(duration_hint).strip() != ""
                        else None
                    ),
                    meta={
                        "mode": str(meta.get("mode") or "practice"),
                        "role": session.get("role"),
                        "source": "practice-audio",
                    },
                )
            self.send_json({"data": saved, "error": None})
        except ValueError as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=400)
        except Exception as exc:
            self.send_json(
                {"data": None, "error": {"message": f"保存练习录音失败: {exc}"}},
                status=500,
            )

    def handle_speaking_practice_audio_download(self, audio_id: int) -> None:
        session = self.require_logged_in_session()
        if not session:
            return
        qs = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query or "")
        force_download = str((qs.get("download") or [""])[0]).lower() in (
            "1",
            "true",
            "yes",
            "download",
        )
        with closing(connect(self.db_path)) as conn:
            ensure_practice_speaking_tables(conn)
            row = get_practice_audio_row(
                conn,
                audio_id,
                student_id=str(session.get("id") or ""),
                allow_teacher=(session.get("role") == "teacher"),
            )
        if not row:
            self.send_json({"data": None, "error": {"message": "录音不存在或无权访问"}}, status=404)
            return
        if is_practice_audio_expired(row.get("created_at") or ""):
            self.send_json(
                {
                    "data": None,
                    "error": {
                        "message": f"录音已过期（仅保留 {int(DEFAULT_RETENTION_HOURS)} 小时），请以后练习后尽快下载"
                    },
                },
                status=410,
            )
            return
        path = resolve_practice_audio_file(self.db_path, row.get("audio_path") or "")
        if not path:
            self.send_json({"data": None, "error": {"message": "音频文件不存在"}}, status=404)
            return
        public = practice_recording_public(row)
        download_name = public.get("download_filename") or build_download_filename(
            question_text=str(row.get("question_text") or ""),
            attempt_no=int(public.get("attempt_no") or 1),
            ext=path.suffix or ".webm",
        )
        ctype = mimetypes.guess_type(str(path))[0] or "audio/webm"
        # ASCII fallback + RFC5987，保证中文题干文件名可下载
        ascii_name = f"practice_{audio_id}_attempt{int(public.get('attempt_no') or 1)}{path.suffix or '.webm'}"
        quoted = urllib.parse.quote(download_name)
        disposition = (
            f'attachment; filename="{ascii_name}"; filename*=UTF-8\'\'{quoted}'
            if force_download
            else f'inline; filename="{ascii_name}"; filename*=UTF-8\'\'{quoted}'
        )
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Disposition", disposition)
        self.send_header("Content-Length", str(path.stat().st_size))
        self.send_header("X-Practice-Audio-Expires-At", str(public.get("expires_at") or ""))
        self.send_header("X-Practice-Audio-Retention-Hours", str(int(DEFAULT_RETENTION_HOURS)))
        self.end_headers()
        with open(path, "rb") as f:
            shutil.copyfileobj(f, self.wfile)

    def handle_speaking_practice_audio_meta(self, audio_id: int) -> None:
        session = self.require_logged_in_session()
        if not session:
            return
        with closing(connect(self.db_path)) as conn:
            ensure_practice_speaking_tables(conn)
            row = get_practice_audio_row(
                conn,
                audio_id,
                student_id=str(session.get("id") or ""),
                allow_teacher=(session.get("role") == "teacher"),
            )
            if not row:
                self.send_json(
                    {"data": None, "error": {"message": "录音不存在或无权访问"}},
                    status=404,
                )
                return
            self.send_json({"data": practice_recording_public(row), "error": None})

    def handle_speaking_practice_audio_report(self, audio_id: int) -> None:
        session = self.require_logged_in_session()
        if not session:
            return
        payload = self.read_json_body() or {}
        report = payload.get("report")
        if report is not None and not isinstance(report, dict):
            self.send_json({"data": None, "error": {"message": "report 必须是对象"}}, status=400)
            return
        meta_patch = payload.get("meta") if isinstance(payload.get("meta"), dict) else {}
        if payload.get("overall") is not None:
            meta_patch = dict(meta_patch)
            meta_patch["overall"] = payload.get("overall")
        if payload.get("transcript"):
            meta_patch = dict(meta_patch)
            meta_patch["transcript"] = str(payload.get("transcript") or "")[:4000]
        try:
            with closing(connect(self.db_path)) as conn:
                ensure_practice_speaking_tables(conn)
                saved = update_practice_report(
                    conn,
                    audio_id=audio_id,
                    student_id=str(session.get("id") or ""),
                    report=report if isinstance(report, dict) else None,
                    meta_patch=meta_patch,
                    allow_teacher=(session.get("role") == "teacher"),
                )
            self.send_json({"data": saved, "error": None})
        except ValueError as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=404)
        except Exception as exc:
            self.send_json(
                {"data": None, "error": {"message": f"保存评测报告失败: {exc}"}},
                status=500,
            )

    def handle_speaking_practice_history(self) -> None:
        session = self.require_logged_in_session()
        if not session:
            return
        limit = 30
        try:
            qs = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query or "")
            if qs.get("limit"):
                limit = int(qs["limit"][0])
        except (TypeError, ValueError, IndexError):
            limit = 30
        with closing(connect(self.db_path)) as conn:
            ensure_practice_speaking_tables(conn)
            rows = list_student_practice_recordings(
                conn, str(session.get("id") or ""), limit=limit
            )
            self.send_json({"data": {"items": rows}, "error": None})

    def handle_mock_speaking_audio_download(self, exam_id: int, teacher_mode: bool = False) -> None:
        if teacher_mode:
            session = self.require_teacher_session()
        else:
            session = self.require_student_session()
        if not session:
            return
        with closing(connect(self.db_path)) as conn:
            row = conn.execute(
                "SELECT audio_path FROM mock_speaking_exams WHERE id = ?",
                (exam_id,),
            ).fetchone()
            if not row:
                self.send_json({"data": None, "error": {"message": "记录不存在"}}, status=404)
                return
            rel = row["audio_path"] if hasattr(row, "keys") else row[0]
            if not rel:
                self.send_json({"data": None, "error": {"message": "音频未上传"}}, status=404)
                return
            audio_dir = self.db_path.parent / "mock_recordings"
            path = audio_dir / rel
            if not path.exists() or not path.is_file():
                self.send_json({"data": None, "error": {"message": "音频文件不存在"}}, status=404)
                return
            self.send_response(200)
            self.send_header("Content-Type", "audio/webm")
            self.send_header("Content-Disposition", f'attachment; filename="mock_speaking_{exam_id}.webm"')
            self.send_header("Content-Length", str(path.stat().st_size))
            self.end_headers()
            with open(path, "rb") as f:
                shutil.copyfileobj(f, self.wfile)

    def handle_student_test_records_get(self) -> None:
        session = self.require_student_session()
        if not session:
            return
        with closing(connect(self.db_path)) as conn:
            self.send_json({"data": load_test_records(conn, session["id"]), "error": None})

    def handle_student_speaking_best_scores_get(self) -> None:
        session = self.require_student_session()
        if not session:
            return
        with closing(connect(self.db_path)) as conn:
            scores = load_speaking_best_scores(conn, session["id"])
            self.send_json({"data": {"scores": scores}, "error": None})

    def handle_student_speaking_best_scores_post(self) -> None:
        session = self.require_student_session()
        if not session:
            return
        payload = self.read_json_body()
        question = payload.get("question") or payload.get("q") or payload.get("question_text") or ""
        score = payload.get("score")
        if score is None:
            score = payload.get("overall") or payload.get("best_score")
        part = payload.get("part") or "p1"
        try:
            with closing(connect(self.db_path)) as conn:
                row = upsert_speaking_best_score(
                    conn,
                    session["id"],
                    str(question),
                    float(score),
                    part=str(part or "p1"),
                )
            self.send_json({"data": row, "error": None})
        except (TypeError, ValueError) as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=400)

    def handle_student_standards(self) -> None:
        session = self.require_student_session()
        if not session:
            return
        with closing(connect(self.db_path)) as conn:
            self.send_json({"data": load_standards(conn), "error": None})

    def handle_student_wrong_words_get(self) -> None:
        session = self.require_student_session()
        if not session:
            return
        parsed = urllib.parse.urlparse(self.path)
        qs = urllib.parse.parse_qs(parsed.query or "")
        module_type = (qs.get("module_type") or [None])[0]
        unmastered = (qs.get("unmastered") or ["0"])[0] in ("1", "true", "yes")
        source_unit_id = str((qs.get("unit_id") or qs.get("source_unit_id") or [""])[0] or "").strip()
        with closing(connect(self.db_path)) as conn:
            ensure_wrong_source_unit_columns(conn)
            rows = load_wrong_words(
                conn,
                session["id"],
                module_type=module_type,
                unmastered_only=unmastered,
                source_unit_id=source_unit_id or None,
            )
            self.send_json({"data": rows, "error": None})

    def handle_student_word_mastery_get(self) -> None:
        session = self.require_student_session()
        if not session:
            return
        with closing(connect(self.db_path)) as conn:
            rows = load_word_mastery(conn, session["id"])
            for item in rows:
                item["last_tested"] = item.get("last_practiced_at")
            self.send_json({"data": rows, "error": None})

    def handle_student_change_password(self) -> None:
        session = self.require_student_session()
        if not session:
            return
        payload = self.read_json_body()
        password = payload.get("password") or payload.get("new_password") or ""
        with closing(connect(self.db_path)) as conn:
            err = student_change_password(conn, session["id"], password)
            if err:
                self.send_json({"data": None, "error": {"message": err}}, status=400)
                return
            row = conn.execute(
                "SELECT * FROM students WHERE student_id = ?",
                (session["id"],),
            ).fetchone()
            self.send_json(
                {
                    "data": {"student": public_student(row_to_dict(row)) if row else None},
                    "error": None,
                }
            )

    def handle_student_study_sessions_post(self) -> None:
        session = self.require_student_session()
        if not session:
            return
        payload = self.read_json_body()
        with closing(connect(self.db_path)) as conn:
            row = insert_study_session(conn, session["id"], payload)
            self.send_json({"data": row, "error": None})

    def handle_student_test_records_post(self) -> None:
        session = self.require_student_session()
        if not session:
            return
        payload = self.read_json_body()
        with closing(connect(self.db_path)) as conn:
            row = insert_test_record(conn, session["id"], payload)
            self.send_json({"data": row, "error": None})

    def handle_student_wrong_items_get(self) -> None:
        session = self.require_student_session()
        if not session:
            return
        parsed = urllib.parse.urlparse(self.path)
        qs = urllib.parse.parse_qs(parsed.query or "")
        module_type = str((qs.get("module_type") or [""])[0] or "").strip()
        unmastered = (qs.get("unmastered") or ["1"])[0] in ("1", "true", "yes")
        source_unit_id = str((qs.get("unit_id") or qs.get("source_unit_id") or [""])[0] or "").strip()
        if not module_type:
            self.send_json({"data": None, "error": {"message": "缺少 module_type"}}, status=400)
            return
        with closing(connect(self.db_path)) as conn:
            ensure_wrong_source_unit_columns(conn)
            rows = load_wrong_book_items(
                conn,
                session["id"],
                module_type,
                unmastered_only=unmastered,
                source_unit_id=source_unit_id or None,
            )
            self.send_json({"data": rows, "error": None})

    def handle_student_wrong_items_apply(self) -> None:
        session = self.require_student_session()
        if not session:
            return
        payload = self.read_json_body()
        module_type = str(payload.get("module_type") or payload.get("moduleType") or "").strip()
        results = payload.get("results") or []
        source_unit_id = str(
            payload.get("unit_id") or payload.get("source_unit_id") or ""
        ).strip()
        if not module_type:
            self.send_json({"data": None, "error": {"message": "缺少 module_type"}}, status=400)
            return
        if not isinstance(results, list):
            self.send_json({"data": None, "error": {"message": "results 必须是数组"}}, status=400)
            return
        with closing(connect(self.db_path)) as conn:
            ensure_wrong_source_unit_columns(conn)
            summary = apply_wrong_item_results(
                conn,
                session["id"],
                module_type,
                results,
                source_unit_id=source_unit_id,
            )
            self.send_json({"data": summary, "error": None})

    def handle_student_wrong_words_apply(self) -> None:
        session = self.require_student_session()
        if not session:
            return
        payload = self.read_json_body()
        module_type = str(payload.get("module_type") or payload.get("moduleType") or "dictation")
        results = payload.get("results") or []
        source_unit_id = str(
            payload.get("unit_id") or payload.get("source_unit_id") or ""
        ).strip()
        if not isinstance(results, list):
            self.send_json({"data": None, "error": {"message": "results 必须是数组"}}, status=400)
            return
        with closing(connect(self.db_path)) as conn:
            ensure_wrong_source_unit_columns(conn)
            summary = apply_wrong_word_results(
                conn,
                session["id"],
                module_type,
                results,
                source_unit_id=source_unit_id,
            )
            self.send_json({"data": summary, "error": None})

    def handle_student_word_mastery_post(self) -> None:
        session = self.require_student_session()
        if not session:
            return
        payload = self.read_json_body()
        try:
            with closing(connect(self.db_path)) as conn:
                row = upsert_word_mastery(conn, session["id"], payload)
            self.send_json({"data": row, "error": None})
        except ValueError as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=400)

    # ── Task system (MVP) ──────────────────────────────────────────────

    def handle_task_class_overview(self) -> None:
        if not self.require_teacher_session():
            return
        parsed = urllib.parse.urlparse(self.path)
        qs = urllib.parse.parse_qs(parsed.query)
        task_date = (qs.get("date") or [None])[0]
        with closing(connect(self.db_path)) as conn:
            ensure_task_tables(conn)
            try:
                data = task_class_overview(conn, task_date=task_date or None)
            except ValueError as exc:
                self.send_json({"data": None, "error": {"message": str(exc)}}, status=400)
                return
            self.send_json({"data": data, "error": None})

    def handle_task_student_stage_tests(self) -> None:
        """教师端「待通过阶段测」展开明细。"""
        if not self.require_teacher_session():
            return
        parsed = urllib.parse.urlparse(self.path)
        parts = [p for p in parsed.path.split("/") if p]
        # ['api','task','students', sid, 'stage-tests']
        if len(parts) < 5 or not parts[3]:
            self.send_json(
                {"data": None, "error": {"message": "缺少 student_id"}}, status=400
            )
            return
        student_id = parts[3]
        with closing(connect(self.db_path)) as conn:
            ensure_task_tables(conn)
            data = task_stage_tests_pending(conn, student_id)
            self.send_json({"data": {"student_id": student_id, "tests": data}, "error": None})

    def handle_task_units_get(self) -> None:
        if not self.require_logged_in_session():
            return
        parsed = urllib.parse.urlparse(self.path)
        qs = urllib.parse.parse_qs(parsed.query or "")
        module_type = str((qs.get("module_type") or [""])[0] or "").strip() or None
        with closing(connect(self.db_path)) as conn:
            ensure_task_tables(conn)
            seed_mvp_units(conn)
            self.send_json({"data": task_list_units(conn, module_type), "error": None})

    def handle_task_me_today(self) -> None:
        session = self.require_student_session()
        if not session:
            return
        with closing(connect(self.db_path)) as conn:
            ensure_task_tables(conn)
            seed_mvp_units(conn)
            self.send_json({"data": task_get_today(conn, session["id"]), "error": None})

    def handle_v2_progress_me(self) -> None:
        session = self.require_student_session()
        if not session:
            return
        with closing(connect(self.db_path)) as conn:
            ensure_task_tables(conn)
            seed_mvp_units(conn)
            ensure_wrong_source_unit_columns(conn)
            self.send_json({"data": v2_build_route_facts(conn, session["id"]), "error": None})

    def handle_task_me_complete_study(self) -> None:
        session = self.require_student_session()
        if not session:
            return
        payload = self.read_json_body()
        plan_item_id = payload.get("plan_item_id")
        content_version = str(payload.get("content_version") or "1")
        if plan_item_id is None:
            self.send_json({"data": None, "error": {"message": "缺少 plan_item_id"}}, status=400)
            return
        scope_done = payload.get("scope_done")
        try:
            scope_done_i = None if scope_done in (None, "") else int(scope_done)
        except (TypeError, ValueError):
            self.send_json({"data": None, "error": {"message": "scope_done 无效"}}, status=400)
            return
        try:
            with closing(connect(self.db_path)) as conn:
                ensure_task_tables(conn)
                data = task_complete_study(
                    conn,
                    session["id"],
                    int(plan_item_id),
                    content_version,
                    scope_done=scope_done_i,
                )
                try:
                    ctx = _activity_plan_context(conn, plan_item_id)
                    subject = ctx["module_name"] or ctx["module_type"]
                    summary = (
                        f"{subject} · 任务学习打勾成功"
                        if subject
                        else "任务学习打勾成功"
                    )
                    if ctx["unit_title"]:
                        summary += f"（{ctx['unit_title']}）"
                    log_activity(
                        conn,
                        actor_role="student",
                        actor_id=session["id"],
                        action="task.complete_ok",
                        module_type=ctx["module_type"],
                        unit_id=ctx["unit_id"],
                        target_student_id=session["id"],
                        plan_item_id=int(plan_item_id),
                        summary=summary,
                        detail={
                            "content_version": content_version,
                            "module_name": ctx["module_name"],
                            "unit_title": ctx["unit_title"],
                        },
                        ip=self.client_ip(),
                    )
                except Exception:
                    pass
                self.send_json({"data": data, "error": None})
        except ValueError as exc:
            try:
                with closing(connect(self.db_path)) as conn:
                    ctx = _activity_plan_context(conn, plan_item_id)
                    subject = ctx["module_name"] or ctx["module_type"]
                    summary = (
                        f"{subject} · 任务学习打勾失败"
                        if subject
                        else "任务学习打勾失败"
                    )
                    log_activity(
                        conn,
                        actor_role="student",
                        actor_id=session["id"],
                        action="task.complete_fail",
                        module_type=ctx["module_type"],
                        unit_id=ctx["unit_id"],
                        target_student_id=session["id"],
                        plan_item_id=int(plan_item_id) if plan_item_id is not None else None,
                        summary=summary,
                        detail={
                            "error": str(exc),
                            "module_name": ctx["module_name"],
                            "unit_title": ctx["unit_title"],
                        },
                        ip=self.client_ip(),
                    )
            except Exception:
                pass
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=400)

    def handle_task_me_gendu_practice(self) -> None:
        session = self.require_student_session()
        if not session:
            return
        payload = self.read_json_body()
        plan_item_id = payload.get("plan_item_id")
        if plan_item_id is None:
            self.send_json({"data": None, "error": {"message": "缺少 plan_item_id"}}, status=400)
            return
        try:
            with closing(connect(self.db_path)) as conn:
                ensure_task_tables(conn)
                seed_mvp_units(conn)
                data = task_report_gendu_practice(
                    conn,
                    session["id"],
                    plan_item_id=int(plan_item_id),
                    score=payload.get("score"),
                )
                self.send_json({"data": data, "error": None})
        except ValueError as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=400)

    def handle_task_gendu_assignment_get(self) -> None:
        if not self.require_teacher_session():
            return
        parsed = urllib.parse.urlparse(self.path)
        parts = [p for p in parsed.path.split("/") if p]
        if len(parts) < 5:
            self.send_json({"data": None, "error": {"message": "缺少 student_id"}}, status=400)
            return
        student_id = parts[3]
        with closing(connect(self.db_path)) as conn:
            ensure_task_tables(conn)
            seed_mvp_units(conn)
            data = task_get_gendu_assignment(conn, student_id)
            self.send_json({"data": data, "error": None})

    def handle_task_gendu_assignment_put(self) -> None:
        if not self.require_teacher_session():
            return
        parsed = urllib.parse.urlparse(self.path)
        parts = [p for p in parsed.path.split("/") if p]
        if len(parts) < 5:
            self.send_json({"data": None, "error": {"message": "缺少 student_id"}}, status=400)
            return
        student_id = parts[3]
        payload = self.read_json_body()
        try:
            with closing(connect(self.db_path)) as conn:
                ensure_task_tables(conn)
                seed_mvp_units(conn)
                data = task_put_gendu_assignment(conn, student_id, payload)
                self.send_json({"data": data, "error": None})
        except ValueError as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=400)

    def handle_task_gendu_assignment_delete(self) -> None:
        if not self.require_teacher_session():
            return
        parsed = urllib.parse.urlparse(self.path)
        parts = [p for p in parsed.path.split("/") if p]
        if len(parts) < 5:
            self.send_json({"data": None, "error": {"message": "缺少 student_id"}}, status=400)
            return
        student_id = parts[3]
        with closing(connect(self.db_path)) as conn:
            ensure_task_tables(conn)
            data = task_clear_gendu_assignment(conn, student_id)
            self.send_json({"data": data, "error": None})

    def handle_task_me_scope_progress(self) -> None:
        session = self.require_student_session()
        if not session:
            return
        payload = self.read_json_body()
        plan_item_id = payload.get("plan_item_id")
        if plan_item_id is None:
            self.send_json({"data": None, "error": {"message": "缺少 plan_item_id"}}, status=400)
            return
        try:
            with closing(connect(self.db_path)) as conn:
                ensure_task_tables(conn)
                data = task_update_scope_progress(
                    conn,
                    session["id"],
                    int(plan_item_id),
                    scope_done=payload.get("scope_done"),
                    delta=payload.get("delta"),
                    scope_key=payload.get("scope_key"),
                )
                try:
                    ctx = _activity_plan_context(conn, plan_item_id)
                    subject = ctx["module_name"] or ctx["module_type"]
                    progress = (
                        f"单元进度 {data.get('scope_done')}/{data.get('scope_total')}"
                    )
                    summary = f"{subject} · {progress}" if subject else progress
                    if ctx["unit_title"]:
                        summary += f"（{ctx['unit_title']}）"
                    log_activity(
                        conn,
                        actor_role="student",
                        actor_id=session["id"],
                        action="task.scope_progress",
                        module_type=ctx["module_type"],
                        unit_id=ctx["unit_id"],
                        target_student_id=session["id"],
                        plan_item_id=int(plan_item_id),
                        summary=summary,
                        detail={
                            "scope_done": data.get("scope_done"),
                            "scope_total": data.get("scope_total"),
                            "delta": payload.get("delta"),
                            "module_name": ctx["module_name"],
                            "unit_title": ctx["unit_title"],
                        },
                        ip=self.client_ip(),
                    )
                except Exception:
                    pass
                self.send_json({"data": data, "error": None})
        except ValueError as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=400)

    def handle_p2_material_test(self) -> None:
        payload = self.read_json_body()
        session = self.current_session("student")
        if not session or session.get("role") != "student":
            if payload.get("practice"):
                session = self.require_logged_in_session()
                if not session:
                    return
            else:
                self.send_json({"data": None, "error": {"message": "需要学生登录后才能记录测试成绩"}}, status=401)
                return
        try:
            with closing(connect(self.db_path)) as conn:
                data = p2_material_handle_attempt(conn, str(session.get("id") or ""), payload)
            self.send_json({"data": data, "error": None})
        except ValueError as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=400)

    def handle_p2_apply_test(self) -> None:
        session = self.require_student_session()
        if not session:
            return
        payload = self.read_json_body()
        try:
            with closing(connect(self.db_path)) as conn:
                data = p2_apply_handle(conn, str(session["id"]), payload)
            self.send_json({"data": data, "error": None})
        except ValueError as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=400)
        except P2GraderUnavailable as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=503)

    def handle_complex_test(self) -> None:
        session = self.require_student_session()
        if not session:
            return
        payload = self.read_json_body()
        try:
            with closing(connect(self.db_path)) as conn:
                data = complex_test_handle(conn, str(session["id"]), payload)
            self.send_json({"data": data, "error": None})
        except ValueError as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=400)

    def handle_p1_test(self) -> None:
        session = self.require_student_session()
        if not session:
            return
        payload = self.read_json_body()
        try:
            with closing(connect(self.db_path)) as conn:
                data = p1_test_handle(conn, str(session["id"]), payload)
            self.send_json({"data": data, "error": None})
        except ValueError as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=400)
        except P2GraderUnavailable as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=503)

    def handle_v2_unit_test(self) -> None:
        session = self.require_student_session()
        if not session:
            return
        payload = self.read_json_body()
        try:
            with closing(connect(self.db_path)) as conn:
                data = v2_unit_test_handle(conn, str(session["id"]), payload)
            self.send_json({"data": data, "error": None})
        except ValueError as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=400)

    def handle_task_me_submit_test(self) -> None:
        session = self.require_student_session()
        if not session:
            return
        payload = self.read_json_body()
        plan_item_id = payload.get("plan_item_id")
        if plan_item_id is None:
            self.send_json({"data": None, "error": {"message": "缺少 plan_item_id"}}, status=400)
            return
        try:
            score = float(payload.get("score"))
        except (TypeError, ValueError):
            self.send_json({"data": None, "error": {"message": "score 无效"}}, status=400)
            return
        try:
            with closing(connect(self.db_path)) as conn:
                ensure_task_tables(conn)
                # 阈值由服务端按「学生目标分档 × 模块」决定，忽略请求体里的 threshold。
                # 否则学生改一下请求里的 threshold=0 就能让任意测试"通过"，
                # 达标线形同虚设（前端传值只作为查不到标准时的兜底）。
                item = conn.execute(
                    "SELECT module_type FROM plan_items WHERE id=? AND student_id=?",
                    (int(plan_item_id), session["id"]),
                ).fetchone()
                if not item:
                    self.send_json(
                        {"data": None, "error": {"message": "计划条目不存在"}}, status=404
                    )
                    return
                threshold = student_threshold_for_module(
                    conn, session["id"], str(item["module_type"] or "")
                )
                if threshold is None:
                    try:
                        threshold = float(payload.get("threshold") or 80)
                    except (TypeError, ValueError):
                        threshold = 80.0
                data = task_submit_stage_test(
                    conn,
                    session["id"],
                    int(plan_item_id),
                    score,
                    threshold=threshold,
                    details=payload.get("details"),
                    correct_count=_as_int(payload.get("correct_count")),
                    total_count=_as_int(payload.get("total_count")),
                    duration_seconds=_as_int(payload.get("duration_seconds")),
                )
                self.send_json({"data": data, "error": None})
        except ValueError as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=400)

    def _task_student_id_from_path(self, prefix: str) -> Optional[str]:
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path.rstrip("/")
        if not path.startswith(prefix):
            return None
        rest = path[len(prefix) :].lstrip("/")
        if not rest:
            return None
        return rest.split("/")[0]

    def handle_task_student_plan_get(self) -> None:
        if not self.require_teacher_session():
            return
        student_id = self._task_student_id_from_path("/api/task/students/")
        if not student_id or student_id.endswith("plan"):
            # path like /api/task/students/2025001/plan
            parsed = urllib.parse.urlparse(self.path)
            parts = [p for p in parsed.path.split("/") if p]
            # ['api','task','students', sid, 'plan']
            if len(parts) >= 5 and parts[3]:
                student_id = parts[3]
            else:
                self.send_json({"data": None, "error": {"message": "缺少 student_id"}}, status=400)
                return
        with closing(connect(self.db_path)) as conn:
            ensure_task_tables(conn)
            seed_mvp_units(conn)
            self.send_json({"data": task_get_plan(conn, student_id), "error": None})

    def handle_task_pack_preview_get(self) -> None:
        if not self.require_teacher_session():
            return
        parsed = urllib.parse.urlparse(self.path)
        parts = [p for p in parsed.path.split("/") if p]
        if len(parts) < 5:
            self.send_json({"data": None, "error": {"message": "缺少 student_id"}}, status=400)
            return
        student_id = parts[3]
        qs = urllib.parse.parse_qs(parsed.query)
        source = (qs.get("source") or ["live"])[0]
        if source not in ("live", "draft"):
            source = "live"
        with closing(connect(self.db_path)) as conn:
            ensure_task_tables(conn)
            seed_mvp_units(conn)
            data = task_preview_daily_pack(conn, student_id, source=source)
            self.send_json({"data": data, "error": None})

    def handle_task_pack_preview_post(self) -> None:
        if not self.require_teacher_session():
            return
        parsed = urllib.parse.urlparse(self.path)
        parts = [p for p in parsed.path.split("/") if p]
        if len(parts) < 5:
            self.send_json({"data": None, "error": {"message": "缺少 student_id"}}, status=400)
            return
        student_id = parts[3]
        payload = self.read_json_body()
        items = payload.get("items")
        if not isinstance(items, list):
            self.send_json({"data": None, "error": {"message": "items 必须是数组"}}, status=400)
            return
        try:
            raw_wd = payload.get("weekday_minutes")
            raw_we = payload.get("weekend_minutes")
            wd = None if raw_wd in (None, "") else int(raw_wd)
            we = None if raw_we in (None, "") else int(raw_we)
        except (TypeError, ValueError):
            self.send_json({"data": None, "error": {"message": "时长须为数字"}}, status=400)
            return
        pack_mode = payload.get("pack_mode")
        module_quotas = payload.get("module_quotas")
        if pack_mode is not None and pack_mode not in ("time_budget", "units_per_day"):
            self.send_json(
                {"data": None, "error": {"message": "pack_mode 无效"}},
                status=400,
            )
            return
        try:
            with closing(connect(self.db_path)) as conn:
                ensure_task_tables(conn)
                seed_mvp_units(conn)
                data = task_preview_daily_pack_items(
                    conn,
                    student_id,
                    items,
                    weekday_minutes=wd,
                    weekend_minutes=we,
                    pack_mode=pack_mode,
                    module_quotas=module_quotas if isinstance(module_quotas, list) else None,
                    effective_from=payload.get("effective_from"),
                )
                self.send_json({"data": data, "error": None})
        except ValueError as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=400)

    def handle_task_student_plan_put(self) -> None:
        if not self.require_teacher_session():
            return
        parsed = urllib.parse.urlparse(self.path)
        parts = [p for p in parsed.path.split("/") if p]
        if len(parts) < 5:
            self.send_json({"data": None, "error": {"message": "缺少 student_id"}}, status=400)
            return
        student_id = parts[3]
        payload = self.read_json_body()
        items = payload.get("items")
        if not isinstance(items, list):
            self.send_json({"data": None, "error": {"message": "items 必须是数组"}}, status=400)
            return
        try:
            with closing(connect(self.db_path)) as conn:
                ensure_task_tables(conn)
                seed_mvp_units(conn)
                data = task_put_plan_draft(
                    conn, student_id, items, effective_from=payload.get("effective_from")
                )
                session = self.current_session("teacher") or {}
                try:
                    log_activity(
                        conn,
                        actor_role="teacher",
                        actor_id=str(session.get("id") or ""),
                        action="plan.save",
                        target_student_id=student_id,
                        summary="保存任务计划草稿",
                        detail={
                            "item_count": len(items),
                            "effective_from": payload.get("effective_from"),
                        },
                        ip=self.client_ip(),
                    )
                except Exception:
                    pass
                self.send_json({"data": data, "error": None})
        except ValueError as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=409)

    def handle_task_student_time_profile_get(self) -> None:
        if not self.require_teacher_session():
            return
        parsed = urllib.parse.urlparse(self.path)
        parts = [p for p in parsed.path.split("/") if p]
        if len(parts) < 5:
            self.send_json({"data": None, "error": {"message": "缺少 student_id"}}, status=400)
            return
        student_id = parts[3]
        with closing(connect(self.db_path)) as conn:
            ensure_task_tables(conn)
            self.send_json({"data": task_get_time_profile(conn, student_id), "error": None})

    def handle_task_student_time_profile_put(self) -> None:
        if not self.require_teacher_session():
            return
        parsed = urllib.parse.urlparse(self.path)
        parts = [p for p in parsed.path.split("/") if p]
        if len(parts) < 5:
            self.send_json({"data": None, "error": {"message": "缺少 student_id"}}, status=400)
            return
        student_id = parts[3]
        payload = self.read_json_body()
        with closing(connect(self.db_path)) as conn:
            ensure_task_tables(conn)
            data = task_put_time_profile(conn, student_id, payload)
            self.send_json({"data": data, "error": None})

    def handle_task_clear_daily_schedule(self) -> None:
        if not self.require_teacher_session():
            return
        parsed = urllib.parse.urlparse(self.path)
        parts = [p for p in parsed.path.split("/") if p]
        if len(parts) < 5:
            self.send_json({"data": None, "error": {"message": "缺少 student_id"}}, status=400)
            return
        student_id = parts[3]
        with closing(connect(self.db_path)) as conn:
            ensure_task_tables(conn)
            data = task_clear_daily_schedule(conn, student_id)
            self.send_json({"data": data, "error": None})

    def handle_task_plan_pause_put(self) -> None:
        if not self.require_teacher_session():
            return
        parsed = urllib.parse.urlparse(self.path)
        parts = [p for p in parsed.path.split("/") if p]
        if len(parts) < 5:
            self.send_json({"data": None, "error": {"message": "缺少 student_id"}}, status=400)
            return
        student_id = parts[3]
        payload = self.read_json_body()
        try:
            with closing(connect(self.db_path)) as conn:
                ensure_task_tables(conn)
                seed_mvp_units(conn)
                data = task_put_plan_pause(conn, student_id, payload)
                self.send_json({"data": data, "error": None})
        except ValueError as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=400)

    def handle_task_plan_pause_delete(self) -> None:
        if not self.require_teacher_session():
            return
        parsed = urllib.parse.urlparse(self.path)
        parts = [p for p in parsed.path.split("/") if p]
        if len(parts) < 5:
            self.send_json({"data": None, "error": {"message": "缺少 student_id"}}, status=400)
            return
        student_id = parts[3]
        with closing(connect(self.db_path)) as conn:
            ensure_task_tables(conn)
            data = task_clear_plan_pause(conn, student_id)
            self.send_json({"data": data, "error": None})

    def handle_task_insert_stage_test(self) -> None:
        if not self.require_teacher_session():
            return
        parsed = urllib.parse.urlparse(self.path)
        parts = [p for p in parsed.path.split("/") if p]
        # api/task/students/:id/plan/insert-stage-test
        if len(parts) < 5:
            self.send_json({"data": None, "error": {"message": "缺少 student_id"}}, status=400)
            return
        student_id = parts[3]
        payload = self.read_json_body()
        unit_ids = payload.get("unit_ids") or []
        if not isinstance(unit_ids, list):
            self.send_json({"data": None, "error": {"message": "unit_ids 必须是数组"}}, status=400)
            return
        try:
            with closing(connect(self.db_path)) as conn:
                ensure_task_tables(conn)
                data = task_insert_stage_test(
                    conn,
                    student_id,
                    unit_ids=unit_ids,
                    after_sort_order=payload.get("after_sort_order"),
                    test_title=str(payload.get("test_title") or ""),
                )
                self.send_json({"data": data, "error": None})
        except ValueError as exc:
            self.send_json({"data": None, "error": {"message": str(exc)}}, status=400)

    def do_GET(self) -> None:
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path.startswith("/api/health"):
            settings = ai_settings()
            speaking = speaking_ai_settings()
            self.send_json(
                {
                    "ok": True,
                    "db": str(self.db_path),
                    "p4_asr_base": "local-deepseek",
                    "p4_asr_provider": "deepseek",
                    "ai_configured": bool(settings.get("api_key")),
                    "speaking_omni_configured": bool(speaking.get("api_key")),
                    "speaking_omni_model": speaking.get("model") or "",
                    "writing_api_base": self.writing_api_base,
                }
            )
            return
        if parsed.path.rstrip("/") == "/api/auth/me":
            self.handle_auth_me()
            return
        if parsed.path.rstrip("/") == "/api/speaking/practice-history":
            self.handle_speaking_practice_history()
            return
        if parsed.path.startswith("/api/speaking/practice-audio/"):
            parts = [p for p in parsed.path.split("/") if p]
            # /api/speaking/practice-audio/{id}
            # /api/speaking/practice-audio/{id}/meta
            if len(parts) == 4 and parts[3].isdigit():
                self.handle_speaking_practice_audio_download(int(parts[3]))
                return
            if len(parts) == 5 and parts[3].isdigit() and parts[4] == "meta":
                self.handle_speaking_practice_audio_meta(int(parts[3]))
                return
        if parsed.path.rstrip("/") == "/api/student/mock-speaking/history":
            self.handle_student_mock_speaking_history()
            return
        if parsed.path.startswith("/api/teacher/mock-speaking/"):
            parts = [p for p in parsed.path.split("/") if p]
            if len(parts) >= 4:
                if len(parts) == 6 and parts[4].isdigit() and parts[5] == "audio":
                    self.handle_mock_speaking_audio_download(int(parts[4]), teacher_mode=True)
                    return
                self.handle_teacher_mock_speaking_history(parts[3])
                return
        if parsed.path.startswith("/api/mock/speaking/"):
            parts = [p for p in parsed.path.split("/") if p]
            if len(parts) == 5 and parts[3].isdigit() and parts[4] == "audio":
                self.handle_mock_speaking_audio_download(int(parts[3]))
                return
        if parsed.path.rstrip("/") == "/api/student/progress":
            self.handle_student_progress()
            return
        if parsed.path.rstrip("/") == "/api/student/test-records":
            self.handle_student_test_records_get()
            return
        if parsed.path.rstrip("/") == "/api/student/speaking-best-scores":
            self.handle_student_speaking_best_scores_get()
            return
        if parsed.path.rstrip("/") == "/api/student/standards":
            self.handle_student_standards()
            return
        if parsed.path.rstrip("/") == "/api/student/wrong-words":
            self.handle_student_wrong_words_get()
            return
        if parsed.path.rstrip("/") == "/api/student/wrong-items":
            self.handle_student_wrong_items_get()
            return
        if parsed.path.rstrip("/") == "/api/student/word-mastery":
            self.handle_student_word_mastery_get()
            return
        if parsed.path.rstrip("/") == "/api/task/class-overview":
            self.handle_task_class_overview()
            return
        if parsed.path.rstrip("/") == "/api/task/units":
            self.handle_task_units_get()
            return
        if parsed.path.rstrip("/") == "/api/task/me/today":
            self.handle_task_me_today()
            return
        if parsed.path.rstrip("/") == "/api/v2/progress/me":
            self.handle_v2_progress_me()
            return
        if parsed.path.startswith("/api/task/students/") and parsed.path.rstrip("/").endswith(
            "/stage-tests"
        ):
            self.handle_task_student_stage_tests()
            return
        if parsed.path.startswith("/api/task/students/") and parsed.path.rstrip("/").endswith(
            "/gendu-assignment"
        ):
            self.handle_task_gendu_assignment_get()
            return
        if parsed.path.startswith("/api/task/students/") and parsed.path.rstrip("/").endswith(
            "/pack-preview"
        ):
            self.handle_task_pack_preview_get()
            return
        if parsed.path.startswith("/api/task/students/") and parsed.path.rstrip("/").endswith(
            "/plan"
        ):
            self.handle_task_student_plan_get()
            return
        if parsed.path.startswith("/api/task/students/") and parsed.path.rstrip("/").endswith(
            "/time-profile"
        ):
            self.handle_task_student_time_profile_get()
            return
        if parsed.path.rstrip("/") == "/api/teacher/students":
            self.handle_teacher_students_get()
            return
        if parsed.path.rstrip("/") == "/api/teacher/students/duplicates":
            self.handle_teacher_students_duplicates_get()
            return
        if parsed.path.rstrip("/") == "/api/auth/student/lookup":
            self.handle_student_lookup()
            return
        if parsed.path.rstrip("/") == "/api/teacher/test-records":
            self.handle_teacher_test_records_get()
            return
        if parsed.path.rstrip("/") == "/api/teacher/placement-guests":
            self.handle_teacher_placement_guests_get()
            return
        if parsed.path.rstrip("/") == "/api/teacher/trial-guests":
            self.handle_teacher_trial_guests_get()
            return
        if parsed.path.rstrip("/") == "/api/trial/progress":
            self.handle_trial_progress_get()
            return
        if parsed.path.rstrip("/") == "/api/teacher/overview":
            self.handle_teacher_overview()
            return
        if parsed.path.rstrip("/") == "/api/teacher/student-detail":
            self.handle_teacher_student_detail()
            return
        if parsed.path.rstrip("/") == "/api/teacher/student-activity":
            self.handle_teacher_student_activity()
            return
        if parsed.path.rstrip("/") == "/api/teacher/standards":
            self.handle_teacher_standards_get()
            return
        if parsed.path.rstrip("/") == "/api/teacher/teachers":
            self.handle_teacher_teachers_get()
            return
        if parsed.path.startswith("/api/jianya/"):
            self.handle_jianya_get()
            return
        if parsed.path.rstrip("/") == "/api/luboke/courses":
            self.handle_luboke_courses()
            return
        if parsed.path.rstrip("/") == "/api/luboke/catalog":
            self.handle_luboke_catalog_get()
            return
        if parsed.path.rstrip("/") == "/api/luboke/files":
            self.handle_luboke_files()
            return
        if parsed.path.startswith("/api/luboke/courses/") and parsed.path.rstrip("/").endswith(
            "/play-url"
        ):
            parts = [p for p in parsed.path.split("/") if p]
            course_id = parts[3] if len(parts) >= 5 else ""
            self.handle_luboke_play_url(urllib.parse.unquote(course_id))
            return
        if parsed.path.startswith("/api/config"):
            self.handle_public_config()
            return
        if parsed.path.startswith("/api/vocab"):
            self.handle_vocab_api_request("GET")
            return
        if parsed.path.startswith("/api/writing"):
            if not self.require_logged_in_session():
                return
            self.proxy_writing_api("GET")
            return
        if parsed.path.startswith("/api/p4"):
            if not self.require_logged_in_session():
                return
            self.handle_p4_api("GET")
            return
        if parsed.path == "/exam-data" or parsed.path.startswith("/exam-data/"):
            self.handle_jianya_exam_data(parsed)
            return
        if parsed.path == "/jianyazhenti" or parsed.path.startswith("/jianyazhenti/"):
            self.handle_jianya_spa(parsed)
            return

        # /tinglidanciceshi → /tinglidanciceshi/ ，避免相对脚本解析到站点根目录导致 DB 客户端 404
        path = parsed.path
        if path and not path.endswith("/"):
            candidate = (self.static_dir / Path(urllib.parse.unquote(path.lstrip("/")))).resolve()
            static_root = self.static_dir.resolve()
            try:
                candidate.relative_to(static_root)
                in_tree = True
            except ValueError:
                in_tree = False
            if in_tree and candidate.is_dir() and (candidate / "index.html").is_file():
                target = path + "/"
                if parsed.query:
                    target += "?" + parsed.query
                self.send_response(HTTPStatus.MOVED_PERMANENTLY)
                self.send_header("Location", target)
                self.end_headers()
                return

        super().do_GET()

    def handle_vocab_api_request(self, method: str) -> None:
        """Mount vocab FSRS API at /api/vocab/* (per-student SQLite)."""
        if handle_vocab_api is None:
            self.send_json(
                {"error": "vocab module not installed"},
                status=HTTPStatus.SERVICE_UNAVAILABLE,
            )
            return
        path = urllib.parse.urlparse(self.path).path
        is_teacher_route = "/teacher" in path or path.rstrip("/").endswith("/shelter")
        if is_teacher_route:
            session = self.require_logged_in_session()
            if not session:
                return
            student_id = str(session.get("id") or "teacher")
        else:
            session = self.require_student_session()
            if not session:
                return
            student_id = str(session.get("id") or "")
            if not student_id:
                self.send_json({"error": "missing student id"}, status=401)
                return
        handle_vocab_api(self, method, student_id)

    def do_POST(self) -> None:
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path.rstrip("/")
        if parsed.path.startswith("/api/vocab"):
            self.handle_vocab_api_request("POST")
            return
        if parsed.path.startswith("/api/writing"):
            if not self.require_logged_in_session():
                return
            self.proxy_writing_api("POST")
            return
        if parsed.path.startswith("/api/p4"):
            if not self.require_logged_in_session():
                return
            self.handle_p4_api("POST")
            return
        if path == "/api/ai/messages":
            self.handle_ai_messages()
            return
        if path == "/api/speaking/omni-score":
            self.handle_speaking_omni_score()
            return
        if path == "/api/speaking/practice-audio":
            self.handle_speaking_practice_audio_save()
            return
        if path.startswith("/api/speaking/practice-audio/"):
            parts = [p for p in path.split("/") if p]
            if len(parts) == 5 and parts[3].isdigit() and parts[4] == "report":
                self.handle_speaking_practice_audio_report(int(parts[3]))
                return
        if path == "/api/mock/speaking/start":
            self.handle_mock_speaking_start()
            return
        if path.startswith("/api/mock/speaking/"):
            parts = [p for p in path.split("/") if p]
            if len(parts) >= 4 and parts[3].isdigit():
                exam_id = int(parts[3])
                if len(parts) == 5 and parts[4] == "audio":
                    self.handle_mock_speaking_audio(exam_id)
                    return
                if len(parts) == 5 and parts[4] == "submit":
                    self.handle_mock_speaking_submit(exam_id)
                    return
        if path == "/api/placement/guest-submit":
            self.handle_placement_guest_submit()
            return
        if path == "/api/placement/guest-transcribe":
            self.handle_placement_guest_transcribe()
            return
        if path == "/api/placement/guest-ai":
            self.handle_placement_guest_ai()
            return
        if path == "/api/trial/create-code":
            self.handle_trial_create_code()
            return
        if path == "/api/trial/claim":
            self.handle_trial_claim()
            return
        if path == "/api/trial/login":
            self.handle_trial_login()
            return
        if path == "/api/trial/progress":
            self.handle_trial_progress_post()
            return
        if path == "/api/auth/student/login":
            self.handle_student_login()
            return
        if path == "/api/auth/teacher/login":
            self.handle_teacher_login()
            return
        if path == "/api/auth/logout":
            self.handle_logout()
            return
        if path == "/api/luboke/catalog":
            self.handle_luboke_catalog_save()
            return
        if path == "/api/student/change-password":
            self.handle_student_change_password()
            return
        if path == "/api/student/study-sessions":
            self.handle_student_study_sessions_post()
            return
        if path == "/api/activity/me":
            self.handle_activity_me_post()
            return
        if path == "/api/debug/trace":
            self.handle_debug_trace_post()
            return
        if path == "/api/student/test-records":
            self.handle_student_test_records_post()
            return
        if path == "/api/student/speaking-best-scores":
            self.handle_student_speaking_best_scores_post()
            return
        if path == "/api/student/wrong-words/apply":
            self.handle_student_wrong_words_apply()
            return
        if path == "/api/student/wrong-items/apply":
            self.handle_student_wrong_items_apply()
            return
        if path == "/api/student/word-mastery":
            self.handle_student_word_mastery_post()
            return
        if path == "/api/task/me/complete-study":
            self.handle_task_me_complete_study()
            return
        if path == "/api/task/me/gendu-practice":
            self.handle_task_me_gendu_practice()
            return
        if path == "/api/task/me/scope-progress":
            self.handle_task_me_scope_progress()
            return
        if path == "/api/v2/unit-test":
            self.handle_v2_unit_test()
            return
        if path == "/api/v2/p1/test":
            self.handle_p1_test()
            return
        if path == "/api/v2/complex/test":
            self.handle_complex_test()
            return
        if path == "/api/v2/p2-apply/test":
            self.handle_p2_apply_test()
            return
        if path == "/api/v2/p2-material/test":
            self.handle_p2_material_test()
            return
        if path == "/api/task/me/submit-test":
            self.handle_task_me_submit_test()
            return
        if path.startswith("/api/task/students/") and path.endswith("/plan/insert-stage-test"):
            self.handle_task_insert_stage_test()
            return
        if path.startswith("/api/task/students/") and path.endswith("/pack-preview"):
            self.handle_task_pack_preview_post()
            return
        if path.startswith("/api/task/students/") and path.endswith("/gendu-assignment/clear"):
            self.handle_task_gendu_assignment_delete()
            return
        if path.startswith("/api/task/students/") and path.endswith("/gendu-assignment"):
            self.handle_task_gendu_assignment_put()
            return
        if path.startswith("/api/task/students/") and path.endswith("/plan-pause"):
            self.handle_task_plan_pause_put()
            return
        if path.startswith("/api/task/students/") and path.endswith("/plan-pause/clear"):
            self.handle_task_plan_pause_delete()
            return
        if path.startswith("/api/task/students/") and path.endswith("/clear-daily-schedule"):
            self.handle_task_clear_daily_schedule()
            return
        if path.startswith("/api/task/students/") and path.endswith("/plan"):
            self.handle_task_student_plan_put()
            return
        if path.startswith("/api/task/students/") and path.endswith("/time-profile"):
            self.handle_task_student_time_profile_put()
            return
        if path == "/api/teacher/students":
            self.handle_teacher_students_create()
            return
        if path == "/api/teacher/students/batch":
            self.handle_teacher_students_batch()
            return
        if path == "/api/teacher/students/reset-password":
            self.handle_teacher_students_reset_password()
            return
        if path == "/api/teacher/students/merge":
            self.handle_teacher_students_merge()
            return
        if path == "/api/teacher/students/toggle-status":
            self.handle_teacher_students_toggle_status()
            return
        if path == "/api/teacher/students/update":
            self.handle_teacher_students_update()
            return
        if path == "/api/teacher/standards/update":
            self.handle_teacher_standards_update()
            return
        if path == "/api/teacher/teachers":
            self.handle_teacher_teachers_create()
            return
        if path == "/api/teacher/teachers/reset-password":
            self.handle_teacher_teachers_reset_password()
            return
        if path == "/api/teacher/teachers/toggle-status":
            self.handle_teacher_teachers_toggle_status()
            return
        if path == "/api/teacher/teachers/update":
            self.handle_teacher_teachers_update()
            return
        if parsed.path.startswith("/api/jianya/"):
            self.handle_jianya_post()
            return
        if parsed.path.startswith("/api/db"):
            # P2: generic /api/db is closed; use role-scoped APIs.
            self.send_json(
                {
                    "data": None,
                    "error": {
                        "message": "通用 /api/db 已关闭，请使用 /api/student/* 或 /api/teacher/*"
                    },
                },
                status=403,
            )
            return
        self.send_error(HTTPStatus.NOT_FOUND, "API not found")

    def handle_p4_api(self, method: str) -> None:
        """主站本地 DeepSeek ASR（读 config/ai.env），不再转发腾讯 p4 机。"""
        # Caller must verify session before invoking (guest placement may skip).
        parsed = urllib.parse.urlparse(self.path)
        rest = parsed.path[len("/api/p4") :] or "/"
        if not rest.startswith("/"):
            rest = "/" + rest
        path_only = (rest.split("?", 1)[0] or "/").rstrip("/") or "/"

        if method == "GET" and path_only in ("/", "/health"):
            settings = ai_settings()
            self.send_json(
                {
                    "ok": True,
                    "asr": "deepseek",
                    "aiConfigured": bool(settings.get("api_key")),
                    "baseUrl": settings.get("base_url") or "",
                    "message": "P4 ASR handled locally by main site (DeepSeek)",
                }
            )
            return

        if method == "POST" and path_only == "/transcribe":
            self.handle_p4_transcribe_local()
            return

        self.send_json(
            {
                "error": f"未知 P4 路径: {path_only}",
                "recognizedText": "",
                "text": "",
            },
            status=404,
        )

    def handle_p4_transcribe_local(self) -> None:
        """Parse multipart upload and run DeepSeek ASR + LCS scoring."""
        try:
            from deepseek_asr import transcribe_audio_bytes
        except ImportError as exc:
            self.send_json(
                {
                    "error": f"deepseek_asr 模块不可用: {exc}",
                    "recognizedText": "",
                    "text": "",
                },
                status=500,
            )
            return

        settings = ai_settings()
        if not settings.get("api_key"):
            self.send_json(
                {
                    "error": "AI 未配置，请在 config/ai.env 设置 AI_API_KEY",
                    "recognizedText": "",
                    "text": "",
                },
                status=503,
            )
            return

        try:
            audio_bytes, filename, reference_text = self._parse_p4_transcribe_form()
        except ValueError as exc:
            self.send_json(
                {"error": str(exc), "recognizedText": "", "text": ""},
                status=400,
            )
            return
        except Exception as exc:
            self.send_json(
                {
                    "error": f"解析上传失败: {exc}",
                    "recognizedText": "",
                    "text": "",
                },
                status=400,
            )
            return

        try:
            payload = transcribe_audio_bytes(
                audio_bytes,
                filename=filename,
                reference_text=reference_text,
                api_key=settings["api_key"],
                base_url=settings["base_url"],
            )
            self.send_json(payload)
        except Exception as exc:
            self.send_json(
                {
                    "error": f"处理失败：{exc}",
                    "recognizedText": "",
                    "text": "",
                },
                status=500,
            )

    def _parse_p4_transcribe_form(self) -> tuple[bytes, str, str]:
        """Return (audio_bytes, filename, reference_text) from multipart body.

        Always drains Content-Length bytes first so a parse error cannot leave
        unread body on the socket (browser then surfaces Failed to fetch).
        Python 3.13 removed cgi; parse multipart with stdlib only.
        """
        content_type = self.headers.get("Content-Type", "")
        length = int(self.headers.get("Content-Length", "0") or 0)
        if length <= 0:
            raise ValueError("缺少上传内容")
        body = self.rfile.read(length)
        if "multipart/form-data" not in content_type.lower():
            # Some clients may post raw audio; treat whole body as file.
            return body, "recording.webm", ""

        fields = parse_multipart_form_data(body, content_type)
        file_part = fields.get("file")
        if not file_part or file_part[0] is None:
            raise ValueError("缺少 file 字段")
        audio_bytes, filename = file_part[0], (file_part[1] or "recording.webm")
        text_part = fields.get("text")
        reference = ""
        if text_part and text_part[0] is not None:
            reference = text_part[0].decode("utf-8", errors="replace")
        return audio_bytes, str(filename), reference

    def proxy_p4_api(self, method: str) -> None:
        """兼容旧调用名：已改为本地 DeepSeek ASR。"""
        self.handle_p4_api(method)

    def proxy_writing_api(self, method: str) -> None:
        # Caller must verify session before invoking.
        parsed = urllib.parse.urlparse(self.path)
        rest = parsed.path[len("/api/writing") :] or "/"
        if not rest.startswith("/"):
            rest = "/" + rest
        upstream_path = "/api" + rest
        if parsed.query:
            upstream_path += "?" + parsed.query
        target = self.writing_api_base.rstrip("/") + upstream_path
        body = None
        headers = {"Accept": "application/json"}
        if method == "POST":
            length = int(self.headers.get("Content-Length", "0"))
            body = self.rfile.read(length) if length > 0 else b"{}"
            headers["Content-Type"] = self.headers.get(
                "Content-Type", "application/json; charset=utf-8"
            )
        try:
            req = urllib.request.Request(target, data=body, headers=headers, method=method)
            with urllib.request.urlopen(req, timeout=300) as resp:
                raw = resp.read()
                status = getattr(resp, "status", 200)
                content_type = resp.headers.get("Content-Type", "application/json; charset=utf-8")
            self.send_response(status)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)
        except Exception as exc:
            message = (
                f"作文批改服务不可用（{exc}）。"
                "请先启动：cd sources/xiezuopigai/ielts-writing-backend && "
                "python -m uvicorn main:app --host 127.0.0.1 --port 8080"
            )
            self.send_json({"success": False, "message": message}, status=502)

    def _safe_under(self, root: Path, rel: str) -> Optional[Path]:
        target = (root / rel).resolve()
        base = root.resolve()
        if target == base or base in target.parents:
            return target
        return None

    def send_local_file(self, file_path: Path, content_type: Optional[str] = None) -> None:
        if not file_path.is_file():
            self.send_error(HTTPStatus.NOT_FOUND, "File not found")
            return
        ctype = content_type or self.guess_type(str(file_path))
        headers_sent = False
        try:
            length = file_path.stat().st_size
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(length))
            self.end_headers()
            headers_sent = True
            with file_path.open("rb") as fh:
                shutil.copyfileobj(fh, self.wfile)
        except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
            return
        except OSError:
            if not headers_sent:
                self.send_error(HTTPStatus.INTERNAL_SERVER_ERROR, "File read error")

    def end_headers(self) -> None:
        # 静态 HTML 必须回源校验：基类只发 Last-Modified，浏览器会按启发式规则
        # 自行缓存（可达数天）。页面里的 js/css 用 ?v= 做版本号，一旦 HTML 本身被
        # 缓存住，学生就会一直看到旧页面，改了代码也不生效。
        try:
            buffered = getattr(self, "_headers_buffer", None) or []
            is_html = any(
                line.lower().startswith(b"content-type:") and b"text/html" in line.lower()
                for line in buffered
            )
        except Exception:
            is_html = False
        if is_html:
            self.send_header("Cache-Control", "no-cache")
        super().end_headers()

    def jianya_catalog_payload(self) -> dict[str, Any]:
        return build_jianya_catalog(JIANYA_EXAM_DATA)

    def handle_jianya_exam_data(self, parsed: urllib.parse.ParseResult) -> None:
        rel = parsed.path[len("/exam-data") :].lstrip("/")
        if rel in ("", "catalog.json"):
            body = json.dumps(self.jianya_catalog_payload(), ensure_ascii=False).encode("utf-8")
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        target = self._safe_under(JIANYA_EXAM_DATA, urllib.parse.unquote(rel))
        if target is None or not target.is_file():
            self.send_error(HTTPStatus.NOT_FOUND, "Exam data not found")
            return
        self.send_local_file(target)

    def handle_jianya_spa(self, parsed: urllib.parse.ParseResult) -> None:
        rel = parsed.path[len("/jianyazhenti") :].lstrip("/")
        dist = JIANYA_DIST
        if dist.is_dir():
            if rel:
                target = self._safe_under(dist, urllib.parse.unquote(rel))
                if target is not None and target.is_file():
                    self.send_local_file(target)
                    return
            index = dist / "index.html"
            if index.is_file():
                self.send_local_file(index, "text/html; charset=utf-8")
                return
        self.send_error(HTTPStatus.NOT_FOUND, "剑雅真题未构建，请在 sources/jianyazhenti 执行 npm run build")

    def translate_path(self, path: str) -> str:
        path = urllib.parse.urlparse(path).path
        rel = Path(urllib.parse.unquote(path.lstrip("/")))
        full = (self.static_dir / rel).resolve()
        static_root = self.static_dir.resolve()
        if static_root not in full.parents and full != static_root:
            return str(static_root)
        if full.is_dir():
            return str(full / "index.html")
        return str(full)

    def guess_type(self, path: str) -> str:
        if path.endswith(".js"):
            return "application/javascript"
        return mimetypes.guess_type(path)[0] or "application/octet-stream"


def writing_backend_healthy(base_url: str) -> bool:
    try:
        with urllib.request.urlopen(base_url.rstrip("/") + "/api/health", timeout=2) as resp:
            return getattr(resp, "status", 200) == 200
    except Exception:
        return False


def resolve_writing_python() -> str:
    """Prefer project venv so Debian/PEP 668 hosts can run writing AI deps."""
    for candidate in (
        ROOT / ".venv" / "bin" / "python",
        ROOT / ".venv" / "Scripts" / "python.exe",
    ):
        if candidate.exists():
            return str(candidate)
    return sys.executable


def maybe_start_writing_backend(base_url: str, auto_start: bool) -> Optional[subprocess.Popen]:
    if writing_backend_healthy(base_url):
        return None
    if not auto_start:
        print(
            "Writing backend not running. Start manually:\n"
            f"  cd {WRITING_BACKEND_DIR}\n"
            "  python -m uvicorn main:app --host 127.0.0.1 --port 8080"
        )
        return None
    if not (WRITING_BACKEND_DIR / "main.py").exists():
        print(f"Writing backend missing at {WRITING_BACKEND_DIR}")
        return None
    python_bin = resolve_writing_python()
    writing_db = ROOT / "data" / "writing_ielts_data.db"
    writing_db.parent.mkdir(parents=True, exist_ok=True)
    child_env = os.environ.copy()
    child_env.setdefault("IELTS_WRITING_DB_PATH", str(writing_db))
    print(
        f"Starting writing backend at {base_url} with {python_bin} "
        f"(db={child_env['IELTS_WRITING_DB_PATH']}) ..."
    )
    proc = subprocess.Popen(
        [
            python_bin,
            "-m",
            "uvicorn",
            "main:app",
            "--host",
            "127.0.0.1",
            "--port",
            "8080",
        ],
        cwd=str(WRITING_BACKEND_DIR),
        env=child_env,
    )
    for _ in range(30):
        time.sleep(0.5)
        if writing_backend_healthy(base_url):
            print("Writing backend is ready.")
            return proc
    print("Writing backend did not become healthy in time.")
    return proc


def resolve_configured_path(raw_path: str) -> Path:
    normalised = os.path.normpath(str(raw_path))
    return Path(normalised).expanduser().absolute()


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=49182)
    parser.add_argument("--static-dir", default=str(DEFAULT_STATIC_DIR))
    parser.add_argument("--db", default=str(DEFAULT_DB_PATH))
    parser.add_argument(
        "--writing-api-base",
        default=DEFAULT_WRITING_API_BASE,
        help="Upstream writing FastAPI base URL used by /api/writing/* proxy",
    )
    parser.add_argument(
        "--no-writing-backend",
        action="store_true",
        help="Do not auto-start the writing FastAPI backend",
    )
    parser.add_argument(
        "--p4-asr-base",
        default=DEFAULT_P4_ASR_BASE,
        help="(legacy) unused: /api/p4/transcribe is handled locally via DeepSeek ASR",
    )
    args = parser.parse_args(argv)

    static_dir = resolve_configured_path(args.static_dir)
    db_path = resolve_configured_path(args.db)
    init_db(db_path, bind_host=args.host)

    # 清理 90 天前的口语模考 / 练习音频
    try:
        removed = cleanup_old_audio(db_path, db_path.parent / "mock_recordings")
        if removed:
            print(f"Cleaned {removed} mock speaking audio file(s) older than 90 days")
    except Exception as exc:
        print(f"Mock speaking audio cleanup skipped: {exc}")
    try:
        removed_practice = cleanup_old_practice_audio(db_path)
        if removed_practice:
            print(
                f"Cleaned {removed_practice} practice speaking audio file(s) older than "
                f"{int(DEFAULT_RETENTION_HOURS)} hours"
            )
    except Exception as exc:
        print(f"Practice speaking audio cleanup skipped: {exc}")

    ai_env = load_ai_env()
    if ai_env:
        print(f"AI config loaded: {ai_env}")
    else:
        print(f"AI config missing: {ROOT / 'config' / 'ai.env'} (AI features may be disabled)")

    oss_env_path = ROOT / "config" / "oss.env"
    if load_env_file(oss_env_path):
        print(f"OSS config loaded: {oss_env_path}")
    else:
        print(f"OSS config missing: {oss_env_path} (recorded courses disabled)")

    writing_api_base = str(args.writing_api_base).rstrip("/")
    writing_proc = maybe_start_writing_backend(
        writing_api_base,
        auto_start=not args.no_writing_backend,
    )

    LocalHandler.static_dir = static_dir
    LocalHandler.db_path = db_path
    LocalHandler.session_secret = load_session_secret()
    LocalHandler.writing_api_base = writing_api_base
    LocalHandler.p4_asr_base = str(args.p4_asr_base).rstrip("/")
    server = ThreadingHTTPServer((args.host, args.port), LocalHandler)
    print(f"Serving {static_dir} on http://{args.host}:{args.port}")
    print(f"SQLite database: {db_path}")
    print(f"Writing API proxy target: {LocalHandler.writing_api_base}")
    try:
        server.serve_forever()
    finally:
        if writing_proc and writing_proc.poll() is None:
            writing_proc.terminate()
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
