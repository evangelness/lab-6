text = input("введіть набір букв:")

sorted_text = sorted(set(text))

for char in sorted_text:
    count = text.count(char)
    print(f"{char}, {count}")