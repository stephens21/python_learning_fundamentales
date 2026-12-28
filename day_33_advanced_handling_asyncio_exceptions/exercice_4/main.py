from services.diagnostic_manager import DiagnosticManager
import asyncio

manager = DiagnosticManager()
devices = [
    "Router-01",
    "Server-01",
    "PLC-01",
    "Switch-01",
    "Camera-01"
]

async def main():
    await manager.run_diagnostics(devices)
    manager.display_report()

asyncio.run(main())