class Person:
    def __init__(self, name, birth_date, occupation, higher_education):
        self.name = name
        self.birth_date = birth_date
        self.occupation = occupation
        self.higher_education = higher_education

    def introduce(self):
        print(f"Меня зовут {self.name}, я родился {self.birth_date}, по профессии {self.occupation}, высшее образование: {self.higher_education}")

p1 = Person("Алексей", "15.05.1990", "программист", True)
p2 = Person("Иван", "03.02.2000", "бариста", False)

print(p1.name, p1.birth_date, p1.occupation, p1.higher_education)
print(p2.name, p2.birth_date, p2.occupation, p2.higher_education)

p1.introduce()
p2.introduce()
