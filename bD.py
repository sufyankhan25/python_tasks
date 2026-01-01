# Task #1: Bonus Distribution

employees = {
    "Alice": 5,
    "Bob": 4,
    "Charlie": 3,
    "David": 2,
    "Eve": 5
}

for name, rating in employees.items():
    if rating == 5:
        bonus = 1000
    elif rating == 4:
        bonus = 750
    elif rating == 3:
        bonus = 500
    else:
        bonus = 0

    print(f"{name} has a rating of {rating} and will receive a bonus of ${bonus}.")
