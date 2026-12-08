
def validate_cpu(cpu_usage):

    cpu_usage = float(cpu_usage)
    if cpu_usage <0 or cpu_usage > 100:
        raise ValueError("CPU must be between 0 and 100")

    return True



tests =  [45, 95, -10, 105, "invalid"]

for item in tests:
    try:
        print(f"Item {item}")
        result = validate_cpu(item)
        print(f"Validation result : {result}")
        
    except ValueError as error:
        print(f"Error occur with message:{error}")

    except TypeError as error:
        print(f"Data type error : {error}")
         

