
class Device:
    def __init__(self, name, ip_address, brand):
        self.name = name
        self.ip_address = ip_address
        self.brand = brand

    def display_device(self):
        return f"Device Name: {self.name}, IP Address: {self.ip_address}, Brand: {self.brand}"