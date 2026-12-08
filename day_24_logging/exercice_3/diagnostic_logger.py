import logging

logging.basicConfig(
    filename="diagnostic_history.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s"
    )

def diagnostic_cpu(device_name, cpu_usage):
    logging.info(f"Starting CPU diagnostic for {device_name}")
    if cpu_usage >= 90:
        logging.critical(f"{device_name} CPU usage is CRITICAL at {cpu_usage}%")
        return f"CRITICAL"
    elif cpu_usage >= 70:
        logging.warning(f"{device_name} CPU usage is WARNING at {cpu_usage}%")
        return f"WARNING"
    else:
        logging.info(f"{device_name} CPU usage is NORMAL at {cpu_usage}%")
        return f"NORMAL"

result1 = diagnostic_cpu("Router-01", 45)
result2 = diagnostic_cpu("Server-01", 75)
result3 = diagnostic_cpu("PLC-01", 95)

print(f'==========================================================\n')
print(f"CPU diagnostic result for  {result1}\n")
print(f"CPU diagnostic result for{result2}\n")
print(f"CPU diagnostic result for  {result3}\n")
print(f'==========================================================')