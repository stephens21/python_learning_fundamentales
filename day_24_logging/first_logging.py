import logging

logging.basicConfig(level=logging.DEBUG)

logging.debug("This is a debug message")
logging.info("Device connected")
logging.warning("CPU usage is high")
logging.error("Connection failed")
logging.critical("Device is in critical condition")