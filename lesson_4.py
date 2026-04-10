# class Test:


#     def __init__(self, name):
#         self.name = name

#     def __str__(self):
#         return self.name


# test = Test("Name")
# test_1 = 123


# print(test)
# print(test_1)



# class Vectir:

#     def __int__(self, x, y):
#         self.x = x
#         self.y = y

#     def __add__(self, other):
#         print(self.x)
#         print(other.x)

# odj_1 = Vectir(12, 13)
# odj_2 = Vectir(22, 23)

# test_1 = odj_1 + odj_2





# class Money:
#     def __init__(self, currency, sum):
#         self.currency = currency
#         self.sum = sum

#     def __add__(self, other):
#         if self.currency != "coin" and other.currency != "coin":
#             self.convert_to_coin(self)
#             self.convert_to_coin(other)


# kg = Money("SOM", 100)
# usd = Money("USD", 100)


# class Test:

#     def __init__(self, p):
#         self.p = p

#     @staticmethod
#     def action():
#         return "Action"
    
#     def action_2(self):
#         return f"{self.p} Action 2"
    
# test = Test("p")

# print(test.action())
# print(test.action_2())



# class Money:

#     def __init__(self, name):
#         self.name = name

#         @staticmethod
#         def confert(obj_1):
#             return "sum"


class Bank:
    bank_name = "Obank"

    def __init__(self, user_count, bank_all_money):
        self.user_count = user_count
        self.bank_all_money = bank_all_money

    def get_user_count(self):
        return self.user_count
    
    @classmethod
    def get_bank_name(cls):
        return cls.bank_name
    @property
    def get_money(self):
        return self.bank_all_money
    
filial_1 = Bank(100, 1000)
filial_2 = Bank(200, 2000)


