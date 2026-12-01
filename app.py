import time
#1. Кэш - 1 + 2, 2 + 1
#2. Матч кейс - убираем ифы делаем матч
#3. Магические методы питона
#4. Создать функицию принт ресалт, которая будет формировать ответ пользователю (f"Результат: {self.result}")

cache = {}
class Calculator:
    def print_result(self):
        print(f"Результат:{self.result}")
    def __str__(self):
        return "Калькулятор готов к работе"
    def __repr__(self):
        return "Calculator()"
    def add(self, first_num, second_num):
        self.result = first_num + second_num
        return self.result
    def subtract(self, first_num,second_num):
        self.result = first_num - second_num
        return self.result
    def multiply(self, first_num, second_num):
        self.result = first_num * second_num
        return self.result
    def divide(self, first_num, second_num):
        self.result = first_num / second_num
        return self.result
calc = Calculator()
print(calc)
while True:
    result = 0.0
    num1 = 0.0
    num2 = 0.0
    print("Доступные операции ")
    print("+", "-", "*", "/")
    choose = input("Выбери операцию ")
    if choose not in("+", "-", "*", "/"):
        print("Такой оперции нет ")
        continue
    try:
        num1 =float(input("Первое число "))
        num2 =float(input("Второе число "))
    except ValueError:
        print("Это не цифра")
        continue
    if choose in ("+", "*"):
       key = (choose, min(num1, num2), max(num1,num2))
    else:
       key = (choose, num1, num2)
    if key in cache:
        calc.result = cache[key]
        print("Результат из кэша")
    else:
        print("Вычисляю, займет 3 секунды")
        time.sleep(1)
        match choose:
            case "+":
                calc.add(num1, num2)
            case "-":
                calc.subtract(num1, num2)
            case "*":
                calc.multiply(num1, num2)
            case "/":
                calc.divide(num1, num2)
        cache[key] = calc.result
    calc.print_result()


