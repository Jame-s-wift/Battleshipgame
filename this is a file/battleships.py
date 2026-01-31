board_size = 10

user_input_translated = []

def translate_coordinate(i):
    for h in range(2):
        user_input_translated.append(int(i[h]))


valid_orientations = ['horizontal', 'vertical']
user_input = input("put in coordinates of your sub! ")

if user_input.isdigit() and len(user_input) == 2:
    translate_coordinate(user_input)
else:
    print("Wrong format! please re input a coordiate from 00 - 99! ")

print(user_input_translated)