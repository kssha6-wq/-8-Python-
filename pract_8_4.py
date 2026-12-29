text = input('Введите цитату: ')
total = 0
vowels = 0
for symbol in text:
    total +=1
    if symbol.lower() in 'аеёиоуыэюя':
        vowels += 1
print('Символов:', total)
print('Гласных:', vowels)