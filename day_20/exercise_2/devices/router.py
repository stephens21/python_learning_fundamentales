class Router:
    def __init__(self, name, ip_address):
        self.name = name
        self.ip = ip_address

    def diagnostic(self):
        return f"Router {self.name} is operational"