from src.dependencies.spark_session import get_spark
from src.dependencies.logger import get_logger
from src.jobs.bronze_layer import run_bronze


def main():
    spark = get_spark("ecommerce_pyspark_etl")
    logger = get_logger(__name__)
    logger.info("Starting local ETL run")
    run_bronze(spark, "data/raw", "data/processed/bronze")
    spark.stop()


if __name__ == "__main__":
    main()
