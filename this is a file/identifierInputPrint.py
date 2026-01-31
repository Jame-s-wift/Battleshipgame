import math
def calculate_attendance(attended, total):
    return (attended / total) * 100



valid_input = False
count = 3

while not valid_input:
    if count >= 1 and not valid_input:
        classes_attended, TOTAL_CLASSES = int(input("Enter number of classes attended: ")), int(input("Enter total number of classes: "))
    else:
        attendance_percentage = calculate_attendance(classes_attended, TOTAL_CLASSES)
        valid_input = True


if attendance_percentage > 70:
    participation_mark = 5
elif attendance_percentage > 50:
    participation_mark = 2
else :
    participation_mark = 0

print("the peep got", round(participation_mark,1))

print(f"""Classes attended: {classes_attended} \n
Total classes: {TOTAL_CLASSES}
You have attended {attendance_percentage:0f} percent of classes.
Participation marks: {round(participation_mark)}
""")

