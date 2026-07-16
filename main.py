students = []

file = open("students.txt", "r")

for line in file:
    name, score = line.strip().split(",")
    students.append({"name": name, "score": int(score)})

file.close()

students.sort(key=lambda x: x["score"], reverse=True)

for student in students:
    print(student)