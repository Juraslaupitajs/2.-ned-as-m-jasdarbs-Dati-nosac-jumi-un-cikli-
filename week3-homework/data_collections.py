
# =========================
# A daļa — Saraksti
# =========================

# Izveidojam sarakstu ar 5+ skaitļiem
numbers = [8, 15, 24, 108, 246]
print("--- Saraksti ---")
print("Sākotnējais saraksts:", numbers)

# Pievienojam elementu ar .append()
numbers.append(10)  # pievieno 10 saraksta beigās
print("Pēc append(10):", numbers)

# Dzēšam pēdējo elementu ar .pop()
numbers.pop()  # dzēš pēdējo elementu (10)
print("Pēc pop():", numbers)

# Aprēķina saraksta summu un vidējo vērtību ar for ciklu
total = 0
for num in numbers:
    total += num  # pieskaita katru elementu total
average = total / len(numbers)  # vidējais = summa / elementu skaits
print(f"Summa: {total}, Vidējais: {average}")

# Filtrē sarakstu: tikai pāra skaitļi
even_numbers = []
for num in numbers:
    if num % 2 == 0:
        even_numbers.append(num)
print("Pāra skaitļi:", even_numbers)

# Demonstrē šķēlumu (slice)
print("Pirmie 3:", numbers[:3])     # pirmie 3 elementi
print("Pēdējie 2:", numbers[-2:])   # pēdējie 2 elementi
print("Katrs otrais elements:", numbers[::2])  # katrs otrais elements

# =========================
# B daļa — Vārdnīcas
# =========================

# Izveidojam vārdnīcu ar studentiem
students = {"Anna": 85, "Jānis": 72, "Līga": 95}
print("\n--- Vārdnīcas ---")

# Pievieno jaunu studentu
students["Pēteris"] = 88

# Maina esošu atzīmi
students["Jānis"] = 75

# Iterē ar for ciklu un izvada katru
for name, grade in students.items():
    print(f"{name}: {grade}")

# Atrod studentu ar augstāko atzīmi
best_student = ""
best_grade = -1
for name, grade in students.items():
    if grade > best_grade:
        best_grade = grade
        best_student = name
print(f"Labākais students: {best_student} ({best_grade})")

# =========================
# C daļa — Kombinācija
# =========================

# Izveido sarakstu ar vārdnīcām
student_list = [
    {"name": "Anna", "grade": 85},
    {"name": "Jānis", "grade": 75},
    {"name": "Līga", "grade": 95},
    {"name": "Pēteris", "grade": 88}
]

# Filtrē tikai studentus ar atzīmi >= 80
top_students = []
for student in student_list:
    if student["grade"] >= 80:
        top_students.append(student)

# Izvada ar enumerate() un f-strings
print("\n--- Studenti ar atzīmi >= 80 ---")
for i, student in enumerate(top_students, start=1):
    print(f"{i}. {student['name']} — {student['grade']}")
