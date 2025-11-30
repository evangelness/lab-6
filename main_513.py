int_num = int(input("введіть ціле число:"))

days = { "Sunday": 0,"Monday": 1,"Tuesday": 2,"Wednesday": 3,"Thursday": 4,"Friday": 5,"Saturday": 6}

for name, num in days.items():
    if num == int_num:
        print(name)