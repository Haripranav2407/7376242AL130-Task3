num = input() 
present = set(num)
all_digits = set("0123456789")
missing = all_digits - present
print(sorted(missing))