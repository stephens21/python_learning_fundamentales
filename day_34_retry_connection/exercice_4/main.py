import asyncio
from services.diagnostic_manager import DiagnosticManager

manager = DiagnosticManager()
devices = [
        ('Router-01',3), ('Server-01', 2), ('PLC-01', 4), ('Switch-01', 1)
    ]

async def main():
    await manager.run_diagnostics(devices)

asyncio.run(main())