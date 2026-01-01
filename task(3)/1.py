attendance_list = []

print("Enter student names .")
print("Type done\n")

while True:
    name = input("Enter student name  ").strip()
    if name.lower() == 'done':
        break
    if name in attendance_list:
        attendance_list.remove(name)
        print(f"{name} was removed from the attendance list .")
    else:
        attendance_list.append(name)
        print(f"{name} added to the attendance list.")

print("\nFinal Attendance List:")
if attendance_list:
    for student in attendance_list:
        print("-", student)
else:
    print("No students were marked as present.")
