import pytest
from pydantic import ValidationError
from app.scoring import Signals, calculate_score

def test_unknown_signals():
    result = calculate_score(Signals())
    assert result.score == 0
    assert result.priority == "low"

def test_maximum():
    result = calculate_score(Signals(service_fit="high", need_confirmed=True, budget_confirmed=True, decision_maker_confirmed=True, timeline_confirmed=True))
    assert result.score == 100
    assert result.priority == "high"
    assert sum(f.points for f in result.factors) == result.score

@pytest.mark.parametrize("signals, expected, priority", [
    (Signals(service_fit="medium", need_confirmed=True), 40, "medium"),
    (Signals(service_fit="high", need_confirmed=True, budget_confirmed=True), 75, "high"),
    (Signals(service_fit="high"), 30, "low"),
])
def test_thresholds(signals, expected, priority):
    result = calculate_score(signals)
    assert (result.score, result.priority) == (expected, priority)

def test_strict_input():
    with pytest.raises(ValidationError):
        Signals(need_confirmed="true")
