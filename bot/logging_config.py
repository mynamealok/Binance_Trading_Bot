import logging
import os


def get_logger(name):
    logger = logging.getLogger(name)
    if not logger.handlers:
        logger.setLevel(logging.INFO)
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')

        # Log to file
        file_handler = logging.FileHandler('trading_bot.log')
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger