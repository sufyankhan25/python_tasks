def calculate_final_grade(quiz_score, assignment_score, exam_score):
    final_grade = quiz_score + assignment_score + exam_score
    return final_grade

def grade_category(final_grade):
    if final_grade >= 85:
        return "A"
    elif 70 <= final_grade <= 84:
        return "B"
    elif 50 <= final_grade <= 69:
        return "C"
    else:
        return "F"
quiz = float(input("Enter your Quiz score (out of 25): "))
assignment = float(input("Enter your Assignment score (out of 35): "))
exam = float(input("Enter your Exam score (out of 40): "))
final_score = calculate_final_grade(quiz, assignment, exam)
category = grade_category(final_score)
print("\n----- Result -----")
print(f"Final Score: {final_score}/100")
print(f"Grade: {category}")
