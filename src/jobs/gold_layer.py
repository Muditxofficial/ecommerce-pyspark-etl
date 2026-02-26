from pyspark.sql import SparkSession


def run_gold(spark: SparkSession, silver_path: str, gold_path: str):
    """Stub for gold layer aggregations and serving tables."""
    print(f"Running gold layer: {silver_path} -> {gold_path}")


if __name__ == "__main__":
    run_gold(None, "data/processed/silver", "data/processed/gold")
