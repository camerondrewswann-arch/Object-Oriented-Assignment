

import re  # Used for email validation (Bonus section)


# ==========================
# Part 1: Class Definition
# ==========================

class Student:
    """
    A class to represent a student.
    """

    def __init__(self, name, email, grades):
        """
        Constructor to initialize student attributes.
        """
        self.name = name
        self.email = email
        self.grades = grades  # List of integers

    def add_grade(self, grade):
        """
        Adds a grade to the student's grade list.
        """
        self.grades.append(grade)

    def average_grade(self):
        """
        Returns the average of all grades.
        """
        if len(self.grades) == 0:
            return 0

        return sum(self.grades) / len(self.grades)

    def display_info(self):
        """
        Prints student information.
        """
        print("Name:", self.name)
        print("Email:", self.email)
        print("Grades:", self.grades)
        print("Average Grade:", self.average_grade())
        print("-" * 40)

    def grades_tuple(self):
        """
        Returns grades as a tuple.
        """
        return tuple(self.grades)


# ==========================
# Part 2: Working with Objects
# ==========================

# Create 3 student objects
student1 = Student("Alice Johnson", "alice@example.com", [85, 90, 88])
student2 = Student("Bob Smith", "bob@example.com", [78, 82, 80])
student3 = Student("Charlie Brown", "charlie@example.com", [92, 95, 91])

# Add two new grades to each student
student1.add_grade(93)
student1.add_grade(89)

student2.add_grade(85)
student2.add_grade(88)

student3.add_grade(97)
student3.add_grade(94)

# Store students in a list
students = [student1, student2, student3]

# Display information for each student
print("=== Student Information ===")
for student in students:
    student.display_info()


# ==========================
# Part 3: Dictionary & Set Integration
# ==========================

# Create dictionary mapping email to student object
student_dict = {
    student.email: student for student in students
}


def get_student_by_email(email):
    """
    Safely retrieves a student object using .get().
    """
    return student_dict.get(email, "Student not found.")


# Test the function
print("=== Lookup Student by Email ===")
print(get_student_by_email("alice@example.com"))
print()

# Create a set of all unique grades
unique_grades = set()

for student in students:
    unique_grades.update(student.grades)

print("Unique Grades Across All Students:")
print(unique_grades)
print("-" * 40)


# ==========================
# Part 4: Tuple Practice
# ==========================

print("=== Tuple Immutability Demonstration ===")

grades_tuple = student1.grades_tuple()
print("Original Tuple:", grades_tuple)

# Try modifying the tuple
try:
    grades_tuple[0] = 100  # This will raise an error
except TypeError:
    print("Tuples are immutable and cannot be changed.")

print("-" * 40)


# ==========================
# Part 5: List Operations
# ==========================

print("=== List Operations ===")

for student in students:

    # Remove last grade
    removed_grade = student.grades.pop()
    print(f"Removed last grade ({removed_grade}) from {student.name}")

    # Access first and last grades
    if len(student.grades) > 0:
        first_grade = student.grades[0]
        last_grade = student.grades[-1]

        print("First Grade:", first_grade)
        print("Last Grade:", last_grade)

    # Print number of grades
    print("Total Grades:", len(student.grades))
    print("-" * 40)


# ==========================
# Part 6: Bonus (Optional)
# ==========================

print("=== Bonus Section ===")

# Email validation using regex
email_pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"


def validate_email(email):
    """
    Validates email format using regex.
    """
    return bool(re.match(email_pattern, email))


# Check emails
print("Email Validation:")
for student in students:
    is_valid = validate_email(student.email)
    print(f"{student.email} -> Valid: {is_valid}")

print("-" * 40)

# Count grades above 90
count_above_90 = 0

for student in students:
    for grade in student.grades:
        if grade > 90:
            count_above_90 += 1

print("Number of Grades Above 90:", count_above_90)
print("-" * 40)


print("Program Finished Successfully.")
