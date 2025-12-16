# ---------------------------
# Part 1: Class Definition
# ---------------------------

class Student:
    def __init__(self, name, email, grades):
        self.name = name
        self.email = email
        self.grades = grades  # list of ints

    def add_grade(self, grade):
        """Add a new grade to this student."""
        self.grades.append(grade)

    def average_grade(self):
        """Return the average of all grades."""
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)

    def display_info(self):
        """Print basic info and average."""
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")
        print(f"Grades: {self.grades}")
        print(f"Average: {self.average_grade():.2f}")
        print("-" * 30)

    def grades_tuple(self):
        """Return grades as a tuple (for Part 4)."""
        return tuple(self.grades)


# ---------------------------
# Part 2: Working with Objects
# ---------------------------

student1 = Student("Ian", "ian@example.com",   [74, 68])
student2 = Student("Khiem", "khiem@example.com", [87, 90])
student3 = Student("Nino", "nino@example.com",  [97, 85])

# Add 2 new grades to each student
student1.add_grade(88)
student1.add_grade(91)

student2.add_grade(76)
student2.add_grade(89)

student3.add_grade(92)
student3.add_grade(94)

students = [student1, student2, student3]

print("=== Part 2: Student Info ===")
for s in students:
    s.display_info()


# ---------------------------
# Part 3: Dictionary & Set Integration
# ---------------------------

# Map email -> Student object
student_dict = {s.email: s for s in students}

def get_student_by_email(email):
    """Safely fetch a student by email using .get()."""
    return student_dict.get(email)  # returns None if not found

print("=== Part 3: Dictionary & Set ===")

# Example of using get_student_by_email
lookup_email = "ian@example.com"
found_student = get_student_by_email(lookup_email)

if found_student:
    print(f"Found student for {lookup_email}: {found_student.name}")
else:
    print(f"No student found for {lookup_email}")

# Create a set of all unique grades across all students
all_grades = set()
for s in students:
    all_grades.update(s.grades)

print("Unique grades across all students:", all_grades)
print("-" * 30)


# ---------------------------
# Part 4: Tuple Practice
# ---------------------------

print("=== Part 4: Tuple Practice ===")

grades_t = student1.grades_tuple()
print("Ian's grades as tuple:", grades_t)

# Demonstrate immutability
try:
    # This will fail because tuples cannot be changed
    grades_t[0] = 100
except TypeError as e:
    print("Tuples are immutable, you cannot change them:")
    print("Error message:", e)

print("-" * 30)


# ---------------------------
# Part 5: List Operations
# ---------------------------

print("=== Part 5: List Operations ===")

for s in students:
    print(f"Working on {s.name}...")
    if s.grades:
        removed = s.grades.pop()  # remove last grade
        print(f"  Removed last grade: {removed}")

    if s.grades:
        first = s.grades[0]
        last = s.grades[-1]
        print(f"  First grade: {first}")
        print(f"  Last grade: {last}")
    else:
        print("  No grades left after pop().")

    print(f"  Number of grades now: {len(s.grades)}")
    print("-" * 20)

print("-" * 30)


# ---------------------------
# Part 6: Bonus
# ---------------------------

import re

print("=== Part 6: Bonus ===")

# Simple email validation: something@something.something
email_pattern = re.compile(r"^[\w\.-]+@[\w\.-]+\.\w+$")

def is_valid_email(email):
    return email_pattern.match(email) is not None

# Check each student's email
for s in students:
    if is_valid_email(s.email):
        print(f"{s.email} is a valid email.")
    else:
        print(f"{s.email} is NOT a valid email.")

# Count how many grades are above 90 across all students
high_grade_count = 0
for s in students:
    for g in s.grades:
        if g > 90:
            high_grade_count += 1

print(f"Number of grades above 90 across all students: {high_grade_count}")
print("=== End of Assignment ===")
