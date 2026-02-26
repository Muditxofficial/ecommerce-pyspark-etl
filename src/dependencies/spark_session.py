from pyspark.sql import SparkSession
import json
import os


def get_spark_session(config_path="config/etl_config.json"):
    """
    Initialize and return Spark session with configuration
    """
    # Load configuration
    with open(config_path, "r") as f:
        config = json.load(f)
        # Build Spark session
    builder = SparkSession.builder.appName(config["app_name"])
    # Apply Spark configurations
    for key, value in config.get("spark_config", {}).items():
        builder = builder.config(key, value)
        spark = builder.getOrCreate()
    spark.sparkContext.setLogLevel("WARN")
    return spark, config


def stop_spark_session(spark):
    """
    Stop Spark session
    """
    spark.stop()
