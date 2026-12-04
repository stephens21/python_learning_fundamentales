from devices import router, server
from services import logger
from engine import diagnostic_engine

router_1 = router.Router(name="Router", ip_address="192.168.1.1")
router_2 = router.Router(name="Router", ip_address="192.168.1.2")

server_1 = server.Server(name="Server", ip_address="192.168.1.3", cpu_usage=65, memory_usage=70)
server_2 = server.Server(name="Server", ip_address="192.168.1.4", cpu_usage=80, memory_usage=85)

devices = [router_1, router_2, server_1, server_2]

logger = logger.DiagnosticLogger()
engine = diagnostic_engine.DiagnosticEngine(logger=logger, devices=devices)
engine.run()