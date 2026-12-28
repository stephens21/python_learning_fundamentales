import asyncio

class DiagnosticManager:
    def __init__(self):
        self.results = []
        self.errors = []

    
    async def diagnostic_device(self, device):
        print(f"{device} : Diagnostic started!")
        await asyncio.sleep(2)
        if device == "Server-01":
            raise ConnectionError("Connection lost")
        if device == "PLC-01":
            raise ValueError("Invalide device data!")
        if device == "Camera-01":
            raise TimeoutError("Diagnostic timeout")

        print(f"{device} : Diagnostic completed!")
        return {
            'name': device,
            'status': "NORMAL"
        }

    async def run_diagnostics(self, devices):
        results = await asyncio.gather(*(self.diagnostic_device(device) for device in devices),
                                              return_exceptions=True)
        for result in results:
                if isinstance(result, Exception):
                    self.errors.append(result)
                else:
                    self.results.append(result)


    def display_report(self):
        print("========================================")
        print("\t DIAGNOSTIC REPORTS \t")
        print("========================================\n")
        print(f"Success Diagnostics count:{len(self.results)}")
        print(f"Failure equipments count : {len(self.errors)}")
        print("\n")
        print("========================================\n")
        print("SUCCESS DIAGNOSTICS DETAILS")
        for result in self.results:
            print(f"{result['name']}: {result['status']}")
        print("\n")
        print("========================================\n")
        print("FAILURE EXCEPTION DETAILS")
        for error in self.errors:
            print(f"{error}")

