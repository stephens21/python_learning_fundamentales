from services.diagnostic_manager import DiagnosticManager
import asyncio

devices = [
    {"name": "Router-01", "response_time": 2},
    {"name": "Server-01", "response_time": 4},
    {"name": "PLC-01", "response_time": 3},
    {"name": "Camera-01", "response_time": 1},
    {"name": "Gateway-01", "response_time": 2}
]


async def main():

    manager = DiagnosticManager(max_limit=2)

    tasks = []

    async with asyncio.TaskGroup() as group:
        for device in devices:
            task = group.create_task(manager.diagnostic_device(device))
            tasks.append(task)

    results = []

    

    for completed_task in asyncio.as_completed(tasks):
        result = await completed_task
        results.append(result)
        print(f"{result['device_name']} : {result['status']}")

    print("\n========== FINAL REPORT ==========")
    print(f"Total devices diagnosed: {len(results)}")

    for result in results:
        print(
            f"{result['device_name']} : {result['status']}"
        )

asyncio.run(main())
