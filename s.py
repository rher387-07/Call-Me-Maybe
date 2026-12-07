# from InquirerPy import prompt

# questions = [
#     {"type": "input", "message": "What's your name:", "name": "name"},
#     {
#         "type": "list",
#         "message": "What's your favourite programming language:",
#         "choices": ["Go", "Python", "Rust", "JavaScript"],
#     },
#     {"type": "confirm", "message": "Confirm?"},
# ]
# result = prompt(questions)
# name = result["name"]
# fav_lang = result[1]
# confirm = result[2]
from InquirerPy import inquirer
name = inquirer.text(message="What's your name:").execute()
fav_lang = inquirer.select(
    message="What's your favourite programming language:",
    choices=["Go", "Python", "Rust", "JavaScript"],
).execute()
confirm = inquirer.confirm(message="Confirm?").execute()
