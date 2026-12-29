years = []
while True:
    text = input("Введите год (или 'конец'): ")
    if text.lower() == 'конец':
        break
    if text.lstrip('-').isdigit():
        years.append(int(text))
    else:
        print('Некорректный ввод, пропущено.')
if len(years) == 0:
    print('Нет данных о событиях.')
else:
    before = 0
    after = 0
    earliest = years[0]
    latest = years[0]
    for year in years:
        if year < 0:
            before += 1
        elif year > 0:
            after += 1
        if year < earliest:
            earliest = year
        if year > latest:
            latest = year
    print('Всего событий:', len(years))
    print('До н. э.:', before, ', Н. э.:', after)
    print('Самый ранний год:', earliest, ', самый поздний:', latest)
    print('События по порядку:')
    for year in years:
        if year < 0:
            era = 'до н. э.'
        else:
            era = 'н. э.'
        century = (abs(year) - 1) // 100 + 1
        print(year, '-', century, 'век', era)