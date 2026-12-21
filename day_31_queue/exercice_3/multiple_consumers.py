import asyncio

WORKER_COUNT = 3
STOP_SIGNAL = None

async def producer(queue):
    devices = [
            "Router-01",
            "Server-01",
            "PLC-01",
            "Camera-01",
            "Gateway-01"
        ]
    for device in devices:
        await queue.put(device)
        print(f"PRODUCER : {device} added to queue")

    for _ in range(WORKER_COUNT):
        await queue.put(STOP_SIGNAL)



async def consumer(queue, worker_id):
    while True:
        device = await queue.get()
        if device is STOP_SIGNAL:
            queue.task_done()
            print("Consumer stopped!")
            break
        try:
                print(f"Worker-{worker_id}: Processing {device}")
        
                await asyncio.sleep(3)
        
                print(f"Worker-{worker_id}: Completed {device}")
        
        finally:
            queue.task_done()
        


async def main():
    queue = asyncio.Queue()

    producer_task = asyncio.create_task(producer(queue))

    workers = [
        asyncio.create_task(consumer(queue, worker_id))
        for worker_id in range(1, WORKER_COUNT + 1)
    ]

    await producer_task

    await queue.join()

    await asyncio.gather(*workers)

    print("All workers stopped!")
    print("All diagnostic requests processed!")
    
    

asyncio.run(main())