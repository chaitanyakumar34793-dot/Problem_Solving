#Given the names and grades for each student in a class of  students, store them in a nested list 
#and print the name(s) of any student(s) having the second lowest grade.
print("Enter the number of students:")
n = int(input())
print("Enter the names and grades of the students:")
students = [[input(), float(input())] for _ in range(n)]
grades = sorted(set([grade for name, grade in students]))
second_lowest_grade = grades[1]
second_lowest_students = [name for name, grade in students if grade == second_lowest_grade]
print("Students with the second lowest grade:")
for student in sorted(second_lowest_students):
    print(student)  
