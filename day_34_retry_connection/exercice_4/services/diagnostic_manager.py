import asyncio

class DiagnosticManager:
    def __init__(self):
        self.max_attempts = 4

    async def connect_device(self, device, success_attempt):
        for attempt in range(1,self.max_attempts+1):
                try:
                    print(f"{device} attempt {attempt}")
                    
                    if attempt < success_attempt:
                        raise ConnectionError("Connection failed!")
                    print(f"{device} connected successfully!\n")
                    return { 'device': device, 'status': True}
                except ConnectionError as error:
                    print(f"{device} : {error}")
                    if attempt < self.max_attempts:
                        delay = 1 * (2 **(attempt - 1))
                        print(f"Retrying in {delay} seconds...")
                        await asyncio.sleep(delay)
        
        return { 'device': device, 'status': False}

    async def run_diagnostics(self,devices):
         results = await asyncio.gather(*(self.connect_device(device[0], device[1]) for device in devices))
         print("========================================")
         print("\t DIAGNOSTIC REPORTS \t")
         print("========================================\n")
         for result in results:
               
               print(f"{result['device']} Connection status : {result['status']}")