# import os

# directory = "C:/Users/shalin/Documents/software-engineering-roadmap"

# contents = os.listdir(directory)

# for item in contents:
#     print(item)



# import os

# directory = "C:/Users/shalin/Documents/software-engineering-roadmap"

# with os.scandir(directory) as entries:
#     for entry in entries:
#         if entry.is_file():
#             print("File:", entry.name)
#         elif entry.is_dir():
#             print("Folder:", entry.name)



import os

directory = "C:/Users/shalin/Documents/software-engineering-roadmap "

for root, dirs, files in os.walk(directory):
    print("Current directory:", root)

    for folder in dirs:
        print("Folder:", folder)

    for file in files:
        print("File:", file)