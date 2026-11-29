class Device:

    def __init__(self, name, ip_address, brand):
        self.name = name
        self.ip_address = ip_address
        self.brand = brand

    def connect(self):
        print(self.name, "is connected")


class Router(Device):
    pass

router = Router(name="Router-01", ip_address="192.168.1.1", brand="Cisco")

print(router.name)
print(router.ip_address)
print(router.brand)