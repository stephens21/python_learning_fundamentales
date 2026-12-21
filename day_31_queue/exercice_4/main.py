import asyncio
from services.diagnostic_queue import DiagnosticQueueManager
from services.diagnostic_worker import diagnostic_worker

WORKER_COUNT = 3
STOP_SIGNAL = None

devices = [
    {"name": "Router-01", "ip_address": "192.168.1.1"},
    {"name": "Server-01", "ip_address": "192.168.1.10"},
    {"name": "PLC-01", "ip_address": "192.168.1.20"},
    {"name": "Camera-01", "ip_address": "192.168.1.30"},
    {"name": "Gateway-01", "ip_address": "192.168.1.40"}
]

async def main():
    manager = DiagnosticQueueManager()
    for device in devices:
        await manager.add_device(device)

    workers = [asyncio.create_task(diagnostic_worker(manager, worker_id)) for worker_id in range(1, WORKER_COUNT + 1)]
    
    for _ in range(WORKER_COUNT):
        await manager.add_device(STOP_SIGNAL)

    await manager.wait_completion()

    await asyncio.gather(*workers)
    print("\n===== FINAL DIAGNOSTIC REPORT =====")
    for result in manager.results:
        print(result)

    print(f"Total devices: {len(manager.results)}")
    print(f"Workers: {WORKER_COUNT}")
        
        



asyncio.run(main())