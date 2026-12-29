import asyncio

class DiagnosticManager:
    def __init__(self):
        self.semaphore = asyncio.Semaphore(2)
        self.timeout = 3
        
    async def diagnostic_device(self,device, duration):
      
        print(f"Starting {device} diagnostic")
        await asyncio.sleep(duration)
        print(f"Completed {device} diagnostic")
        return {
            "device": device,
            "status": "SUCCESS"
        }

    async def safe_diagnostic(self, device, duration):
        async with self.semaphore:
            try:
                       
                result = await asyncio.wait_for(self.diagnostic_device(device, duration), timeout=self.timeout)
                return result
                
            
            except asyncio.TimeoutError:
                print(f"{device}:Diagnostic timeout!")
                return {
                        "device": device,
                        "status": "TIMEOUT"
                    }

