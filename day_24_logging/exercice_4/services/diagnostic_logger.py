import logging

class DiagnosticLogger:
    def __init__(self):
        logging.basicConfig(
            filename="diagnostic.log",
            level=logging.DEBUG,
            format="%(asctime)s - %(levelname)s - %(message)s"
        )

        self.logger = logging.getLogger("DiagnosticPlatform")

    def log(self, message, level="INFO"):

        if level == "DEBUG":
            self.logger.debug(message)

        elif level == "WARNING":
            self.logger.warning(message)

        elif level == "ERROR":
            self.logger.error(message)

        elif level == "CRITICAL":
            self.logger.critical(message)

        else:
            self.logger.info(message)