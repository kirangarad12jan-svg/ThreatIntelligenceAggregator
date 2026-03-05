import logging

def setup_logger():
    logger = logging.getLogger("TI_Aggregator")
    logger.setLevel(logging.INFO)

    handler = logging.FileHandler("ti_aggregator.log")
    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s"
    )

    handler.setFormatter(formatter)
    logger.addHandler(handler)

    return logger