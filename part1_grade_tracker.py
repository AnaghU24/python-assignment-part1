# -------------------------------
# TASK 1: DATA PARSING & CLEANING
# -------------------------------

# Given raw student data (unclean format)
raw_students = [
    {"name": "  ayesha SHARMA  ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
    {"name": "ROHIT verma",       "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
    {"name": "  Priya Nair  ",    "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
    {"name": "karan MEHTA",       "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
    {"name": " Sneha pillai ",    "roll": "105", "marks_str": "75, 80, 70, 68, 85"},
]

# List to store cleaned student data
cleaned_students = []

# Loop through each student
for student in raw_students:

    # Step 1: Clean the name (remove spaces and fix casing)
    name = student["name"].strip().title()

    # Step 2: Convert roll number from string to integer
    roll = int(student["roll"])

    # Step 3: Convert marks string into a list of integers
    marks_str_list = student["marks_str"].split(", ")
    marks = []

    for m in marks_str_list:
        marks.append(int(m.strip()))   # convert each value to integer

    # Step 4: Validate the name (only alphabets allowed)
    is_valid = True
    for word in name.split():
        if not word.isalpha():
            is_valid = False

    # Print validation result (without special symbols to avoid terminal errors)
    if is_valid:
        print(f"{name} - Valid name")
    else:
        print(f"{name} - Invalid name")

    # Step 5: Print formatted profile card
    print("================================")
    print(f"Student : {name}")
    print(f"Roll No : {roll}")
    print(f"Marks   : {marks}")
    print("================================")

    # Store cleaned data for later use
    cleaned_students.append({
        "name": name,
        "roll": roll,
        "marks": marks
    })

# Step 6: Find student with roll number 103
for student in cleaned_students:
    if student["roll"] == 103:
        print("\nSpecial Output for Roll 103:")
        print(student["name"].upper())   # uppercase
        print(student["name"].lower())   # lowercase
    
# -------------------------------
# TASK 2: MARKS ANALYSIS
# -------------------------------

student_name = "Ayesha Sharma"
subjects = ["Math", "Physics", "CS", "English", "Chemistry"]
marks = [88, 72, 95, 60, 78]

# Function to assign grade based on marks
def get_grade(score):
    if 90 <= score <= 100:
        return "A+"
    elif 80 <= score <= 89:
        return "A"
    elif 70 <= score <= 79:
        return "B"
    elif 60 <= score <= 69:
        return "C"
    else:
        return "F"


# --- Print each subject with marks and grade ---
print("\nSubject-wise Performance:")

for i in range(len(subjects)):
    grade = get_grade(marks[i])
    print(f"{subjects[i]} : {marks[i]} ({grade})")


# --- Calculate total and average ---
total = sum(marks)
average = round(total / len(marks), 2)

print("\nTotal Marks:", total)
print("Average Marks:", average)


# --- Find highest and lowest scoring subjects ---
max_marks = max(marks)
min_marks = min(marks)

highest_subject = subjects[marks.index(max_marks)]
lowest_subject = subjects[marks.index(min_marks)]

print("Highest Scoring Subject:", highest_subject, "-", max_marks)
print("Lowest Scoring Subject:", lowest_subject, "-", min_marks)


# --- While loop: Add new subjects ---
print("\nEnter new subjects (type 'done' to stop):")

new_subject_count = 0

while True:
    subject = input("Enter subject name: ")

    if subject.lower() == "done":
        break

    mark_input = input("Enter marks (0-100): ")

    # Check if input is numeric
    if not mark_input.isdigit():
        print("Invalid input! Please enter numbers only.")
        continue

    mark = int(mark_input)

    # Check valid range
    if mark < 0 or mark > 100:
        print("Marks must be between 0 and 100.")
        continue

    # Add to lists
    subjects.append(subject)
    marks.append(mark)
    new_subject_count += 1


# --- Final results after adding subjects ---
print("\nNew subjects added:", new_subject_count)

updated_avg = round(sum(marks) / len(marks), 2)
print("Updated Average:", updated_avg)

# -------------------------------
# TASK 3: CLASS PERFORMANCE SUMMARY
# -------------------------------

class_data = [
    ("Ayesha Sharma",  [88, 72, 95, 60, 78]),
    ("Rohit Verma",    [55, 68, 49, 72, 61]),
    ("Priya Nair",     [91, 85, 88, 94, 79]),
    ("Karan Mehta",    [40, 55, 38, 62, 50]),
    ("Sneha Pillai",   [75, 80, 70, 68, 85]),
]

print("\nName              | Average | Status")
print("----------------------------------------")

pass_count = 0
fail_count = 0
averages = []

# Loop through each student
for name, marks in class_data:

    # Calculate average
    avg = round(sum(marks) / len(marks), 2)
    averages.append(avg)

    # Determine pass/fail
    if avg >= 60:
        status = "Pass"
        pass_count += 1
    else:
        status = "Fail"
        fail_count += 1

    # Print formatted row
    print(f"{name:<18} | {avg:^7} | {status}")

# --- After table summary ---
print("\nTotal Passed:", pass_count)
print("Total Failed:", fail_count)

# Find topper
top_avg = max(averages)
topper_index = averages.index(top_avg)
topper_name = class_data[topper_index][0]

print("Class Topper:", topper_name, "-", top_avg)

# Class average
class_average = round(sum(averages) / len(averages), 2)
print("Class Average:", class_average)
# -------------------------------
# TASK 4: STRING MANIPULATION
# -------------------------------

essay = "  python is a versatile language. it supports object oriented, functional, and procedural programming. python is widely used in data science and machine learning.  "

# Step 1: Strip leading and trailing whitespace
clean_essay = essay.strip()
print("\nCleaned Essay:")
print(clean_essay)

# Step 2: Convert to Title Case
print("\nTitle Case:")
print(clean_essay.title())

# Step 3: Count occurrences of "python" (case-insensitive)
# Since string is already lowercase, we can directly use count
count = clean_essay.count("python")
print("\nCount of 'python':", count)

# Step 4: Replace "python" with "Python"
replaced_text = clean_essay.replace("python", "Python")
print("\nReplaced Text:")
print(replaced_text)

# Step 5: Split into sentences
sentences = clean_essay.split(". ")
print("\nSentence List:")
print(sentences)

# Step 6: Print each sentence with numbering
print("\nFormatted Sentences:")
for i, sentence in enumerate(sentences, 1):
    if not sentence.endswith("."):
        sentence += "."
    print(f"{i}. {sentence}")