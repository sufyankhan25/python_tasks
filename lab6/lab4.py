def calculate_final_grade(assignments, quizzes, exams):
    assignment_weight = 0.40
    quiz_weight = 0.20
    exam_weight = 0.40

    final_grade = (assignments * assignment_weight) + \
                  (quizzes * quiz_weight) + \
                  (exams * exam_weight)

    return round(final_grade, 2)

final = calculate_final_grade(85, 70, 90)
print("Final Grade:", final)
