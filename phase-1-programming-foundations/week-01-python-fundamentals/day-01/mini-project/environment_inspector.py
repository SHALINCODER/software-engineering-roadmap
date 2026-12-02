import sys, os

print('''================================
     PYTHON ENVIRONMENT REPORT
================================''')


print(f'Python Version: {sys.version}')
print(f'Python Executable: {sys.executable}')
print(f'Current Directory: {os.getcwd()}')
print(f'Operating System: {sys.platform}')



print("Files in Current Directory:")
items = os.listdir()

for num, item in enumerate(items, start=1):
    print(f"{num}. {item}")


folder_exists = os.path.exists(".venv")
print(folder_exists)



print('''================================
       REPORT COMPLETED
================================''')