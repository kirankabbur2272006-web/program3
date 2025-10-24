a = int(input("Enter the first number (a): "))
b = int(input("Enter the second number (b): "))
print(f"\nbefore swapping: a = {a} \n b = {b}")
a = a + b
b = a - b  
a = a - b  
print(f"\nafter swapping: a = {a} \n b = {b}")