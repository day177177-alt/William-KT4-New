from xml.etree import ElementTree

import pytest

from main import HERE, run
from src.journal import read_journal
from src.metrics import describe, group_metrics


def write(tmp_path, content):
    path = tmp_path / "log.csv"
    path.write_text(content, encoding="utf-8")
    return path


def test_bad_rows_are_skipped(tmp_path):
    path = write(tmp_path, "id,command,ms\n1,стоп,0\n1,стоп,5\n2,,1\n"
                           "3,стоп,-1\n4,стоп,x\n5,стоп,2\n")
    assert read_journal(path) == ([("stop", 0), ("stop", 2)], 4)


@pytest.mark.parametrize("content", ["id,ms\n", "id,command,ms\n1,,4\n"])
def test_invalid_file(tmp_path, content):
    with pytest.raises(ValueError):
        read_journal(write(tmp_path, content))


def test_averages():
    overall, groups = group_metrics([("stop", 0), ("stop", 30),
                                     ("open", 60)])
    assert overall["mean"] == 30
    assert groups["Остановка"]["mean"] == 15
    with pytest.raises(ValueError):
        describe([])


def test_full_run(tmp_path):
    text = run(HERE / "data/log.csv", tmp_path)
    assert "Принято записей: 12. Пропущено: 3." in text
    assert "152.50 мс" in text
    assert "«Вопрос» (300.00 мс)" in text
    for name in ("count.svg", "time.svg"):
        ElementTree.parse(tmp_path / name)


def test_zero_time(tmp_path):
    path = write(tmp_path, "id,command,ms\n1,стоп,0\n")
    assert "0.00 мс" in run(path, tmp_path / "out")
