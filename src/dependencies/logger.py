import logging
from datetime import datetime


def get_logger(name):
    """
    Create and configure logger
    """
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    # Console handler
    handler = logging.StreamHandler()
    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )
    handler.setFormatter(formatter)
    logger.addHandler(handler)
    return logger
