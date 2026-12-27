import os
import pytest
from app.analysis import generate, verify_evidence
from app.scoring import calculate_score
from app.drafts import generate_draft

pytestmark = pytest.mark.skipif(os.getenv("RUN_REAL_LLM") != "1", reason="Requires Ollama")

def test_real_model_empty_evidence():
    notes = "Empresa atua no varejo. Nenhuma informação adicional."
    result = verify_evidence(generate(notes), notes)
    assert not result.signals.budget_confirmed
    assert not result.signals.decision_maker_confirmed
    assert not result.signals.timeline_confirmed

def test_real_model_confirmed_need():
    notes = "A empresa precisa de um site novo. Orçamento e prazo não informados."
    result = verify_evidence(generate(notes), notes)
    assert result.signals.need_confirmed
    assert not result.signals.budget_confirmed
    assert not result.signals.timeline_confirmed
    assert result.evidence.need_confirmed in notes
    assert calculate_score(result.signals) is not None

def test_real_model_draft():
    result = generate_draft("Studio Exemplo", "Fitness", "Empresa atua com aulas coletivas.")
    assert result.subject.strip()
    assert result.body.strip()
