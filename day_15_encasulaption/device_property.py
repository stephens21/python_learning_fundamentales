class Device:

    def __init__(self, name, cpu_usage, memory_usage, temperature_usage):
        self.__cpu_usage = None
        self.__memory_usage = None
        self.__temperature_usage = None
     
        self.name= name
        self.cpu_usage = float(cpu_usage)
        self.memory_usage = float(memory_usage)
        self.temperature_usage = float(temperature_usage)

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
    def temperature_usage(self):
        return self.__temperature_usage

    @temperature_usage.setter
    def temperature_usage(self, value):
        if value < 0:
            raise ValueError("Valeur incorrecte")

        self.__temperature_usage = value


router = Device(name="Router-01", cpu_usage=50, memory_usage= 80, temperature_usage=10)

print("===========================")
print("Name :", router.name)
print("CPU usage :", router.cpu_usage)
print("RAM usage :", router.memory_usage)
print("Temperature :", router.temperature_usage)
print("============================\n")

try:
    router.cpu_usage = 100
    router.memory_usage = -75
    router.temperature_usage = 14
    print("===========================")
    print("Name :", router.name)
    print("CPU usage :", router.cpu_usage)
    print("RAM usage :", router.memory_usage)
    print("Temperature :", router.temperature_usage)
    print("============================\n")

except ValueError as error:
    print("Error :", error)




