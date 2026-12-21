import asyncio



class DiagnosticManager:
    def __init__(self, max_limit):
        self.semaphore = asyncio.Semaphore(max_limit)
    

    
    async def diagnostic_device(self, device):
  
        async with self.semaphore:
            print(f"Starting diagnosis : {device['name']}")
            await asyncio.sleep(device['response_time'])
            print(f"{device['name']} diagnosis completed.")

        return {
            "device_name": device['name'],
            "response_time": device['response_time'],
            "status": "NORMAL"
        }
