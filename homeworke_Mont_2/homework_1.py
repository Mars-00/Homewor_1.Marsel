class Hero:
    
    def __init__(self, name, level, health, strength):
        self.name = name
        self.level = level
        self.health = health
        self.strength = strength
    
    def greet(self):
        print(f"Привет, я {self.name}, мой уровен {self.level}")
    
    def attack(self):
        print(f"{self.name} наносит удар!")
        self.strength -= 1
    
    def rest(self):
        print(f"{self.name} отдыхает…")
        self.health += 1
    
    def show_stats(self):
        print(f"\n Характеристики {self.name}:")
        print(f"   Уровень: {self.level}")
        print(f"   Здоровье: {self.health}")
        print(f"   Сила: {self.strength}\n")

hero1 = Hero("Артур", 5, 100, 20)
print("\n первый герой")
hero1.show_stats()

hero2 = Hero("Мерлин", 7, 120, 25)
print("\n второй герой")
hero2.show_stats()


for i in range(3):
    hero1.attack()
print(f"   Сила после атак: {hero1.strength}")

for i in range(2):
    hero1.rest()
print(f"   Здоровье после отдыха: {hero1.health}")

print("\nТекущие характеристики:")
hero1.show_stats()

for i in range(2):
    hero2.attack()
print(f"   Сила после атак: {hero2.strength}")

for i in range(3):
    hero2.rest()
print(f"   Здоровье после отдыха: {hero2.health}")

print("\nТекущие характеристики:")
hero2.show_stats()

print("\n Герой 1 - Артур:")
print(f"   Уровень: {hero1.level} | Здоровье: {hero1.health} | Сила: {hero1.strength}")
print("\n Герой 2 - Мерлин:")
print(f"   Уровень: {hero2.level} | Здоровье: {hero2.health} | Сила: {hero2.strength}")
print("\n Параметры изменяются корректно!")

