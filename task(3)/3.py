grade_score= [85, 90, 78, 92, 88, 76, 95, 89]

grade_score.append(80)
grade_score.sort()
highest_grade = max(grade_score)
grade_score.remove(76)
count = sum(1 for g in grade_score if g > 85)

print(" Grades List:", grade_score)
print("Highest Grade:", highest_grade)
print("Number of students scoring above 85:", count)
