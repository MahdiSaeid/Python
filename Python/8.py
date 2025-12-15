from datetime import datetime

now = datetime.now()

with open("log.txt", "w", encoding="utf-8") as file:
    file.write(str(now))

print("Date and time saved to log.txt")