class Device:

    def __init__(self, name, ip_address, brand):
        self.name = name
        self.ip_address = ip_address
        self.brand = brand

    def connect(self):
        print(self.name, "is connected")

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

router_1 = Router(name="Router-01", ip_address="192.168.1.1", brand="Cisco", number_of_ports=24, routing_protocol="OSPF")
router_1.display_information()
router_2 = Router(name="Router-02", ip_address="192.168.1.2", brand="Mikrotik", number_of_ports=8, routing_protocol="RIP")
router_2.display_information()


