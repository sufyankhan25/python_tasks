num = int(input("Enter a number: "))

for i in range(1, num + 1):
    print(f"ENter number of Students {i}: ")
    name = input("Enter name: ")
    marks = float(input("Enter marks: "))
    
    if marks >= 90:
          grade='A'
    elif marks >= 80:
         grade="B" 
    elif marks >= 70:
        grade="C"
    elif marks >= 60:
         grade="D"
    else:
       grade="F"      
    
print(f"{name} marks {marks} and received grade '{grade}'.")





