from pyspark.sql import DataFrame
from pyspark.sql.functions import col, count, when


def check_nulls(df: DataFrame, columns: list) -> DataFrame:
    """
    Remove rows with null values in specified columns
    """
    return df.dropna(subset=columns)


def check_duplicates(df: DataFrame, key_columns: list) -> DataFrame:
    """
    Remove duplicate rows based on key columns
    """
    return df.dropDuplicates(key_columns)


def validate_positive_values(df: DataFrame, columns: list) -> DataFrame:
    """
    Filter rows where specified numeric columns have positive values
    """
    for column in columns:
        df = df.filter(col(column) > 0)
    return df


def add_data_quality_flags(df: DataFrame) -> DataFrame:
    """
    Step 6: Data Quality Module
    Add data quality flags without filtering
    """
    df = df.withColumn(
        "has_null_transaction_id", when(col("transaction_id").isNull(), 1).otherwise(0)
    )
    df = df.withColumn(
        "has_invalid_quantity", when(col("quantity") <= 0, 1).otherwise(0)
    )
    return df
