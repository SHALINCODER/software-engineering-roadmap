total_seconds = int(input("Enter the Total Seconds: "))

hours = total_seconds // 3600

remaining_seconds = total_seconds % 3600

mins = remaining_seconds // 60

seconds = remaining_seconds % 60

print(f"{hours} hours, {mins} minutes and {seconds} seconds")