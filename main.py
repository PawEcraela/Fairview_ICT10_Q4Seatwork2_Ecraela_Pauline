from pyscript import document

class Classmate:
    def __init__(self, name, section, favorite_subject):
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject

    def introduce(self):
        return f"Hi! I am {self.name} from {self.section}. My fav subject is {self.favorite_subject}."

classmates_list = [
    Classmate("Aurora", "Topaz", "Science"),
    Classmate("Marley", "Topaz", "Social Studies"),
    Classmate("Alexi", "Topaz", "Music"),
    Classmate("Zion", "Topaz", "English"),
    Classmate("Audrey", "Topaz", "Math")
]

def display_all():
    """Clears the screen and loops through the list to show intros."""
    output_div = document.getElementById("display-area")
    output_div.innerHTML = "" # Clear previous list
    
    # this is loops
    for person in classmates_list:
        new_line = document.createElement("p")
        new_line.className = "intro-text"
        new_line.innerText = person.introduce()
        output_div.appendChild(new_line)

def add_classmate_func(event):
    """Allow user input to add a new classmate."""
    # Gets values from HTML
    name = document.getElementById("input_name").value
    section = document.getElementById("input_section").value
    subject = document.getElementById("input_subject").value

    if name and section and subject:
        # Create a new object and add to list
        new_student = Classmate(name, section, subject)
        classmates_list.append(new_student)
        
        # Refresh the display
        display_all()
display_all() # this is to show the initial list when the page load 