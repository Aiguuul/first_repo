# for i in range(1, 101):
#     print(i) 

# for i in range(1, 101):
#     if i == 50:
#         break
#     print(i)


# for i in range(1, 101):
#     if i == 50:
#         continue
#     print(i)


# for i in range(2, 102, 2):
#     print(i)


# sib = int(input('Выедите число: '))
# for i in range(sib, 0, -1):
#     print('i' *i)


# s = int(input('Введите число: '))
# for i in range(1, s + 1):
#     print('i' *i)


# import random
# import time
# print('Привет это игра орел и решка')
# time.sleep(3)
# c = random.randint(1,2)
# if c == 1:
#     time.sleep(4)
#     print('Выпала решка')
# elif c == 2:
#     time.sleep(6)
#     print('Выпало орел')


# import random
# print('Привет, добро пожаловать в игру Угадай число.')
# s = random.randint(1,100)
# print('Я загодал число от 1 до 100. Попробуй угадать!')
# while True:
#     f = int(input('Введите число: '))
#     if f < s:
#         print('Мое число больше.')
#     elif f > s:
#         print('Мое число меньше.')
#     elif f == s:
#         print('Поздровляю ты потратил несколько минут жизни врустую!')

print('Учим таблицу умножения')
num = int(input('Введите число: '))
for i in range(1,11):
    print(num, "x", i, "=", num *i)



