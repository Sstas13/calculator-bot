import time
from fastapi import FastAPI
from pydantic import BaseModel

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

app = FastAPI()

calc = Calculator()

class CalculationRequest(BaseModel):
    operation: str
    num1: float
    num2: float

@app.post ("/calculate")

def calculate_endpoint(request: CalculationRequest):	
    choose = request.operation
    num1 = request.num1
    num2 = request.num2
    if choose in ("+", "*"):
       key = (choose, min(num1, num2), max(num1,num2))
    else:
       key = (choose, num1, num2)

    from_cache = False

    if key in cache:
        calc.result = cache[key]
        from_cache = True
    else:
        print("Вычисляю, займет 3 секунды")
        time.sleep(3)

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
    return {"result": calc.result, "from_cache": from_cache}