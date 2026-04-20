class Person:
    def __init__(self, name, birth_date, occupation, higher_education):
        self.name = name
        self.birth_date = birth_date
        self.__occupation = occupation
        self.__higher_education = higher_education

    @property
    def occupation(self):
        return self.__occupation

    @property
    def higher_education(self):
        return "есть" if self.__higher_education else "нет"

    def introduce(self):
        print(f"Имя: {self.name}, Профессия: {self.occupation}, Образование: {self.higher_education}")

class Classmate(Person):
    def __init__(self, name, birth_date, occupation, higher_education, group_name):
        super().__init__(name, birth_date, occupation, higher_education)
        self.group_name = group_name

    def introduce(self):
        print(f"Имя: {self.name}. Профессия: {self.occupation}. Группа: {self.group_name}. Высшее образование: {self.higher_education}.")

class Friend(Person):
    def __init__(self, name, birth_date, occupation, higher_education, hobby):
        super().__init__(name, birth_date, occupation, higher_education)
        self.hobby = hobby

    def introduce(self):
        print(f"Имя: {self.name}. Профессия: {self.occupation}. Хобби: {self.hobby}. Высшее образование: {self.higher_education}.")

cl1 = Classmate("Иван", "20.02.2000", "студент", True, "11D")
fr1 = Friend("Айбек", "20.02.2000", "студент", True, "футбол")

cl1.introduce()
fr1.introduce()
