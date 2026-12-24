from app.analysis import Extraction, Evidence, verify_evidence
from app.scoring import Signals, calculate_score

def test_evidence_must_exist():
    extraction = Extraction(signals=Signals(service_fit="high", budget_confirmed=True, need_confirmed=True), evidence=Evidence(service_fit="needs a website", need_confirmed="needs a website", budget_confirmed="budget approved", decision_maker_confirmed="", timeline_confirmed=""))
    result = verify_evidence(extraction, "Company needs a website.")
    assert result.signals.budget_confirmed is False
    assert result.evidence.budget_confirmed == ""
    assert calculate_score(result.signals).score == 55

def test_empty_evidence_cannot_support_positive_signal():
    extraction = Extraction(signals=Signals(need_confirmed=True), evidence=Evidence(**{key: "" for key in Signals.model_fields}))
    assert verify_evidence(extraction, "Some notes").signals.need_confirmed is False
