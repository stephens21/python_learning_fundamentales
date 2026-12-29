import asyncio
from services.diagnostic_manager import DiagnosticManager
import time

devices = [
    ("Router-01", 2),
    ("Router-02", 5),
    ("Server-01", 3),
    ("PLC-01", 6),
    ("Switch-01", 1),
    ("Gateway-01", 4),
    ("Camera-01", 2),
    ("Sensor-01", 7),
    ("Firewall-01", 3),
    ("AccessPoint-01", 5)
]
manager = DiagnosticManager()



async def run_diagnostics(devices):
        success_count = 0
        timeout_count = 0
        start_time = time.perf_counter()
        
        results = await asyncio.gather(
        *(manager.safe_diagnostic(device, duration)
        for device, duration in devices)
    )
        end_time = time.perf_counter()
        total_duration = end_time - start_time
        print("========================================")
        print("\tDIAGNOSTIC REPORT")
        print("=========================================")
        for result in results:
            if(result['status'] == "SUCCESS"):
                 success_count += 1
            else:
                 timeout_count += 1
            print(f"{result['device']}  {result['status']}")
        print("=========================================")
        print(f"Total devices : {len(devices)}")
        print(f"Successful    : {success_count}")
        print(f"Timeouts      : {timeout_count}")
        print(f"Total duration: {total_duration:.2f} seconds")

async def main():
    await run_diagnostics(devices)

asyncio.run(main())
