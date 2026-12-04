class Server:
    def __init__(self, name, ip_address, cpu_usage, memory_usage):
        self.name = name
        self.ip_address = ip_address
        self.cpu_usage = cpu_usage
        self.memory_usage = memory_usage

    def diagnostic(self):
        return f"Server {self.name} is operational with CPU usage at {self.cpu_usage}% and memory usage at {self.memory_usage}%."