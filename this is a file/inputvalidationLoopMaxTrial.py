def calculate_attendance(attended, total):
    return (attended / total) * 100


# Allow at most 3 attempts to enter valid input
attempts = 0
max_attempts = 3
valid_input = False

while not valid_input and attempts < max_attempts:
    classes_attended = int(input("Enter number of classes attended: "))
    TOTAL_CLASSES = int(input("Enter total number of classes: "))

    if TOTAL_CLASSES > 0 and 0 <= classes_attended <= TOTAL_CLASSES:
        valid_input = True
    else:
        attempts += 1
        print("Invalid input. Please try again.")

# Check if user is locked out
if not valid_input:
    print("Account locked")
else:
    attendance_percentage = calculate_attendance(classes_attended, TOTAL_CLASSES)

    # Participation marks policy logic
    if attendance_percentage >= 70:
        participation_marks = 5
    elif attendance_percentage >= 50:
        participation_marks = 2
    else:
        participation_marks = 0

    # Output using single print statement and f-string formatting
    print(
        f"Classes attended: {classes_attended}\n"
        f"Total classes: {TOTAL_CLASSES}\n"
        f"You have attended {attendance_percentage:.0f} percent of the classes.\n"
        f"Participation Marks: {participation_marks}"
    )
