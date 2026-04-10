# наследование

# class Hero:
#     def __init__(self, name, lvl, hp):
#         self.name = name
#         self.lvl = lvl
#         self.hp = hp

#         def action(self):
#             return f"{self.name} base action"
        
# kioto = Hero("Arrear", 100, 1000)

# # дочерный класс 
# class MageHero(Hero):
#     def action(self):
#         return f"{self.name} this is mage action !!!"
#     def magic(self):
#         return f"{self.name} use magic"
#     print("MageHero class")
# kioto = MageHero("Arrear", 100, 1000)
# print(kioto.action())
# print(kioto.magic())



class A:
    def action(self):
        print("A")

class B:
    def action(self):
        print("B")

class C(A):
    def action(self):
        print("C")

class C(B, A):
    def action(self):
        print("B")
