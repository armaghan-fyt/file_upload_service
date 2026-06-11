import logging
import sys

def get_logger(name = "fus_logger", log_file = "fus.log", level = logging.DEBUG):
    logger = logging.getLogger(name)
    logger.setLevel(level=level)
    if logger.handlers:
        return logger
    
    formatter = logging.Formatter('[%(asctime)s] [%(levelname)s] (%(name)s): %(message)s', datefmt='%Y-%m-%d %H:%M:%S')

    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)

    logger.addHandler(console_handler)

    file_handler = logging.FileHandler(filename=log_file, mode='a', encoding='utf-8')
    file_handler.setFormatter(formatter)

    logger.addHandler(file_handler)

    return logger