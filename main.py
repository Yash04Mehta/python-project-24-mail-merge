with open("./Input/Names/invited_names.txt", "r") as f:
    # names = f.readlines()
    # for name in range(len(names)):
    #     names[name] = names[name].strip('\n')
    names = [name.strip() for name in f]
    print(names)

with open("./Input/Letters/starting_letter.txt", "r") as letter_file:
    letter_contents = letter_file.read()

for name in names:
    new_letter = letter_contents.replace("[name]", name)

    with open(f"./Output/ReadyToSend/letter_for_{name}.txt", "w") as completed_letter:
        completed_letter.write(new_letter)