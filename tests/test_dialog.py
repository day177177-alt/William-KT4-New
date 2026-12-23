import pytest

from src.dialog import handle_text


@pytest.mark.parametrize("text, expected", [
    ("  Стоп ", {"intent": "stop"}),
    ("ОТКРОЙ Калькулятор", {"intent": "open", "target": "калькулятор"}),
    ("Который час?", {"intent": "question", "query": "который час?"}),
])
def test_known_commands(text, expected):
    assert handle_text(text) == expected


@pytest.mark.parametrize("text", ["   ", 42])
def test_bad_input(text):
    assert handle_text(text)["intent"] == "error"
