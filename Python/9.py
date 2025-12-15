import time

print("برای توقف Ctrl + C را بزنید")

try:
    while True:
        print("برنامه در حال اجرا ")
        time.sleep(1)
except KeyboardInterrupt:
    print("برنامه متوقف شد")