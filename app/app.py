
import time
import logging
from logging.handlers import SocketHandler

logger = logging.getLogger("log_app")
logger.setLevel(logging.INFO)

handler = SocketHandler("logstash", 5044)
logger.addHandler(handler)

counter = 0

while True:
    counter += 1
    logger.info(f"Evento número {counter}: sistema funcionando correctamente.")
    time.sleep(5)
