class Device:

    def __init__(self, name, cpu_usage):
        self.name= name
        self.__cpu_usage = cpu_usage

    def get_cpu_usage(self):
        return self.__cpu_usage

    def set_cpu_usage(self, value):
        if not 0 <= value <= 100:
            raise ValueError("Valeur Refusée")
        
        self.__cpu_usage = value
        
        

router = Device(name="Router-01", cpu_usage=45)

test_cpu_usages = [75, 100, 150, -10]

for item in test_cpu_usages:
    try:
        router.set_cpu_usage(item)
        print("===========================")
        print("Name :", router.name)
        print("CPU usage :", router.get_cpu_usage())
        print("============================\n")
    except ValueError as error:
        print("Error :", error)



