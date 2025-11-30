numbers = input("введіть рядок чисел:")
number_spl = numbers.split()

unique_numbers = set(number_spl)

print(len(unique_numbers))