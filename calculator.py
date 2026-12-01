import time

cache = {}

class Calculator:
    def __init__(self):
        self.result = None

    def add(self, first_num, second_num):
        self.result = first_num + second_num
        return self.result

    def subtract(self, first_num, second_num):
        self.result = first_num - second_num
        return self.result

    def multiply(self, first_num, second_num):
        self.result = first_num * second_num
        return self.result

    def divide(self, first_num, second_num):
        self.result = first_num / second_num
        return self.result