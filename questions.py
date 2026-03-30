questions = [
    "What was the name of your first pet?",
    "What is your mother's maiden name?",
    "What was the name of your elementary school?",
    "In what city were you born?",
    "What was your first car?",
    "What is your favorite book?",
    "What was the name of your childhood best friend?",
    "What is your favorite movie?",
    "What was the model of your first phone?",
    "What is the name of the street you grew up on?"
]

with open('questions.txt', 'w') as file:
    for question in questions:
        file.write(question + '\n')

print("questions.txt created successfully!")
