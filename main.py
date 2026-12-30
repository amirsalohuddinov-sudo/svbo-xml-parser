import logging
import os
import uuid

import config
import db_operations
from settlement import proceed_xml

os.makedirs('logs', exist_ok=True)

logger = logging.getLogger('main')
logger.setLevel(logging.INFO)

log_format = '[%(asctime)s] {%(pathname)s:%(lineno)d} : %(levelname)-8s - %(message)s'

console = logging.StreamHandler()
console.setLevel(logging.INFO)

formatter = logging.Formatter(log_format)
console.setFormatter(formatter)

file_handler = logging.FileHandler('logs/main.log')
file_handler.setLevel(logging.INFO)
file_handler.setFormatter(formatter)

logger.addHandler(console)
logger.addHandler(file_handler)


directory = config.FILES_PATH
logger.info(f"Parser started from main")


if not os.path.exists(directory):
    logger.error(f"Directory does not exist: {directory}")
    raise Exception("Directory does not exist")

if not os.path.isdir(directory):
    logger.error(f"The provided path is not a directory: {directory}")
    raise Exception("The provided path is not a directory")

for file_name in sorted(os.listdir(directory)):
    if file_name.lower().endswith(".xml"):
        logger.info(f"Processing {file_name}")
        proceed_xml(os.path.join(directory, file_name), file_name, uuid.uuid4().hex)

logger.info("Parser finished")
