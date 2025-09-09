def calculate(marks):
    return sum(marks) / len(marks)

def performance(students):
    avgs = {}
    for name, marks in students.items():
        avgs[name] = round(calculate(marks), 2)
    top_stu= max(avgs, key=avgs.get)
    return avgs, top_stu

students = {}
n = int(input("Enter number of students: "))
for i in range(n):
    name = input(f"\nEnter name {i+1}: ")
    m = int(input(f"Enter number of subjects for {name}: "))
    marks = []
    for j in range(m):
        mark = float(input(f"Enter mark {j+1} for {name}: "))
        marks.append(mark)
    students[name] = marks

averages, top_performer = performance(students)
print("\nAverage Marks:", averages)
print("Top Performer:", top_performer)