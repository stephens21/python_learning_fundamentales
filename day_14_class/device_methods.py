class Device:

    def __init__(self, name, ip_address):
        self.name = name
        self.ip_address = ip_address
        self.is_online = False

    def connect(self):
        self.is_online = True

    def disconnect(self):
        self.is_online = False 

    def display_status(self):
        print("Name:", self.name)
        print("IsOnline", self.is_online)

router = Device(name="Router-01", ip_address="192.168.1.1")
router.connect()
server = Device(name="Server-01", ip_address="192.168.1.10")
server.disconnect()

print(router.display_status())
print(server.display_status())
        