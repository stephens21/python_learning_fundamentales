class Device:

    def __init__(self, name, ip_address, brand, is_online):
        self.name = name
        self.ip_address = ip_address
        self.brand = brand
        self.__is_online = None
        self.is_online = is_online

    @property
    def is_online(self):
        return self.__is_online

    @is_online.setter
    def is_online(self, value):
        if not isinstance(value, bool):
            raise ValueError("is_online must be a boolean.")

        self.__is_online = value


    def connect(self):
        self.__is_online = True

    def disconnect(self):
        self.__is_online = False

    def display_information(self):
        print("Name :", self.name)
        print("IP :", self.ip_address)
        print("Brand :", self.brand)
        print("Device online status", self.is_online)


class NetworkDevice(Device):
    def __init__(self, name, ip_address, brand, is_online, number_of_ports, network_protocol):
        super().__init__(name, ip_address, brand, is_online)
        self.number_of_ports = number_of_ports
        self.network_protocol = network_protocol

    def display_network_information(self):
        super().display_information()
        print("Ports :", self.number_of_ports)
        print("Protocol :", self.network_protocol)

class Server(Device):
    def __init__(self, name, ip_address, brand, is_online, operating_system, cpu_usage, memory_usage):
        super().__init__(name, ip_address, brand, is_online)
        self.operating_system = operating_system
        self.cpu_usage = cpu_usage
        self.memory_usage = memory_usage

    def diagnostic_cpu(self):
        if self.cpu_usage >= 90:
            return "CRITICAL"
        elif self.cpu_usage >= 70:
            return "WARNING"
        else:
            return "NORMAL"


    def diagnostic_memory(self):
        if self.memory_usage >= 90:
            return "CRITICAL"
        elif self.memory_usage >= 70:
            return "WARNING"
        else:
            return "NORMAL"

router = NetworkDevice(name="Router-01", ip_address="192.168.1.1", brand="Cisco", number_of_ports=24, network_protocol="OSPF", is_online=True)
router.display_network_information()


server = Server(name="Server-01", ip_address="192.168.1.2", brand="Dell", operating_system="Linux", cpu_usage=40, memory_usage=80, is_online=True)
server.display_information()

switch = NetworkDevice(name="Switch-01", ip_address="192.168.1.2", brand="HP", number_of_ports=4, network_protocol="RIP", is_online=False)
switch.display_network_information()

router.connect()
router.disconnect()

server.connect()
server.disconnect()

switch.connect()
switch.disconnect()

server.diagnostic_cpu()
server.diagnostic_memory()

print(isinstance(router, NetworkDevice))
print(isinstance(router, Device))

print(isinstance(server, Server))
print(isinstance(server, Device))

print(isinstance(switch, NetworkDevice))
print(isinstance(switch, Device))