import os

ENTRY = 'Your session has expired. For your security, please re-enter the password you just typed, the code we just sent, and your will to live.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
