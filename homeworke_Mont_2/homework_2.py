import random


class Hero:
    
    def __init__(self, name, level, health, strength):
        self.name = name
        self.level = level
        self.health = health
        self.strength = strength
    
    
    def attack(self):
        print(f"{self.name} наносит удар!")
    
    def rest(self):
        """Герой отдыхает и восстанавливает здоровье"""
        print(f"{self.name} отдыхает…")
        self.health += 1
        print(f"Здоровье восстановлено! Текущее здоровье: {self.health}\n")
    
    def show_stats(self):
        """Отображение характеристик героя"""
        print(f"\n{self.name}:")
        print(f"   Уровень: {self.level} | Здоровье: {self.health} | Сила: {self.strength}")


class Warrior(Hero):
    """Класс Воина - наследует от Hero"""
    
    def __init__(self, name, level, health, strength, stamina):
        super().__init__(name, level, health, strength)
        self.stamina = stamina
    
    def attack(self):
        print(f" {self.name} - {self.name} атакует мечом!")
    
    def show_stats(self):
        """Отображение характеристик воина"""
        super().show_stats()
        print(f"   Выносливость: {self.stamina}\n")


class Mage(Hero):    
    def __init__(self, name, level, health, strength, mana):
        super().__init__(name, level, health, strength)
        self.mana = mana
    
    def attack(self):
        print(f" {self.name} - Маг кастует заклинание!")
    
    def show_stats(self):
        """Отображение характеристик мага"""
        super().show_stats()
        print(f"   Мана: {self.mana}\n")


class Assassin(Hero):
    """Класс Ассасина - наследует от Hero"""
    def __init__(self, name, level, health, strength, stealth):
        super().__init__(name, level, health, strength)
        self.stealth = stealth
    
    def attack(self):
        """Переопределенный метод атаки для ассасина"""
        print(f" {self.name} - Ассасин атакует из-под тишка!")
    
    def show_stats(self):
        """Отображение характеристик ассасина"""
        super().show_stats()
        print(f"   Скрытность: {self.stealth}\n")

warrior = Warrior("Артур", 5, 100, 20, 80)
mage = Mage("Мерлин", 7, 80, 15, 150)
assassin = Assassin("Шадов", 6, 90, 25, 95)

print("\n Герой 1 - Воин (Warrior):")
warrior.show_stats()

print(" Герой 2 - Маг (Mage):")
mage.show_stats()

print(" Герой 3 - Ассасин (Assassin):")
assassin.show_stats()
warrior.attack()
mage.attack()
assassin.attack()

heroes_list = {
    "warrior": warrior,
    "mage": mage,
    "assassin": assassin
}

heroes_display = {
    "warrior": "Warrior (Воин)",
    "mage": "Mage (Маг)",
    "assassin": "Assassin (Ассасин)"
}

# Запросить выбор игрока
while True:
    player_choice = input(" Выберите героя (warrior/mage/assassin): ").lower().strip()
    
    if player_choice not in heroes_list:
        print(" Неверный выбор! Пожалуйста, выберите warrior, mage или assassin.\n")
        continue
    
    player_hero = heroes_list[player_choice]
    break

# Компьютер выбирает случайного противника
opponent_choice = random.choice(list(heroes_list.keys()))
opponent_hero = heroes_list[opponent_choice]

if opponent_hero == player_hero:
    opponent_choices = [key for key in heroes_list.keys() if key != player_choice]
    opponent_choice = random.choice(opponent_choices)
    opponent_hero = heroes_list[opponent_choice]


winner = None

if player_choice == "warrior" and opponent_choice == "assassin":
    winner = "player"
elif player_choice == "assassin" and opponent_choice == "mage":
    winner = "player"
elif player_choice == "mage" and opponent_choice == "warrior":
    winner = "player"
elif player_choice == opponent_choice:
    winner = "draw"
else:
    winner = "opponent"

if winner == "player":
    print(f"\n ВЫ ПОБЕДИЛИ! ({heroes_display[player_choice]}) > ({heroes_display[opponent_choice]})\n")
elif winner == "opponent":
    print(f"\n ВЫ ПРОИГРАЛИ! ({heroes_display[opponent_choice]}) > ({heroes_display[player_choice]})\n")
else:
    print(f"\n НИЧЬЯ! Оба выбрали одного и того же героя!\n")

print("Демонстрация атак:")
player_hero.attack()
opponent_hero.attack()