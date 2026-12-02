import os

print(os.getcwd())


for item in os.listdir():
    print(item)


# print(os.listdir())

file_exists = os.path.exists(".venv")

print(file_exists)