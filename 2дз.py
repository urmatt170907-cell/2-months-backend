class Person:
    def __init__(self, name, birth_date, occupation, higher_education):
        self.name = name
        self.birth_date = birth_date
        self.occupation = occupation
        self.higher_education = higher_education

    def introduce(self):
        print(f"Привет, меня зовут {self.name}, я родился {self.birth_date}, работаю {self.occupation}")

class Classmate(Person):
    def __init__(self, name, birth_date, occupation, higher_education, group_name):
        super().__init__(name, birth_date, occupation, higher_education)
        self.group_name = group_name

    def introduce(self):
        print(f"Привет, меня зовут {self.name}, я одногрупник из группы {self.group_name}, работаю {self.occupation}")

class Friend(Person):
    def __init__(self, name, birth_date, occupation, higher_education, hobby):
        super().__init__(name, birth_date, occupation, higher_education)
        self.hobby = hobby

    def introduce(self):
        print(f"Привет, меня зовут {self.name}, я твой друг, мое хобби — {self.hobby}")

c1 = Classmate("Алмаз", "05.12.2000", "программистом", True, "Backend-1")
c2 = Classmate("Бектур", "10.01.2001", "дизайнером", True, "Backend-1")

f1 = Friend("Игорь", "20.05.1999", "поваром", False, "футбол")
f2 = Friend("Анна", "15.08.2002", "маркетологом", True, "рисование")

c1.introduce()
c2.introduce()
f1.introduce()
f2.introduce()
