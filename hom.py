age = int(input("Сколько вам лет?: "))
weekday = input("Какой сегодня день недели?: ").lower()
if age < 7:
    s = 1
elif age <= 18:
    s = 1000
elif age <= 60:
    s = 20000
else:
    s = 50

if weekday == "суббота" or weekday == "воскресенье":
    f = s // 0.5  # скидка 50%
print("Ваш билет стоит:", int(s),"руб")