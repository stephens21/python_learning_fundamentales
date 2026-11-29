class Device:

    def __init__(self,name, ip_address, device_type, brand):
        self.name = name
        self.ip_address = ip_address
        self.device_type = device_type
        self.brand = brand
        
    def display_information(self):
        print("Device:", self.name)
        print("IP:", self.ip_address)
        print("Type:", self.device_type)
        print("Brand;", self.brand)

    

router = Device(name="Router-01", ip_address="192.168.1.1", device_type="Router", brand="Cisco")
server = Device(name="Server-01", ip_address="192.168.1.10", device_type="Server", brand="Dell")
printer= Device(name="Printer-01", ip_address="192.168.1.20", device_type="Printer", brand="HP")

print(router.display_information())
print(server.display_information())
print(printer.display_information())