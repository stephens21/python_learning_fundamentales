from devices import router, server
import diagnostic_tools as tools

router_1 = router.Router(name="Router-01", ip_address="192.168.1.1")
print(router_1.diagnostic())
server_1 = server.Server(name="Server-01", ip_address="192.168.1.2", cpu_usage=75, memory_usage=80)
print(server_1.diagnostic())


cpu_usage = float(input("Enter CPU usage percentage: "))
memory_usage = float(input("Enter memory usage percentage: "))

cpu_resut = tools.diagnostic_cpu(cpu_usage)
memory_result = tools.diagnostic_memory(memory_usage)

print(f"CPU Diagnostic Result: {cpu_resut}")
print(f"Memory Diagnostic Result: {memory_result}")
