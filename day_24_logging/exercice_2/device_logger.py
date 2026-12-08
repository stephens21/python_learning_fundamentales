import logging

logging.basicConfig(level=logging.DEBUG,
                    filename="device_history.log",
                    format="%(asctime)s - %(levelname)s - %(message)s")

logging.info("Démarrage de la plateforme de diagnostic")
logging.info("Connexion du Router-01")
logging.warning("L'utilisation du CPU a atteint 75%")
logging.error("Echec de connexion au Server-01")
logging.info("Fin de la session de diagnostic")