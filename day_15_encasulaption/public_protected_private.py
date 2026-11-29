class Device:

    def __init__(self, name, ip_address, serial_number):
        self.name = name
        self._ip_address = ip_address
        self.__serial_number = serial_number

    
    def get_serial_number(self):
        return self.__serial_number




router = Device(name="Router-01", ip_address="192.168.1.1", serial_number="6.D.XP.257.Z")

print("Name :", router.name)
print("IP :", router._ip_address)
print("Serial Number:", router.get_serial_number())

print("===============================")
print("Serial Number second Test :", router.__serial_number)



