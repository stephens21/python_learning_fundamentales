
device_name = input("Device name: ")
ip_address = input("Device IP: ")
cpu = input("CPU usage (%): ")

try:
    cpu_usage = float(cpu)

except ValueError:
    print("Invalid CPU")

else:
    if 0 <= cpu_usage <= 100:
        print(f"CPU Usage : {cpu_usage}%")
    else:
        raise ValueError("CPU must be between 0 and 100.")




    