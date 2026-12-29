index = 0
while True:
    book = input("Введите книгу (или 'стоп' для завершения): ")
    if book.lower() == 'стоп':
        break
    index += 1
print('В списке', index, 'книги.')