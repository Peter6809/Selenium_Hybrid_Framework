import os
from datetime import datetime
from loguru import logger


def configure_logging():
    """
        Author Name: Tejesh
        Method Name: configure_logging
        Method Description: Creates a 'logs' directory if it doesn't exist and configures
                            loguru to write logs to a file with a unique timestamp.
        Parameters: None
        Return Type: logger (Returns the configured loguru logger instance).
    """
    if not os.path.exists("logs"):
        os.makedirs("logs")

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    log_file_path = f"./logs/logs_{timestamp}.log"

    logger.remove()

    logger.add(
        log_file_path,
        format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}",
        level="INFO"
    )

    return logger
