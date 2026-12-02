
# STUDENT RESULT MANAGEMENT SYSTEM

# DISPLAY APPLICATION HEADING

print("=" * 45)
print("      STUDENT RESULT MANAGEMENT SYSTEM")
print("=" * 45)


# COLLECT AND VALIDATE STUDENT NAME

while True:
    student_name = input("Enter student name: ").strip()

    if student_name.replace(" ", "").isalpha():
        break
    else:
        print("Enter a valid name using letters only!")


# COLLECT STUDENT ID

student_id = input("Enter student ID: ").strip()


# FUNCTION TO COLLECT AND VALIDATE SCORE

def get_score(subject):

    while True:
        try:
            score = float(input(f"Enter {subject} score: "))

            if score < 0 or score > 100:
                print("Error: Score must be between 0 and 100.")

            else:
                return score

        except ValueError:
            print("Invalid input: Please enter a number.")


# COLLECT SUBJECT SCORES

math_score = get_score("Mathematics")
english_score = get_score("English")
computer_science_score = get_score("Computer Science")


# CALCULATE TOTAL SCORE

total_score = math_score + english_score + computer_science_score


# CALCULATE AVERAGE

average_score = total_score / 3


# DETERMINE GRADE

if average_score >= 70:
    grade = "A"

elif average_score >= 60:
    grade = "B"

elif average_score >= 50:
    grade = "C"

elif average_score >= 45:
    grade = "D"

elif average_score >= 40:
    grade = "E"

else:
    grade = "F"


# DETERMINE RESULT STATUS

if average_score >= 40:
    result = "PASS"
else:
    result = "FAIL"


# DISPLAY STUDENT RESULT

print("\n" + "=" * 45)
print("               STUDENT RESULT")
print("=" * 45)

print(f"Student Name: {student_name}")
print(f"Student ID: {student_id}")

print("-" * 45)

print(f"Mathematics: {math_score:.2f}")
print(f"English: {english_score:.2f}")
print(f"Computer Science: {computer_science_score:.2f}")

print("-" * 45)

print(f"Total Score: {total_score:.2f}")
print(f"Average Score: {average_score:.2f}")
print(f"Grade: {grade}")
print(f"Result: {result}")

print("=" * 45)
print("Thank you for using the system!")
