import math

def calculate_attendance(attended, total):
    return (attended / total) * 100

def calculate_attendance_with_values():
    attendance_percentage = calculate_attendance(classes_attended, TOTAL_CLASSES)

def checkForClassAttendance():
    classes_attended, TOTAL_CLASSES = int(input("Enter number of classes attended: ")), int(input("Enter total number of classes: "))

def print_the_peep_got():
    print("the peep got", round(participation_mark,1))

def check_for_valid_input():
    while not valid_input:
        if count >= 1 and not valid_input:
            checkForClassAttendance()
        else:
            calculate_attendance_with_values()
            valid_input = True

def whats_participation_mark(hehe):
    participation_mark = hehe
    return hehe

def check_attendance_percentage():
    if attendance_percentage > 70:
        participation_mark = whats_participation_mark(5)
    elif attendance_percentage > 50:
        whats_participation_mark(2)
    else :
        whats_participation_mark(2)

def print_classes_attended():
    print(f"""Classes attended: {classes_attended} \n
Total classes: {TOTAL_CLASSES}
You have attended {attendance_percentage:0f} percent of classes.
Participation marks: {round(participation_mark)}
""")

participation_mark = 0
valid_input = False
count = 3

check_for_valid_input()

check_attendance_percentage()

print_the_peep_got()

print_classes_attended()

