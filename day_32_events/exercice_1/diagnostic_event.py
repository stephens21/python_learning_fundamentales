import asyncio

async def diagnostic_worker(worker_id, event):
    print(f"Worker-{worker_id}: Waiting for authorization...")

    await event.wait()

    print(f"Worker-{worker_id}: Starting diagnostic!")

    await asyncio.sleep(2)

    print(f"Worker-{worker_id}: Diagnostic completed!")

async def main():
    start_event = asyncio.Event()

    workers = [asyncio.create_task(diagnostic_worker(worker_id, start_event)) for worker_id in range(1,5)]
    print("Supervisor: Preparing diagnostic system...")

    await asyncio.sleep(5)

    print("Supervisor: Authorization granted!")

    start_event.set()

    await asyncio.gather(*workers)

asyncio.run(main())