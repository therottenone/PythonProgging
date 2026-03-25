student_name = input("Enter student name: ")

math_gr = float(input("Enter Math grade: "))
physics_gr = float(input("Enter Physics grade: "))
python_gr = float(input("Enter Python grade: "))

average = (math_gr + physics_gr + python_gr) / 3
scholarship = 35000 if average >= 90 else 0
gpa = average / 25

print("==============================")
print("STUDENT REPORT CARD")
print("==============================")
print("Student :", student_name)
print("Math :", math_gr)
print("Physics :", physics_gr)
print("Python :", python_gr)
print("------------------------------")
print("Average :", round(average, 2))
print("GPA :", round(gpa, 2))
print("Scholarship :", scholarship, "KZT")
print("==============================")

print("Scholarship granted:", average >= 90)
print("Perfect score:", math_grade == 100 and physics_grade == 100 and python_grade == 100)