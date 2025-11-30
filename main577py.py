text = input("введіть набір букв:")

words = text.split(',')

unique_sorted_words = sorted(set(words))

print(",".join(unique_sorted_words))