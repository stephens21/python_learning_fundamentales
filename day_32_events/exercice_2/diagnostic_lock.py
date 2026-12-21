import asyncio

completed_diagnostics = 0
lock = asyncio.Lock()

async def diagnostic_worker(worker_id):
    global completed_diagnostics
    await asyncio.sleep(2)
    async with lock:
        completed_diagnostics += 1
        print(
            f"Worker-{worker_id} :"
            f"Diagnostics Completed = {completed_diagnostics}"
            )

async def main():
    workers = [
        asyncio.create_task(diagnostic_worker(i))
        for i in range(1, 4)
    ]

    await asyncio.gather(*workers)

    print("\nFinal diagnostic count:", completed_diagnostics)

asyncio.run(main())