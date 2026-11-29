count = 0
while count <=5:
    device_name = input("Device name: ")
    device_ip = input("IP address (%): ")
    device_type = input("Device Type : ")
    device_brand = input("Device Brand : ")

    report = f"""
    ================================
    DEVICE INVENTORY REPORT
    ================================
    Device: {device_name}
    IP: {device_ip} 
    Type: {device_type} 
    Brand: {device_brand} 
    ================================
    """

    try:
        with open("device_inventory.txt", "a", encoding="utf-8") as file:
                file.write(report)
    except FileNotFoundError:
         print("Error : File not found")

    count +=1