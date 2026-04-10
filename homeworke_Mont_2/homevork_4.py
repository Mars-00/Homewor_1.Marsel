rates = {
    "KGS": 1,
    "USD": 89,
    "EUR": 96,
    "RUB": 1.2
}

class Money:
    
    def __init__(self, amount, currency):
        self.amount = amount
        self.currency = currency
    
    def convert_to_kgs(self):
        return self.amount * rates[self.currency]
    
    def __add__(self, other):
        amount_kgs1 = self.convert_to_kgs()
        amount_kgs2 = other.convert_to_kgs()
        total_kgs = amount_kgs1 + amount_kgs2
        return Money(total_kgs, "KGS")
    
    def __sub__(self, other):
        amount_kgs1 = self.convert_to_kgs()
        amount_kgs2 = other.convert_to_kgs()
        total_kgs = amount_kgs1 - amount_kgs2
        return Money(total_kgs, "KGS")
    
    def __mul__(self, num):
        result = self.amount * num
        return Money(result, self.currency)
    
    def __truediv__(self, num):
        result = self.amount / num
        return Money(result, self.currency)
    
    def __str__(self):
        return f"{self.amount} {self.currency}"


money1 = Money(100, "USD")
money2 = Money(5000, "KGS")

print(f"money1: {money1}")
print(f"money2: {money2}")

print("\n--- Сложение ---")
result_add = money1 + money2
print(f"{money1} + {money2} = {result_add}")

print("\n--- Вычитание ---")
result_sub = money1 - money2
print(f"{money1} - {money2} = {result_sub}")

print("\n--- Умножение ---")
result_mul = money1 * 3
print(f"{money1} * 3 = {result_mul}")

print("\n--- Деление ---")
result_div = money1 / 2
print(f"{money1} / 2 = {result_div}")

print("\n--- Конвертация в KGS ---")
print(f"{money1} = {money1.convert_to_kgs()} KGS")
print(f"{money2} = {money2.convert_to_kgs()} KGS")

print("\n--- Сложение разных валют ---")
money3 = Money(50, "EUR")
result = money1 + money3
print(f"{money1} + {money3} = {result}")

print("\n--- Вычитание разных валют ---")
result = money3 - money1
print(f"{money3} - {money1} = {result}")
