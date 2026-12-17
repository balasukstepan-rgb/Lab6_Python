text = input("Введіть рядок: ")
char_count = {}

for char in text:
    if char in char_count:
        char_count[char] += 1     # abcdefga
    else:
        char_count[char] = 1
for char in char_count:
    print(f"{char}, {char_count[char]}")
