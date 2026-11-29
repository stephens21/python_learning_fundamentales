
try:
    with open("device_inventory.txt", "r") as file:
        content = file.read()
        print(content)
        
except FileNotFoundError:
    print("Error: File not found")
print("\n")
print("==========================\n")
try:
    file = open("device_inventory.txt", "r")
    lines = file.readlines()
    for line in lines:
        print(line.strip())

except FileNotFoundError:
    print("Error: File not found")

