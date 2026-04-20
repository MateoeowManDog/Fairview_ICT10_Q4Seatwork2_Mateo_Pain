from pyscript import document , display 
class Classmate: 
    def __init__(self, name, section, subject):
        self.name = name
        self.section = section
        self.subject = subject

def add_classmate():
    name = input("Enter name: ")
    section = input("Enter section: ")
    subject = input("Enter favorite subject: ")

    classmates.append({
        "name": name,
        "section": section,
        "subject": subject
    })

def introduce(self):
    return f"Hi! I am {self.name} from {self.section}. My favorite subject is {self.subject}."

classmates = [
    Classmate("Gab", "Ruby", "Science"),
    Classmate("Lance", "Ruby", "C.A.T."),
    Classmate("Vaughn", "Ruby", "Science"),
    Classmate("Aeiou", "Ruby", "Music"),
    Classmate("Ethan", "Ruby", "Math")
]  

def show_list():
    print("Classmate List:")

    for c in classmates:
        print(f"Hi! I am {c.name} from {c.section}. My favorite subject is {c.subject}.")

def show(event=None):
    output = ""
    for c in classmates:
        output += f"Hi! I am {c.name} from {c.section}. My favorite subject is {c.subject}.\n"
    print(output)