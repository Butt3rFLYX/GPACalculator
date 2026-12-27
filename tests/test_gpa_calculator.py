import math

import pytest

import gpa_calculator
from gpa_calculator import compute_gpa


def test_weighted_average():
    # (4.0 * 3 + 3.0 * 4) / 7 = 24 / 7
    assert compute_gpa([("A", 3), ("B", 4)]) == pytest.approx(24 / 7)


def test_lowercase_and_spaces_are_accepted():
    assert compute_gpa([(" a ", 2), ("f", 2)]) == pytest.approx(2.0)


def test_no_credits_returns_none():
    assert compute_gpa([]) is None
    assert compute_gpa([("A", 0)]) is None


def test_unknown_grade_is_rejected_not_counted_as_f():
    with pytest.raises(ValueError):
        compute_gpa([("A", 3), ("E", 3)])


@pytest.mark.parametrize(
    "grade, points",
    [("A+", 4.0), ("A-", 3.7), ("B+", 3.3), ("B-", 2.7), ("C+", 2.3),
     ("C-", 1.7), ("D+", 1.3), ("D-", 0.7)],
)
def test_plus_and_minus_grades(grade, points):
    assert compute_gpa([(grade, 3)]) == pytest.approx(points)


@pytest.mark.parametrize("grade", ["F+", "F-", "A--", "+", ""])
def test_grades_that_do_not_exist_are_rejected(grade):
    with pytest.raises(ValueError):
        compute_gpa([(grade, 3)])


@pytest.mark.parametrize("credits", [-1, math.nan, math.inf])
def test_invalid_credits_are_rejected(credits):
    with pytest.raises(ValueError):
        compute_gpa([("A", credits)])


def run_with_inputs(monkeypatch, capsys, answers):
    answers = iter(answers)
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))
    gpa_calculator.calculate_gpa()
    return capsys.readouterr().out


def test_interactive_flow(monkeypatch, capsys):
    out = run_with_inputs(monkeypatch, capsys, ["2", "A", "3", "b", "4"])
    assert "Your GPA is 3.43" in out


def test_interactive_flow_asks_again_on_bad_input(monkeypatch, capsys):
    answers = ["two", "-1", "1", "E", "B", "three", "-2", "3"]
    out = run_with_inputs(monkeypatch, capsys, answers)
    assert "Please enter a whole number." in out
    assert "cannot be negative" in out
    assert "Please enter one of: A+, A, A-, B+, B, B-, C+, C, C-, D+, D, D-, F" in out
    assert "Please enter a number" in out
    assert "Your GPA is 3.00" in out


def test_interactive_flow_with_plus_and_minus(monkeypatch, capsys):
    # (3.7 * 3 + 3.3 * 1) / 4 = 3.6
    out = run_with_inputs(monkeypatch, capsys, ["2", "a-", "3", "B+", "1"])
    assert "Your GPA is 3.60" in out


def test_interactive_zero_courses(monkeypatch, capsys):
    out = run_with_inputs(monkeypatch, capsys, ["0"])
    assert "No credits entered." in out
