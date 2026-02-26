from src.jobs.bronze_layer import run_bronze


def test_run_bronze_exists():
    assert callable(run_bronze)
