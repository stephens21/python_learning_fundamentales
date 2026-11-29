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
    elif memory >= 75:
        return "WARNING"
    else:
        return "NORMAL"


def diagnostic_temperature(temperature):
    if temperature >= 80:
        return "CRITICAL"
    elif temperature >= 65:
        return "WARNING"
    else:
        return "NORMAL"

count = 0

while count <= 10:

    device_name = input("Device name: ")
    cpu = float(input("CPU usage (%): "))
    memory = float(input("RAM usage (%): "))
    temperature = float(input("Temperature (°C): "))

    cpu_usage = diagnostic_cpu(cpu)
    memory_usage = diagnostic_memory(memory)
    temperature_usage = diagnostic_temperature(temperature)

    report = f"""
    ================================
    DEVICE DIAGNOSTIC REPORT
    ================================
    Device: {device_name}
    CPU: {cpu_usage} ({cpu}%) 
    MEMORY: {memory_usage} ({memory}) 
    TEMPERATURE: {temperature_usage} ({temperature}°C) 
    ================================\n
    """
    print(report)

    try:
        with open("diagnostic_history.txt", "a", encoding="utf-8") as file:
            file.write(report)
    except FileNotFoundError:
        print("Error : File not found")

    count += 1