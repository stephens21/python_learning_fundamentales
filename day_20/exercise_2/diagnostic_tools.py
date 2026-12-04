
def diagnostic_cpu(cpu_usage):
    if cpu_usage >= 90:
        return "CRITICAL"
    elif cpu_usage >= 70:
        return "WARNING"
    else:
        return "NORMAL"

def diagnostic_memory(memory_usage):
    if memory_usage >= 90:
        return "CRITICAL"
    elif memory_usage >= 70:
        return "WARNING"
    else:
        return "NORMAL"

if __name__ == "__main__":
    cpu_usage = 75
    memory_usage = 80

    cpu_status = diagnostic_cpu(cpu_usage)
    memory_status = diagnostic_memory(memory_usage)

    print(f"CPU {cpu_status} - RAM {memory_status}")