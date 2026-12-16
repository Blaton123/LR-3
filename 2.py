text = input("Введите текст: ")
char_count = {}
for char in text:
    lower_char = char.lower()
    
    if lower_char in char_count:
        char_count[lower_char] += 1
    else:
        char_count[lower_char] = 1
print(char_count)
