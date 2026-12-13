'''The provided code stub will read in a dictionary containing key/value pairs of name:[marks] for a list of students. Print the average of the marks array for the student name provided, showing 2 places after the decimal.

Example
3
Krishna 67 68 69
Arjun 70 98 63
Malika 52 56 60
Malika

The query_name is 'beta'. beta's average score is.
'''

n= int(input())
student_marks = {}
for _ in range(n):
    name, *line = input().split()
    scores = list(map(float, line))
    student_marks[name] = scores    

query_name = input()
average_score = sum(student_marks[query_name]) / len(student_marks[query_name]) 
print(f"{average_score:.2f}")       