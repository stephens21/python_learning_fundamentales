import asyncio

class DiagnosticManager:
    def __init__(self):
        self.condition = asyncio.Condition()
        self.start_event = asyncio.Event()
        self.lock = asyncio.Lock()
        self.device_available = False
        self.completed_diagnostics = 0

    def display_status(self):
        print(f"Device available: {self.device_available}")
        print(f"Completed diagnostics: {self.completed_diagnostics}")

    async def make_device_available(self):
        await asyncio.sleep(3)
        async with self.condition:
            self.device_available = True
            print(f"Supervisor:Device is now available!")
            self.condition.notify_all()

    async def wait_for_device(self):
        async with self.condition:
            await self.condition.wait_for(lambda:self.device_available)
            

    def authorize_diagnostics(self):
        self.start_event.set()

    async def wait_for_authorization(self):
        await self.start_event.wait()

    async def complete_diagnostic(self, worker_id):
        async with self.lock:
            self.completed_diagnostics += 1

            print(
                f"Worker-{worker_id}: "
                f"Diagnostic completed. "
                f"Total = {self.completed_diagnostics}"
            )