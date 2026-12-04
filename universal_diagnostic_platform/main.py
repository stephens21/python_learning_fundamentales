from devices.router import Router
from services.logger import DiagnosticLogger

router_1 = Router("Router1", "192.168.1.1")

logger = DiagnosticLogger()
logger.log(router_1.diagnostic())