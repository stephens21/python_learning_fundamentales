def diagnostic_cpu(cpu):
    if cpu >= 90:
        return "CRITICAL"
    elif cpu >= 70:
        return "WARNING"
    else:
        return "NORMAL"


def diagnostic_memory(memory):
    if memory >= 90:
        return "CRITICAL"
    elif memory >= 70:
        return "WARNING"
    else:
        return "NORMAL"


def diagnostic_temperature(temperature):
    if temperature >= 70:
        return "CRITICAL"
    elif temperature >= 50:
        return "WARNING"
    else:
        return "NORMAL"


device_name = input("Device name: ")
cpu = input("CPU usage (%): ")
memory = input("RAM usage (%) : ")
temperature = input("TEMPERATURE usage (°C) : ")

try:
    cpu_usage = float(cpu)

except ValueError:
    print("Invalid CPU")

else:
    if 0 <= cpu_usage <= 100:
        print(f"CPU Usage : {cpu_usage}%")
    else:
        raise ValueError("CPU must be between 0 and 100")

try:
    memory_usage = float(memory)

except ValueError:
    print("Invalid Memory")

else:
    if 0 <= memory_usage <= 100:
        print(f"RAM Usage : {memory_usage}%")
    else:
        raise ValueError("RAM must be between 0 and 100")


try:
    temperature_usage = float(temperature)

except ValueError:
    print("Invalid Temperature")

else:
    if 0 <= temperature_usage <= 100:
        print(f"Temperature Usage : {temperature_usage}°C")
    else:
        raise ValueError("Temperature must be between 0 and 100")

report = f"""
    ================================\n
    DEVICE DIAGNOSTIC REPORT\n
    ================================\n
    Device: {device_name}\n
    CPU: {diagnostic_cpu(cpu_usage)} - {cpu_usage}%\n 
    RAM: {diagnostic_memory(memory_usage)} - {memory_usage}%\n 
    Temperature: {diagnostic_temperature(temperature_usage)} - {temperature_usage}°C\n 
    ================================\n
    """

try:
    with open("diagnostic_history.txt", "a", encoding="utf-8") as file:
        file.write(report)
except FileNotFoundError:
    print("Error : File not found")