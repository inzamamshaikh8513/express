
Adder = type('Adder', (), {
    "add_three": lambda self, a, b, c: a + b + c
})


calc = Adder()

try:
  
    n1 = float(input("Enter first number: "))
    n2 = float(input("Enter second number: "))
    n3 = float(input("Enter third number: "))

    result = calc.add_three(n1, n2, n3)
    print(f"The total sum is: {result}")

except ValueError:
    print("Oops! Please enter valid numbers.")
