class Device:

    def __init__(self,name, ip_address, device_type, brand, cpu_usage, memory_usage, temperature, is_online):
        self.name = name
        self.ip_address = ip_address
        self.device_type = device_type
        self.brand = brand
        self.cpu_usage = float(cpu_usage)
        self.memory_usage = float(memory_usage)
        self.temperature = float(temperature)
        self.is_online = is_online

    def connect(self):
        self.is_online = True

    def disconnect(self):
        self.is_online = False

    def display_information(self):

        print("==============================")
        print("DEVICE DIAGNOSTIC REPORT")
        print("==============================")

        print("Device:", self.name)
        print("IP:", self.ip_address)
        print("Type:", self.device_type)
        print("Brand:", self.brand)
        print("CPU:", self.cpu_usage, "%")
        print("CPU Status:", self.diagnostic_cpu())
        print("RAM:", self.memory_usage, "%")
        print("RAM Status:", self.diagnostic_memory())
        print("Temperature:", self.temperature, "°C")
        print("Temperature Status:", self.diagnostic_temperature())
        print("Online:", self.is_online)

        print("==============================")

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


    def diagnostic_temperature(self):
        if self.temperature >= 70:
            return "CRITICAL"
        elif self.temperature >= 50:
            return "WARNING"
        else:
            return "NORMAL"



devices = [
Device(name="Router-01", ip_address="192.168.1.1", device_type="Router", brand="Cisco", cpu_usage="40", memory_usage="60", temperature="25", is_online="True"),
Device(name="Server-01", ip_address="192.168.1.10", device_type="Server", brand="Dell", cpu_usage="50", memory_usage="60", temperature="25.7", is_online="False"),
Device(name="Printer-01", ip_address="192.168.1.20", device_type="Printer", brand="HP", cpu_usage="70", memory_usage="80", temperature="35.8", is_online="False")
]


try:
    for device in devices:
        print("=====================\n")
        print(device.display_information())
        print("=====================\n")
except ValueError:
    print("An error occured")