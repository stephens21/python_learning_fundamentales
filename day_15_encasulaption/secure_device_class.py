class Device:

    def __init__(self,name, ip_address, device_type, brand, cpu_usage, memory_usage, temperature, is_online):
        self.name = name
        self.ip_address = ip_address
        self.device_type = device_type
        self.brand = brand

        self.__cpu_usage = None
        self.__memory_usage = None
        self.__temperature = None
        self.__is_online = None

        self.cpu_usage = float(cpu_usage)
        self.memory_usage = float(memory_usage)
        self.temperature = float(temperature)
        self.is_online = is_online

    @property
    def cpu_usage(self):
        return self.__cpu_usage

    @cpu_usage.setter
    def cpu_usage(self, value):
        if not 0 <= value <= 100:
            raise ValueError("Valeur Refusée")
        
        self.__cpu_usage = value

    @property
    def memory_usage(self):
        return self.__memory_usage

   
    @memory_usage.setter
    def memory_usage(self, value):
        if not 0 <= value <= 100:
            raise ValueError("Valeur Refusée")
        
        self.__memory_usage = value
        

    @property
    def temperature(self):
        return self.__temperature

    @temperature.setter
    def temperature(self, value):
        if value < 0:
            raise ValueError("Valeur incorrecte")

        self.__temperature = value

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
Device(name="Router-01", ip_address="192.168.1.1", device_type="Router", brand="Cisco", cpu_usage="40", memory_usage="60", temperature="25", is_online=True),
Device(name="Server-01", ip_address="192.168.1.10", device_type="Server", brand="Dell", cpu_usage="50", memory_usage="60", temperature="25.7", is_online=False),
Device(name="Printer-01", ip_address="192.168.1.20", device_type="Printer", brand="HP", cpu_usage="70", memory_usage="80", temperature="35.8", is_online=False)
]


try:
    for device in devices:
        device.display_information()
        
except ValueError as error:
    print("Error :", error)