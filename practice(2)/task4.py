courses = {
    "Data Structures": {"Alice": 85, "Bob": 90, "Charlie": 75},
    "Algorithms": {"Alice": 95, "Dave": 88},
    "Machine Learning": {"Bob": 82, "Eve": 91, "Frank": 78}
}

courses["Data Structures"]["Alice"] = 90
courses["Data Structures"].pop("Charlie", None)

courses["Web Development"] = {"Grace": 92, "Henry": 85}

if "Algorithms" in courses:
    if "Bob" not in courses["Algorithms"]:
        courses["Algorithms"]["Bob"] = 80
else:
    courses["Algorithms"] = {"Bob": 80}

courses.pop("Machine Learning", None)

data_structures = courses.get("Data Structures")
if data_structures:
    avg = sum(data_structures.values()) / len(data_structures)
    print(f"Average grade for Data Structures: {avg}")
else:
    print("Data Structures course not found.")

print("\nUpdated Courses:")
for course, students in courses.items():
    print(f"{course}: {students}")
