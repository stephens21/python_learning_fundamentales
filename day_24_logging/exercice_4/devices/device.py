class Device:
    def __init__(self, name, ip_address, cpu_usage, memory_usage):
        self.name = name
        self.ip_address = ip_address
        self.cpu_usage = cpu_usage
        self.memory_usage = memory_usage
  

    def diagnostic_cpu(self, cpu_usage):
        if cpu_usage >= 90:
            return f"CRITICAL"
        elif cpu_usage >= 70:
            return f"WARNING"
        else:
            return f"NORMAL"

    def diagnostic_memory(self, memory_usage):
        if memory_usage >= 90:
            return f"CRITICAL"
        elif memory_usage >= 75:
            return f"WARNING"
        else:
            return f"NORMAL"


    def diagnostic(self):
        cpu= self.diagnostic_cpu(self.cpu_usage)
        memory = self.diagnostic_memory(self.memory_usage)
        
        return {
        "cpu": cpu,
        "memory": memory
        }