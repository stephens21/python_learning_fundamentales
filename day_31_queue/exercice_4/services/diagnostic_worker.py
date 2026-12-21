import asyncio


STOP_SIGNAL = None
async def diagnostic_worker(manager, worker_id):
    
    while True:
        device = await manager.get_device()
        if device is STOP_SIGNAL:
            manager.task_done()
            print("Consumer stopped!")
            break
            
        try:
            print(f"Worker-{worker_id}: Processing {device}")
                            
            await asyncio.sleep(2)

            result = {
                "name": device['name'],
                "status": "NORMAL",
                "worker_id": worker_id
            }
            manager.results.append(result)
        
            print(f"Worker-{worker_id}: Completed {device}")
        finally:
            manager.task_done()
         