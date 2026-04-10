from abc import ABC, abstractmethod


class Hero(ABC):    
    def __init__(self, name, level, health, strength):
        self.name = name
        self.level = level
        self.__health = health  # Приватный атрибут
        self.strength = strength
    
    def greet(self):
        """Метод приветствия героя"""
        print(f"Привет, я {self.name}, мой уровень {self.level}")
    
    def rest(self):
        """Метод отдыха героя - увеличивает здоровье на 1"""
        print(f"{self.name} отдыхает")
        self.__health += 1
    
    @abstractmethod
    def attack(self):
        pass
    
    def get_health(self):
        return self.__health
    
    def show_stats(self):
        print(f" {self.name} ({self.__class__.__name__})")
        print(f"   Уровень: {self.level}")
        print(f"   Здоровье: {self.__health}")
        print(f"   Сила: {self.strength}")

class Warrior(Hero):    
    def attack(self):
        """Реализация метода атаки для Воина"""
        print(f"{self.name} наносит удар!")
        print(" Воин атакует мечом")


class Mage(Hero):
    """Класс Мага - наследуется от Hero"""
    
    def attack(self):
        """Реализация метода атаки для Мага"""
        print(f"{self.name} наносит удар!")
        print("Маг использует магию")


class Assassin(Hero):
    """Класс Ассасина - наследуется от Hero"""
    
    def attack(self):
        """Реализация метода атаки для Ассасина"""
        print(f"{self.name} наносит удар!")
        print(" Ассасин атакует из-под тишка")

# Создание объектов каждого класса
warrior = Warrior("Артур", 5, 100, 20)
mage = Mage("Мерлин", 7, 80, 15)
assassin = Assassin("Шарп", 6, 70, 25)

print(" Созданы все герои!\n")

print(" Вызов greet():")
warrior.greet()

print("\n Вызов attack():")
warrior.attack()

print("\n Вызов rest():")
warrior.rest()
print(f"Здоровье после отдыха: {warrior.get_health()}")

print(" Вызов greet():")
mage.greet()

print("\n Вызов attack():")
mage.attack()

print("\n Вызов rest():")
mage.rest()
print(f"Здоровье после отдыха: {mage.get_health()}")

assassin.show_stats()

print(" Вызов greet():")
assassin.greet()

print("\n Вызов attack():")
assassin.attack()

print("\n Вызов rest():")
assassin.rest()
print(f"Здоровье после отдыха: {assassin.get_health()}")

#ИТОГОВАЯ ИНФОРМАЦИЯ
print("ИТОГОВОЕ СОСТОЯНИЕ ВСЕх ГЕРОЕВ")

warrior.show_stats()
mage.show_stats()
assassin.show_stats()