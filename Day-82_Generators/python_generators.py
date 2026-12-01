# Generator to generate student marks
def student_marks():

    students = {
        "Irsad": 85,
        "Rahul": 78,
        "Amit": 92,
        "Sandeep": 88,
        "Rohit": 75
    }

    for name, marks in students.items():
        yield name, marks

# Calling the generator
marks = student_marks()

# Display student details one by one
print("--- Student Marks Report ---")

for name, score in marks:
    print("Name:", name, "| Marks:", score)
