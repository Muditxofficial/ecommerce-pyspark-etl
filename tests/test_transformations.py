from src.transformations.business_logic import enrich


def test_enrich_exists():
    assert callable(enrich)
