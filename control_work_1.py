class Animal:
    def __init__(self, name, age):
        self._name = name
        self._age = age

    def get_name(self):
        return self._name

    def get_age(self):
        return self._age

    def set_age(self, age):
        if age >= 0:
            self._age = age
        else:
            print("Возраст не может быть отрицательным")

    def make_sound(self):
        return "Какой-то звук"


class Dog(Animal):
    def make_sound(self):
        return "Гав"


class Cat(Animal):
    def make_sound(self):
        return "Мяу"



dog = Dog("Шарик", 3)
cat = Cat("Барсик", 1)

print(dog.get_name(), ":", dog.make_sound())
print(cat.get_name(), ":", cat.make_sound())

cat.set_age(2)
print("Новый возраст:", cat.get_age())