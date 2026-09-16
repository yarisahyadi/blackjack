#TODO: Create a letter using starting_letter.txt 
#for each name in invited_names.txt
#Replace the [name] placeholder with the actual name.
#Save the letters in the folder "ReadyToSend".
    
#Hint1: This method will help you: https://www.w3schools.com/python/ref_file_readlines.asp
    #Hint2: This method will also help you: https://www.w3schools.com/python/ref_string_replace.asp
        #Hint3: THis method will help you: https://www.w3schools.com/python/ref_string_strip.asp

with open("/Users/U077548/Documents/Personal/Study/Python/mail-merge/Mail Merge Project Start/Input/Letters/starting_letter.txt") as letter_template:
    default_letter = letter_template.read()

with open("/Users/U077548/Documents/Personal/Study/Python/mail-merge/Mail Merge Project Start/Input/Names/invited_names.txt") as names:
    invitees = names.read().splitlines()

for name in invitees:
    letter = default_letter.replace("[name]", name)
    with open(f"/Users/U077548/Documents/Personal/Study/Python/mail-merge/Mail Merge Project Start/Output/ReadyToSend/letter_{name}.txt", mode="w") as ready_letter:
        ready_letter.write(letter)
        