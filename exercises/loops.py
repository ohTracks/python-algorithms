# List of students (My Friends)

students = [
    {"nome": "Lucas", "curso": "DS", "escola": "Sesi Senai"},
    {"nome": "Murilo", "curso": "DS", "escola": "Sesi Senai"},
    {"nome": "Arthur", "curso": "Mecanica", "escola": "Sesi Senai"}
]

for student in students:
    print(student["nome"], student["curso"], student["escola"], sep= ", ")
