"""SQLite tabanli yerel oturum, kontrol listesi, teyit notlari ve rapor deposu."""
from __future__ import annotations

import contextlib
import json
import sqlite3
import threading
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from app.core.models import InterviewSession

DEFAULT_DB_PATH = Path(__file__).resolve().parent.parent.parent / "data" / "sessions.db"


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


class SessionStore:
    def __init__(self, db_path: Path | str = DEFAULT_DB_PATH) -> None:
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._lock = threading.Lock()
        self._init_db()

    @contextlib.contextmanager
    def _connect(self):
        conn = sqlite3.connect(str(self.db_path), check_same_thread=False)
        conn.row_factory = sqlite3.Row
        try:
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()

    def _init_db(self) -> None:
        with self._lock, self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS sessions (
                    session_id TEXT PRIMARY KEY,
                    proje_adi TEXT NOT NULL,
                    sektor TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL,
                    session_json TEXT NOT NULL,
                    confirmation_json TEXT,
                    report_status TEXT NOT NULL DEFAULT 'idle',
                    report_stage TEXT NOT NULL DEFAULT '',
                    report_mode TEXT NOT NULL DEFAULT 'verified_fast',
                    report_json TEXT,
                    report_error TEXT
                )
                """
            )
            # Musteri ozeti sutunu sonradan eklendi: eski veritabanlarini yerinde yukselt
            cols = {r["name"] for r in conn.execute("PRAGMA table_info(sessions)").fetchall()}
            if "summary_json" not in cols:
                conn.execute("ALTER TABLE sessions ADD COLUMN summary_json TEXT")
            # Eski oturumlardaki yazim hatali varsayilan modu duzelt
            conn.execute(
                "UPDATE sessions SET report_mode = 'verified_fast' WHERE report_mode = 'fast_verified'"
            )
            conn.commit()

    def save_session(
        self,
        session: InterviewSession,
        *,
        proje_adi: str = "",
        confirmation: dict[str, Any] | None = None,
    ) -> None:
        now = _now_iso()
        s_json = json.dumps(session.to_dict(), ensure_ascii=False)
        c_json = json.dumps(confirmation, ensure_ascii=False) if confirmation is not None else None
        with self._lock, self._connect() as conn:
            existing = conn.execute(
                "SELECT proje_adi, created_at, confirmation_json FROM sessions WHERE session_id = ?",
                (session.session_id,),
            ).fetchone()
            if existing:
                proj = proje_adi or existing["proje_adi"]
                conf = c_json if c_json is not None else existing["confirmation_json"]
                conn.execute(
                    """
                    UPDATE sessions
                    SET proje_adi = ?, sektor = ?, updated_at = ?, session_json = ?, confirmation_json = ?
                    WHERE session_id = ?
                    """,
                    (proj, session.sektor, now, s_json, conf, session.session_id),
                )
            else:
                proj = proje_adi or f"{session.sektor} Projesi"
                conn.execute(
                    """
                    INSERT INTO sessions
                        (session_id, proje_adi, sektor, created_at, updated_at, session_json, confirmation_json)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                    """,
                    (session.session_id, proj, session.sektor, now, now, s_json, c_json),
                )
            conn.commit()

    def get_record(self, session_id: str) -> dict[str, Any] | None:
        with self._lock, self._connect() as conn:
            row = conn.execute("SELECT * FROM sessions WHERE session_id = ?", (session_id,)).fetchone()
            if not row:
                return None
            return {
                "session_id": row["session_id"],
                "proje_adi": row["proje_adi"],
                "sektor": row["sektor"],
                "created_at": row["created_at"],
                "updated_at": row["updated_at"],
                "session": InterviewSession.from_dict(json.loads(row["session_json"])),
                "confirmation": json.loads(row["confirmation_json"]) if row["confirmation_json"] else None,
                "report_status": row["report_status"],
                "report_stage": row["report_stage"],
                "report_mode": row["report_mode"],
                "report": json.loads(row["report_json"]) if row["report_json"] else None,
                "report_error": row["report_error"],
                "summary": json.loads(row["summary_json"]) if row["summary_json"] else None,
            }

    def list_sessions(self, limit: int = 30) -> list[dict[str, Any]]:
        with self._lock, self._connect() as conn:
            rows = conn.execute(
                """
                SELECT session_id, proje_adi, sektor, created_at, updated_at, session_json, report_status, report_mode
                FROM sessions
                ORDER BY updated_at DESC
                LIMIT ?
                """,
                (limit,),
            ).fetchall()
            out = []
            for r in rows:
                s = InterviewSession.from_dict(json.loads(r["session_json"]))
                out.append({
                    "session_id": r["session_id"],
                    "proje_adi": r["proje_adi"],
                    "sektor": r["sektor"],
                    "created_at": r["created_at"],
                    "updated_at": r["updated_at"],
                    "turn_count": len(s.turlar),
                    "completion_ratio": s.kontrol_listesi.completion_ratio(),
                    "tamamlandi": s.tamamlandi,
                    "report_status": r["report_status"],
                    "report_mode": r["report_mode"],
                })
            return out

    def update_report_state(
        self,
        session_id: str,
        *,
        status: str,
        stage: str = "",
        mode: str | None = None,
        report_dict: dict[str, Any] | None = None,
        error: str | None = None,
    ) -> None:
        now = _now_iso()
        with self._lock, self._connect() as conn:
            existing = conn.execute(
                "SELECT report_mode, report_json FROM sessions WHERE session_id = ?",
                (session_id,),
            ).fetchone()
            if not existing:
                return
            r_mode = mode or existing["report_mode"]
            r_json = json.dumps(report_dict, ensure_ascii=False) if report_dict is not None else existing["report_json"]
            conn.execute(
                """
                UPDATE sessions
                SET updated_at = ?, report_status = ?, report_stage = ?, report_mode = ?,
                    report_json = ?, report_error = ?
                WHERE session_id = ?
                """,
                (now, status, stage, r_mode, r_json, error, session_id),
            )
            conn.commit()

    def update_summary(self, session_id: str, summary: dict[str, Any] | None) -> None:
        """Musteriye gosterilen sade dilli sistem ozetini kaydeder (None -> siler)."""
        s_json = json.dumps(summary, ensure_ascii=False) if summary is not None else None
        with self._lock, self._connect() as conn:
            conn.execute(
                "UPDATE sessions SET summary_json = ?, updated_at = ? WHERE session_id = ?",
                (s_json, _now_iso(), session_id),
            )
            conn.commit()

    def delete_session(self, session_id: str) -> bool:
        with self._lock, self._connect() as conn:
            cur = conn.execute("DELETE FROM sessions WHERE session_id = ?", (session_id,))
            conn.commit()
            return cur.rowcount > 0
