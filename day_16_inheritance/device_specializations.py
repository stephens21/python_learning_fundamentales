class Device:

    def __init__(self, name, ip_address, brand):
        self.name = name
        self.ip_address = ip_address
        self.brand = brand

    def connect(self):
        print(self.name, "is connected")

    def disconnect(self):
        print(self.name, "is disconnected")

    def display_information(self):
        print("Name :", self.name)
        print("IP :", self.ip_address)
        print("Brand :", self.brand)

class Router(Device):
    def __init__(self, name, ip_address, brand, number_of_ports, routing_protocol):
        super().__init__(name, ip_address, brand)
        self.number_of_ports = number_of_ports
        self.routing_protocol = routing_protocol

    def display_information(self):
        super().display_information()
        print("Ports :", self.number_of_ports)
        print("Protocol :", self.routing_protocol)

class Server(Device):
    def __init__(self, name, ip_address, brand, operating_system, ram_capacity):
        super().__init__(name, ip_address, brand)
        self.operating_system = operating_system
        self.ram_capacity = ram_capacity

    def display_information(self):
        super().display_information()
        print("Operation System :", self.operating_system)
        print("RAM Capacity :", self.ram_capacity)

class Printer(Device):
    def __init__(self, name, ip_address, brand, color_printing, paper_capacity):
        super().__init__(name, ip_address, brand)
        self.color_printing = color_printing
        self.paper_capacity = paper_capacity

    def display_information(self):
        super().display_information()
        print("Color Printing :", self.color_printing)
        print("Paper Capacity :", self.paper_capacity)


router = Router(name="Router-01", ip_address="192.168.1.1", brand="Cisco", number_of_ports=24, routing_protocol="OSPF")
router.display_information()

server = Server(name="Server-01", ip_address="192.168.1.2", brand="Dell", operating_system="Linux", ram_capacity=40)
server.display_information()

printer = Printer(name="Printer-01", ip_address="192.168.1.2", brand="HP", color_printing=True, paper_capacity=40)
printer.display_information()


