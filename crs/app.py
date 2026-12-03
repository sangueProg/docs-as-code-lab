def calculate(a: float, b: float, user: str): 
    if user == '+':
        return a + b
    elif user == "-":
        return a - b
    elif user == '*':
        return a * b
    elif user == '/':
        if b == 0:
            return 'Error: Деление на ноль'
        return a / b
    else:
        return 'Неизвестная операция'


def run_cal():
    while True:
        try:
            a_input = input('Введите 1 число(или quit для выхода): ')
            
            if a_input.strip().lower() == 'quit':
                print('Выход..')
                break

            a = float(a_input)
            user = input("Выберите операцию (+, -, *, /): ").strip()
            b = float(input('Введите 2 число: '))
        except ValueError:
            print('Error: Вы ввели не число!')    
            continue
        
        result = calculate(a, b, user)
        print(f'Результат: {result}')
         

run_cal()