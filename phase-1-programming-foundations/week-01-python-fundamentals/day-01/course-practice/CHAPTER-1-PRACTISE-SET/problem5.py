import os  # Import the os module to interact with the operating system

# Specify the directory whose contents you want to explore
directory = "C:/Users/shalin/Documents/software-engineering-roadmap "

# Walk through the directory and all its subdirectories
for root, dirs, files in os.walk(directory):

    # Print the current directory path
    print("Current directory:", root)

    # Loop through all folders in the current directory
    for folder in dirs:
        print("Folder:", folder)

    # Loop through all files in the current directory
    for file in files:
        print("File:", file)