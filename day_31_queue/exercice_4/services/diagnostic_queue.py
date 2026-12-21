import asyncio
STOP_SIGNAL = None
class DiagnosticQueueManager:
    def __init__(self):
        self.queue = asyncio.Queue()
        self.results = []

    async def add_device(self, device):
        await self.queue.put(device)
        print(f"{device} succesfully added!")


    async def get_device(self):
        device = await self.queue.get()
                    
        return device

    def task_done(self):
        self.queue.task_done()
            

        

    async def wait_completion(self):
        await self.queue.join()
        print("All diagnostic requests processed!")
         
        