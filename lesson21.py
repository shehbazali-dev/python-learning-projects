name = input("enter your name: ")
phone = input("enter phone: ")

with open("sheh.txt", "a") as file:
    file.write(f"{name} - {phone} \n")

print("contact saved!")

with open("sheh.txt", "r") as file:
    print(file.read())