import logging

logging.basicConfig(
    filename="diagnostic.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.info("Diagnostic platform started")
logging.warning("CPU usage reached 75%")
logging.error("Device connection failed")