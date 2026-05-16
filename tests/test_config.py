import json
import tempfile
import os
from pathlib import Path

import sys
sys.path.insert(0, str(Path(__file__).parent.parent))

import pytest
from core.config import Config


def test_config_defaults():
    """新配置使用默认值"""
    cfg = Config(config_path="/tmp/test_config_nonexist.json")
    assert cfg.get("notes_dir") == "D:\\学习笔记"
    assert cfg.get("window_width") == 900
    assert cfg.get("window_height") == 650


def test_config_save_and_load():
    """保存后重新加载，值一致"""
    tmp = os.path.join(tempfile.gettempdir(), "test_config_save_load.json")
    try:
        cfg = Config(config_path=tmp)
        cfg.set("notes_dir", "D:\\test_notes")
        cfg.set("window_width", 1024)
        cfg.save()

        cfg2 = Config(config_path=tmp)
        assert cfg2.get("notes_dir") == "D:\\test_notes"
        assert cfg2.get("window_width") == 1024
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def test_config_set_unknown_key_raises():
    """设置未知 key 抛 KeyError"""
    cfg = Config()
    try:
        cfg.set("nonexistent_key", 123)
        assert False, "应该抛出 KeyError"
    except KeyError:
        pass
