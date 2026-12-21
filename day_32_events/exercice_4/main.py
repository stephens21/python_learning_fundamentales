from services.diagnostic_manager import DiagnosticManager
import asyncio


async def diagnostic_worker(manager, worker_id):
    print(f"Worker-{worker_id}: Waiting for device...")

    await manager.wait_for_device()
    print(f"Worker-{worker_id}: Device is available!")

    print(f"Worker-{worker_id}: Waiting for authorization...")
    await manager.wait_for_authorization()

    print(f"Worker-{worker_id}: Authorization received!")
    await manager.complete_diagnostic(worker_id)


async def supervisor(manager):
    await manager.make_device_available()

    await asyncio.sleep(2)

    print("Supervisor: Diagnostics authorized!")
    manager.authorize_diagnostics()



async def main():
    manager = DiagnosticManager()
    
    workers = [asyncio.create_task(diagnostic_worker(manager, worker_id)) for worker_id in range(1,4)]
    supervisor_task = asyncio.create_task(supervisor(manager))

    await asyncio.gather(*workers, supervisor_task)

    manager.display_status()
    

asyncio.run(main())