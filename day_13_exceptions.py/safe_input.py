
try:
    age = int(input("Enter your age:"))
    
except ValueError:
    print(f'Error : The value must be an integer')

else:
    print(f'Your age is : {age}')