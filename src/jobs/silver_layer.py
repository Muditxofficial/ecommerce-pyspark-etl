from pyspark.sql import SparkSession


def run_silver(spark: SparkSession, bronze_path: str, silver_path: str):
    """Stub for silver layer transformations (cleaning, joins, DQ)."""
    print(f"Running silver layer: {bronze_path} -> {silver_path}")


if __name__ == "__main__":
    run_silver(None, "data/processed/bronze", "data/processed/silver")
