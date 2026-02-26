from pyspark.sql import SparkSession


def run_bronze(spark: SparkSession, input_path: str, output_path: str):
    """Stub for bronze layer ingestion (reads raw and writes bronze)."""
    # Implement reading raw files and writing to bronze parquet/JSON
    print(f"Running bronze layer: {input_path} -> {output_path}")


if __name__ == "__main__":
    spark = None
    run_bronze(spark, "data/raw", "data/processed/bronze")
