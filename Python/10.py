username = input("Enter your name: ")

with open("username.txt", "w", encoding="utf-8") as f:
    f.write(username)

print("Name successfully saved!")

with open("username.txt", "r", encoding="utf-8") as f:
    saved_name = f.read().strip()

print(f"Saved name: {saved_name}")
print(f"Welcome back {saved_name}! ")