import pytest
from pydantic import ValidationError
from app.drafts import Draft, DraftResult

def test_draft_requires_review():
    assert DraftResult(draft=Draft(subject="Olá", body="Podemos conversar?")).requires_review

def test_empty_draft_rejected():
    with pytest.raises(ValidationError):
        Draft(subject=" ", body="Olá")
