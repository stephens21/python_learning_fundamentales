import asyncio
from services.diagnostic_manager import DiagnosticManager

devices = [
    ("Router-01", 2),
    ("Router-02", 4),
    ("Server-01", 1),
    ("PLC-01", 5),
    ("Switch-01", 2),
    ("Gateway-01", 4)
]
manager = DiagnosticManager()

async def run_diagnostics(devices):
        
        results = await asyncio.gather(
        *(manager.safe_diagnostic(device, duration)
        for device, duration in devices)
    )
        print("\n========== DIAGNOSTIC REPORT ==========")
        for result in results:
            print(f"{result['device']} : {result['status']}")

async def main():
    await run_diagnostics(devices)

asyncio.run(main())
