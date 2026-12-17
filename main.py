# Student Performance Analysis

# Step 1: Get Student Details

name = input("Enter student name: ")
marks = int(input("Enter marks: "))
attendance = float(input("Enter attendance percentage: "))
study_hours = float(input("Enter daily study hours: "))


# Step 2: Display Student Details

print("\n----- Student Analysis Report -----")
print("Student Name:", name)


# Step 3: Marks Validation

if marks >= 0 and marks <= 100:

    print("Marks:", marks)
    print("Marks Status: Valid")

    # Step 4: Grade Calculation

    if marks >= 90:
        print("Grade: A")

    elif marks >= 75:
        print("Grade: B")

    elif marks >= 50:
        print("Grade: C")

    elif marks >= 35:
        print("Grade: D")

    else:
        print("Grade: Fail")

    # Step 5: Pass or Fail

    if marks >= 35:
        print("Result: PASS")
    else:
        print("Result: FAIL")

else:
    print("Marks Status: Invalid")
    print("Grade: Not Calculated")
    print("Result: Not Calculated")


# Step 6: Attendance Analysis

if attendance >= 75 and attendance <= 100:
    print("Attendance: Eligible")

elif attendance >= 0 and attendance < 75:
    print("Attendance: Not Eligible")

else:
    print("Attendance: Invalid")


# Step 7: Study Hours Analysis

if study_hours >= 6:
    print("Study Performance: Excellent")

elif study_hours >= 4:
    print("Study Performance: Good")

elif study_hours >= 2:
    print("Study Performance: Average")

elif study_hours >= 0:
    print("Study Performance: Needs Improvement")

else:
    print("Study Hours: Invalid")