# ================================
# Домашнє завдання: Основи Python
# ================================

# 1. Print та input
# Напишіть програму, яка запитує ім'я користувача
# та виводить повідомлення "Hello, <ім'я>!"
# TODO: ваш код тут

user_name = input('Enter your name: ')
print(f"Hello, {user_name}!")




# 2. Арифметика
# Запросіть два числа від користувача.
# Виведіть результат: додавання, віднімання, множення, ділення (/ та //),
# залишок від ділення (%) та піднесення до степеня (**).
# TODO: ваш код тут

a = int(input('Enter a number: '))
b = int(input('Enter another number: '))
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a % b)
print(a ** b)
print(a // b)

# 3. Типи даних
# Запросіть будь-яке число від користувача (input).
# Виведіть його тип. Потім перетворіть у int та float і знову виведіть типи.
# TODO: ваш код тут

numder = int(input('Enter a number: '))
print(type(numder))
number_int = int(numder)
number_float = float(numder)
print(type(number_int))
print(type(number_float))

# 4. Умовні оператори
# Запросіть два числа a і b.
# Якщо a > b, виведіть "a більше за b".
# Якщо a == b, виведіть "a дорівнює b".
# Інакше виведіть "a менше за b".
# TODO: ваш код тут
a = int(input('Enter a number: '))
b = int(input('Enter another number: '))
if a > b:
    print("а більше за b")
elif a == b:
    print("а дорівнює b")
else:
    print("a менше за b")


# 5. Парність числа
# Запросіть число у користувача і перевірте, чи воно парне чи непарне.
# Використайте оператор %.
# TODO: ваш код тут

number = int(input('Enter a number: '))
if number % 2 == 0:
    print('Число парне')
else:
    print('Число непарне')


# 6. Match / Case
# Запросіть число від 1 до 7.
# Використайте конструкцію match/case, щоб вивести:
# 1–5 → "Weekday"
# 6–7 → "Weekend"
# інше → "Invalid day"
# TODO: ваш код тут
day = int(input('Число від 1 до 7'))
match day:
    case 1 | 2 | 3 | 4 | 5:
        print("Weekday")
    case 6 | 7:
        print("Weekend")
    case _ :
        print('Invalid day')



# 7. Додаткове
# Запитайте код відповіді сервера (200, 404, 500).
# Використайте match/case, щоб вивести:
# 200 → "OK"
# 404 → "Not Found"
# 500 → "Server Error"
# інші → "Unknown"
# TODO: ваш код тут

code = input('Enter code: ')
match code:
    case 200:
        print("OK")
    case 404:
        print("Not found")
    case 500:
        print("Server error")
    case _:
        print('unknown')


# 8. Створіть функцію hello(), яка запитує ім'я користувача (input)
#    і виводить "Hello, <ім'я>!"
# TODO: ваш код тут
def hello():
    name = input('Enter your name: ')
    print(f'Hello, {name}!')

# 9. Створіть функцію add(a, b), яка повертає суму двох чисел.
#    Запросіть два числа у користувача та виведіть результат через цю функцію.
# TODO: ваш код тут
def add(a, b):
    return a + b
number1 = int(input('Enter a number: '))
number2 = int(input('Enter another number: '))
result = add(number1, number2)
print(result)


# 10. Створіть функцію is_even(n), яка повертає True, якщо число парне,
#    і False, якщо непарне. Перевірте цю функцію на кількох прикладах.
# TODO: ваш код тут
def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False
print(is_even(1))
print(is_even(2))
print(is_even(3))
print(is_even(4))


# 11. Створіть функцію max_of_three(a, b, c), яка повертає найбільше з трьох чисел.
#    Запросіть три числа у користувача та виведіть результат.
# TODO: ваш код тут
def max(a, b, c):
    if a >=b and a >=c:
        return a
    elif b>=c and b>=a:
        return b
    else:
        return c
number1 = int(input('Enter a number: '))
number2 = int(input('Enter another number: '))
number3 = int(input('Enter a number: '))
result = max(number1, number2, number3)
print(result)




# 12.Створіть функцію factorial(n), яка обчислює факторіал числа n.
#    Поясніть різницю між return і print у функції.
# TODO: ваш код тут
def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

number = int(input(" ціле невід'ємне число: "))

if number < 0:
    print("Факторіал визначено тільки для невід'ємних чисел.")
else:
    print("Факторіал числа", number, "дорівнює:", factorial(number))

def ex_return(x):
    return x * 2

def ex_print(x):
    print(x * 2)
value = ex_return(5)
ex_print(5)