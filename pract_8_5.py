count = 0    # количество корректных ответов
total = 0    # сумма возрастов
younger = 0
older = 0
while True:
    age = int(input('Введите возраст (0 — завершить): '))
    if age == 0:
        break
    if age < 14 or age > 100:
        print('Некорректный возраст, пропущено.')
        continue
    count += 1
    total += age
    if count == 1:
        younger = age
        older = age
    else:
        if age < younger:
            younger = age
        if age > older:
            older = age
if count > 0:
    print('Опрошено:', count)
    print('Средний возраст:', round(total / count, 1))
    print('Младший:', younger, 'старший:', older)
else:
    print('Нет корректных данных.')