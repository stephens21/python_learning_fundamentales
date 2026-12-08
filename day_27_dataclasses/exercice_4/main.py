from models.device import Device
from models.device_identity import DeviceIdentity
from models.device_metrics import DeviceMetrics

from dataclasses import FrozenInstanceError

# Création des identités
router_identity = DeviceIdentity(
    serial_number="SN-001",
    name="Router-01",
    manufacturer="Cisco",
    device_type="Router"
)

server_identity = DeviceIdentity(
    serial_number="SN-002",
    name="Server-01",
    manufacturer="Dell",
    device_type="Server"
)

# Création des équipements avec leurs métriques
router = Device(
    identity=router_identity,
    metrics=DeviceMetrics(
        ip_address="192.168.1.1",
        is_connected=True
    )
)

server = Device(
    identity=server_identity,
    metrics=DeviceMetrics(
        ip_address="192.168.1.2",
        is_connected=True
    )
)


# Modification des métriques du serveur
server.metrics.cpu_usage = 95
server.metrics.alerts.append("CPU usage is CRITICAL")


# Inventaire et affichage
devices = [router, server]

for device in devices:

    identity = device.identity
    metrics = device.metrics

    print("=====================================")
    print(f"{identity.name} informations")
    print("=====================================\n")

    print(f"Device : {identity.name}")
    print(f"Serial number : {identity.serial_number}")
    print(f"Manufacturer : {identity.manufacturer}")
    print(f"Device type : {identity.device_type}")
    print(f"IP : {metrics.ip_address}")
    print(f"CPU : {metrics.cpu_usage}%")
    print(f"Memory : {metrics.memory_usage}%")
    print(f"Connected : {metrics.is_connected}")
    print(f"Alerts : {metrics.alerts}")

    print("\n=====================================")
    print("End")
    print("=====================================\n")


# Vérification de l'immuabilité
try:
    router.identity.name = "Router-02"

except FrozenInstanceError as error:
    print(f"Identity protection: {error}")