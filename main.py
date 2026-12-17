import time
class MooreMachine:
    def __init__(self):
        self.state = "S0"
        self.outputs = {
            "S0": "Ожидание банковской карты",
            "S1": "Запрос ПИН-кода",
            "S2": "Отображение меню операций",
            "S3": "Выдача наличных",
            "S4": "Сообщение об ошибке"
        }
        self.transitions = {
            "S0": {"C": "S1", "K": "S4", "N": "S4",
                   "M": "S4", "D": "S4", "X": "S0"},
            "S1": {"C": "S4", "K": "S2", "N": "S4",
                   "M": "S4", "D": "S4", "X": "S0"},
            "S2": {"C": "S4", "K": "S4", "N": "S4",
                   "M": "S3", "D": "S4", "X": "S0"},
            "S3": {"C": "S4", "K": "S4", "N": "S4",
                   "M": "S4", "D": "S0", "X": "S0"},
            "S4": {"C": "S4", "K": "S4", "N": "S4",
                   "M": "S4", "D": "S4", "X": "S0"}
        }
    def get_output(self):
        return self.outputs[self.state]
    def process(self, event):
        if event not in self.transitions[self.state]:
            raise ValueError("Неизвестное событие")
        self.state = self.transitions[self.state][event]

        return self.get_output()

class MealyMachine:
    def __init__(self):
        self.state = "S0"

        self.transitions = {
            "S0": {"C": "S1", "K": "S4", "N": "S4",
                   "M": "S4", "D": "S4", "X": "S0"},
            "S1": {"C": "S4", "K": "S2", "N": "S4",
                   "M": "S4", "D": "S4", "X": "S0"},
            "S2": {"C": "S4", "K": "S4", "N": "S4",
                   "M": "S3", "D": "S4", "X": "S0"},
            "S3": {"C": "S4", "K": "S4", "N": "S4",
                   "M": "S4", "D": "S0", "X": "S0"},
            "S4": {"C": "S4", "K": "S4", "N": "S4",
                   "M": "S4", "D": "S4", "X": "S0"}
        }

    def process(self, event):
        old_state = self.state

        self.state = self.transitions[old_state][event]

        if old_state == "S0" and event == "C":
            output = "Карта принята, запрос ПИН-кода"
        elif old_state == "S1" and event == "K":
            output = "ПИН-код принят, открыто меню"
        elif old_state == "S1" and event == "N":
            output = "Неверный ПИН-код, ошибка"
        elif old_state == "S2" and event == "M":
            output = "Выбрано снятие наличных"
        elif old_state == "S3" and event == "D":
            output = "Наличные выданы, карта возвращена"
        elif event == "X" and old_state != "S0":
            output = "Операция отменена, карта возвращена"
        elif old_state == "S4":
            output = "Банкомат находится в состоянии ошибки"
        elif self.state == "S4":
            output = "Некорректное событие, произошла ошибка"
        else:
            output = "Банкомат ожидает карту"

        return output

class TuringMachine:
    def __init__(self, events):
        self.tape = list(events) + ["_"]
        self.head = 0
        self.state = "q0"
        alphabet = ["C", "K", "N", "M", "D", "X"]
        self.commands = {}

        for state in ["q0", "q1", "q2", "q3", "q4"]:
            for symbol in alphabet:
                self.commands[(state, symbol)] = ("E", "R", "q4")

        self.commands[("q0", "C")] = ("I", "R", "q1")
        self.commands[("q0", "X")] = ("W", "R", "q0")
        self.commands[("q1", "K")] = ("M", "R", "q2")
        self.commands[("q1", "N")] = ("E", "R", "q4")
        self.commands[("q1", "X")] = ("W", "R", "q0")
        self.commands[("q2", "M")] = ("C", "R", "q3")
        self.commands[("q2", "X")] = ("W", "R", "q0")
        self.commands[("q3", "D")] = ("W", "R", "q0")
        self.commands[("q3", "X")] = ("W", "R", "q0")
        self.commands[("q4", "X")] = ("W", "R", "q0")

    def run(self):
        print("Начальная лента:", "".join(self.tape))

        while self.head < len(self.tape):
            symbol = self.tape[self.head]
            if symbol == "_":
                break
            key = (self.state, symbol)
            new_symbol, direction, new_state = self.commands[key]
            self.tape[self.head] = new_symbol
            self.state = new_state
            if direction == "R":
                self.head += 1
            elif direction == "L":
                self.head -= 1

        print("Результат:", "".join(self.tape))
        print("Конечное состояние:", self.state)

events = ["C", "K", "M", "D"] * 2500

mealy = MealyMachine()
start = time.perf_counter()
for event in events:
    mealy.process(event)
mealy_time = time.perf_counter() - start

moore = MooreMachine()
start = time.perf_counter()
for event in events:
    moore.process(event)
moore_time = time.perf_counter() - start

print(f"Время автомата Мура: {moore_time:.6f} сек.")
print(f"Время автомата Мили: {mealy_time:.6f} сек.")

if moore_time < mealy_time:
    print("Быстрее сработал автомат Мура")
elif mealy_time < moore_time:
    print("Быстрее сработал автомат Мили")
else:
    print("Время выполнения одинаковое")

events = [
    "C", "K", "M", "D",
    "C", "K", "N", "X",
    "C", "K", "M", "D"
]
machine = TuringMachine(events)
machine.run()

