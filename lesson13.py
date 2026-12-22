import json
name = input("enter name: ")
email = input("enter email: ")
age = int(input("enter age: "))

user = {
    "name": name,
    "email": email,
    "age": age
}
with open("users.json", "w") as file:
    json.dump(user, file, indent=4)
with open("users.json", "r") as file:
    loaded_data = json.load(file)
print("\n--- user information---")
print(f"name: {loaded_data['name']}")
print(f"email: {loaded_data['email']}")
print(f"age: {loaded_data['age']}")
print(loaded_data)