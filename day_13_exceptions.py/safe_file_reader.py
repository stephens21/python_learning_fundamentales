file_name = input("Entrez le nom du fichier : ")

try:
    with open(file_name, "r", encoding="utf-8") as file:
        contents = file.read()
        print(contents)
except FileNotFoundError :
    print("Error : File not found")

finally:
    print("Diagnostic Terminated")
   
    
    