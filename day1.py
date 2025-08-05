def factorial_method (n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial_method(n - 1)
print("factorial of 5 is", factorial_method(5))

your_name = input("hello enter your name: ")
print("hello " + your_name + " welcome to day 1 programming")