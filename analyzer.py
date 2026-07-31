import re

# Открыть файл app.log в режиме чтения
with open('app.log', 'r') as file:
    # Читать все строки файла
    lines = file.readlines()

    # Проходиться по каждой строке
    for line in lines:
        # Проверять, содержит ли строка слово "ERROR"
        if re.search(r'ERROR', line):
            # Если да, выводить эту строку
            print(line.strip())  # strip() убирает символы пробела и перевод строки