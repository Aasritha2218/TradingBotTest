import logging

def setup_logging(log_file="bot.log") -> logging.Logger:
    """
    Configures logging to record API requests, responses, and errors to a file.
    """
    logger = logging.getLogger("trading_bot")
    logger.setLevel(logging.INFO)
    
    if not logger.handlers:
        file_handler = logging.FileHandler(log_file)
        file_handler.setLevel(logging.INFO)
        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(message)s"
        )
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
    
    return logger

logger = setup_logging()
