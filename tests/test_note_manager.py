import os
import tempfile
import shutil
from pathlib import Path
import pytest
import sys
sys.path.insert(0, str(Path(__file__).parent.parent))

from core.note_manager import NoteManager


@pytest.fixture
def tmp_notes_dir():
    d = tempfile.mkdtemp()
    yield d
    shutil.rmtree(d)


def test_create_note_creates_file(tmp_notes_dir):
    nm = NoteManager(tmp_notes_dir)
    nm.create_note("2026-05-16")
    filepath = os.path.join(tmp_notes_dir, "2026-05-16.md")
    assert os.path.exists(filepath)
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()
    assert "# 2026-05-16 学习记录" in content


def test_read_note_returns_content(tmp_notes_dir):
    nm = NoteManager(tmp_notes_dir)
    nm.save_note("2026-05-16", "## 今日所学\n- Python")
    content = nm.read_note("2026-05-16")
    assert content == "## 今日所学\n- Python"


def test_save_and_read_roundtrip(tmp_notes_dir):
    nm = NoteManager(tmp_notes_dir)
    original = "# 标题\n\n正文内容\n- 列项1\n- 列项2"
    nm.save_note("2026-05-15", original)
    loaded = nm.read_note("2026-05-15")
    assert loaded == original


def test_list_all_notes_sorted(tmp_notes_dir):
    nm = NoteManager(tmp_notes_dir)
    nm.save_note("2026-05-14", "a")
    nm.save_note("2026-05-16", "c")
    nm.save_note("2026-05-15", "b")
    notes = nm.list_all_notes()
    assert len(notes) == 3
    assert notes[0][0] == "2026-05-16"  # newest first
    assert notes[2][0] == "2026-05-14"


def test_search_finds_keyword(tmp_notes_dir):
    nm = NoteManager(tmp_notes_dir)
    nm.save_note("2026-05-16", "学习 PyQt6\n学习 signal/slot")
    nm.save_note("2026-05-15", "学习 Git 基础")
    results = nm.search("PyQt6")
    assert len(results) == 1
    assert results[0][0] == "2026-05-16"
    assert "PyQt6" in results[0][1]


def test_search_no_match(tmp_notes_dir):
    nm = NoteManager(tmp_notes_dir)
    nm.save_note("2026-05-16", "学习 Python")
    results = nm.search("Rust")
    assert len(results) == 0


def test_delete_note(tmp_notes_dir):
    nm = NoteManager(tmp_notes_dir)
    nm.save_note("2026-05-16", "test")
    nm.delete_note("2026-05-16")
    assert not os.path.exists(os.path.join(tmp_notes_dir, "2026-05-16.md"))


def test_get_stats(tmp_notes_dir):
    nm = NoteManager(tmp_notes_dir)
    nm.save_note("2026-05-16", "Hello World")  # 11 chars
    nm.save_note("2026-05-15", "ABC")  # 3 chars
    stats = nm.get_stats()
    assert stats["total_notes"] == 2
    assert stats["total_chars"] == 14
